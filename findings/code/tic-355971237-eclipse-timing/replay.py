"""Rebuild the timing comparisons for TIC 355971237 from compact derived data."""

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd
from astropy.time import Time
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent


def delay(t, model, name="true"):
    """Light time in minutes. Solve Kepler's equation using a bracketed root."""
    orbit = model[name + "_orbit"]
    e, days = orbit["eccentricity"], orbit["period"]
    w = np.deg2rad(orbit["arg_periastron"])
    t0 = Time(2017.5, format="jyear", scale="tcb").jd + orbit["t_periastron"]
    elapsed = Time(t, format="jd", scale="tdb").tcb.jd - t0
    mean = (elapsed / days % 1) * 2 * np.pi
    ecc = np.array([brentq(lambda z: z - e * np.sin(z) - m, -1, 8) for m in mean])
    axis = (
        orbit["semi_amplitude_primary"]
        * days
        * 1440
        * np.sqrt(1 - e**2)
        / (2 * np.pi * 299792.458)
    )
    return (
        model["signed_" + name + "_scale"]
        * axis
        * ((np.cos(ecc) - e) * np.sin(w) + np.sin(ecc) * np.sqrt(1 - e**2) * np.cos(w))
    )


def residual(t, y, err, degree=1):
    x = np.vander((t - np.mean(t)) / 365.25, degree + 1)
    coeff = np.linalg.lstsq(x / err[:, None], y / err, rcond=None)[0]
    return (y - x @ coeff) / err


def compare(t, y, s, pair, wrong, statistic):
    models = {
        "linear": 0,
        "pair": pair,
        "wrong": wrong,
        "reverse": -pair,
        "quadratic": 0,
    }
    return {
        key: statistic(residual(t, y - pred, s, 2 if key == "quadratic" else 1))
        for key, pred in models.items()
    }


def tess(model):
    d = pd.read_csv(HERE / "tess-events.csv")
    if (
        d.duplicated(["eclipse", "cycle"]).any()
        or len(d) != 283
        or set(d.sector) != set(model["accepted_sectors"])
    ):
        raise ValueError("Unexpected TESS sample")
    centers = np.array(model["center_phases"])[d.eclipse - 1]
    ref = model["ref_bjd"] + (d.cycle + centers) * model["inner_period_days"]
    np.testing.assert_allclose(d.reference_bjd, ref, atol=1e-8, rtol=0)
    d["pair"] = delay(d.reference_bjd.to_numpy(), model)
    d["wrong"] = delay(d.reference_bjd.to_numpy(), model, "wrong")
    s = (
        d.groupby(["sector", "eclipse"])
        .agg(
            n=("cycle", "size"),
            bjd=("reference_bjd", "median"),
            obs=("shift_min", "median"),
            pair=("pair", "median"),
            wrong=("wrong", "median"),
        )
        .reset_index()
    )

    def rms(z):
        return float(np.mean(z**2) ** 0.5)

    results = {}
    for label, df in [
        ("primary", s[s.eclipse == 1]),
        ("secondary", s[s.eclipse == 2]),
        ("both", s.groupby("sector", as_index=False).mean()),
    ]:
        for which, tab in [("all", df), ("without_template", df[df.sector != 8])]:
            t, y, p, w = tab[["bjd", "obs", "pair", "wrong"]].to_numpy().T
            results[label + "_" + which] = compare(t, y, np.ones_like(t), p, w, rms)

    return s.groupby("sector", as_index=False).mean(), results


def annual(tab, floor=0):
    t, y, s, p, w = (
        tab[
            [
                "bjd_effective",
                "shift_min",
                "sigma68_min",
                "true_signed_prediction_min",
                "wrong_signed_prediction_min",
            ]
        ]
        .to_numpy()
        .T
    )
    if (
        not np.isfinite([t, y, s, p, w]).all()
        or (s <= 0).any()
        or tab.year.duplicated().any()
    ):
        raise ValueError("Invalid annual measurements")
    scores = compare(t, y, np.hypot(s, floor), p, w, lambda z: float(z @ z))
    scores["gain"] = scores["linear"] - scores["pair"]
    return scores


def ground(d):
    if d.year.tolist() != list(range(2016, 2027)):
        raise ValueError("Missing ASAS-SN year")
    out = {
        "all": annual(d),
        "post2019": annual(d[d.year >= 2020]),
        "floor2": annual(d, 2),
        "min_gain_omit_year": min(annual(d.drop(index=i))["gain"] for i in d.index),
    }
    t, y, s = d[["bjd_effective", "shift_min", "sigma68_min"]].to_numpy().T
    for col in ("same_min", "annual_min", "biennial_min"):
        z = residual(t, y - d[col].to_numpy(), s)
        out["all"][col] = float(z @ z)
    z = residual(t, y, s)
    parity = residual(t, d.year.to_numpy() % 2, s)
    out["all"]["parity"] = float(z @ z - (z @ parity) ** 2 / (parity @ parity))
    parts = pd.read_csv(HERE / "split-eclipses.csv")
    for k, tab in parts.groupby("conjunction"):
        t, y, s, p = (
            tab[
                [
                    "bjd_effective",
                    "shift_min",
                    "sigma68_min",
                    "true_signed_prediction_min",
                ]
            ]
            .to_numpy()
            .T
        )
        out[f"eclipse_{k}_gain"] = float(
            np.sum(residual(t, y, s) ** 2) - np.sum(residual(t, y - p, s) ** 2)
        )
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plot", type=Path, help="Output WebP or PNG file")
    args = parser.parse_args()
    model = json.loads((HERE / "orbit.json").read_text())
    for key in ("true", "wrong"):
        orbit = model[key + "_orbit"]
        np.testing.assert_allclose(
            -orbit["m1"] / orbit["m2"], model["signed_" + key + "_scale"], rtol=1e-7
        )
    data = pd.read_csv(HERE / "asas-sn.csv")
    sectors, sap = tess(model)
    prior = pd.read_csv(HERE / "asas3.csv").rename(
        columns={
            "pair": "true_signed_prediction_min",
            "wrong": "wrong_signed_prediction_min",
        }
    )
    checks = dict(
        sap_rms_minutes=sap, asas_sn_chi2=ground(data), asas3_chi2=annual(prior)
    )
    print(json.dumps(checks, indent=2, allow_nan=False))
    np.testing.assert_allclose(
        [sap["both_all"][k] for k in ("linear", "pair")],
        [1.56717622, 0.29600354],
        atol=1e-6,
    )
    np.testing.assert_allclose(
        [checks["asas_sn_chi2"]["all"]["gain"], checks["asas3_chi2"]["gain"]],
        [39.332334, -0.972389],
        atol=1e-5,
    )
    if args.plot:
        from plot import draw

        draw(data, sectors, checks, args.plot)


if __name__ == "__main__":
    main()
