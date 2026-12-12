"""Rebuild TIC 355971237 ASAS-SN timings and compare with the submitted table."""

import argparse
from hashlib import sha256
from io import BytesIO, StringIO
import json
from pathlib import Path
from types import SimpleNamespace
from urllib.request import urlopen

import numpy as np
import pandas as pd
from astropy.io import fits
from astropy.time import Time
from scipy.ndimage import gaussian_filter1d
from scipy.signal import find_peaks
from scipy.stats import binned_statistic

from timing import Clock, fit_ground, prepare, timing_kernel

ROOT = Path(__file__).resolve().parent.parent
ASAS = (
    "https://asassn-v3.ifa.hawaii.edu/v3/r/323dcb2d955c0a18/stars/102165867/lc?format=csv&product=sub_ref",
    "b5209e3c0bd7fe4e6960a5bd38133ba17c6bed04dc88e2734176260e8e2598c2",
)


def read_input(spec: tuple[str, str], path: Path | None) -> bytes:
    url, expected = spec
    if path is None:
        with urlopen(url, timeout=90) as response:
            data = response.read()
    else:
        data = path.read_bytes()
    digest = sha256(data).hexdigest()
    if digest != expected:
        raise ValueError(f"{path or url} returned different bytes (SHA-256 {digest})")
    return data


def template(body: bytes, config: dict) -> Clock:
    """Recreate the frozen 100-bin median sector 8 eclipse profile."""
    with fits.open(BytesIO(body)) as hdus:
        target, columns = hdus[0].header, hdus[1].header
        if target["TICID"] != config["tic"] or target["SECTOR"] != 8:
            raise ValueError("Wrong QLP target or sector")
        if columns["TIMESYS"] != "TDB" or columns["BJDREFI"] != 2457000:
            raise ValueError("Unexpected TESS time convention")
        d = hdus[1].data
        time, flux = d["TIME"], d["KSPSAP_FLUX"]
        keep = (d["QUALITY"] == 0) & np.isfinite(time) & np.isfinite(flux)
        time, flux = time[keep].astype(float), flux[keep].astype(float)

    period = config["inner_period_days"]
    bins = np.arange(101) / 100
    phase = (time - (config["ref_bjd"] - 2457000)) / period % 1
    profile = binned_statistic(
        phase, flux / np.median(flux), "median", bins=bins
    ).statistic
    grid = (bins[1:] + bins[:-1]) / 2
    good = np.isfinite(profile)
    smoothed = gaussian_filter1d(
        np.interp(grid, grid[good], profile[good], period=1), 1, mode="wrap"
    )
    peaks = find_peaks(
        -np.tile(smoothed, 3), prominence=0.15 * np.ptp(smoothed), distance=15
    )[0]
    centers = grid[peaks[(peaks >= 100) & (peaks < 200)] - 100]
    np.testing.assert_allclose(centers, config["center_phases"], rtol=0, atol=1e-12)
    # Keep the original CSV round trip for the profile used to fit ASAS-SN.
    frame = pd.DataFrame({"phase": grid, "flux": smoothed})
    parsed = pd.read_csv(StringIO(frame.to_csv(index=False)))
    return Clock(
        config["ref_bjd"],
        period,
        parsed.phase.to_numpy(),
        parsed.flux.to_numpy(),
        centers,
    )


def projected_delay(
    orbit: dict, dates: np.ndarray, period: float | None = None
) -> np.ndarray:
    """Light time in minutes for the velocity source. Calendar aliases preserve the axis."""
    t0 = Time(2457936.875 + orbit["t_periastron"], format="jd", scale="tcb").tdb.jd
    ecc = orbit["eccentricity"]
    mean = 2 * np.pi * (dates - t0) / (period or orbit["period"])
    anomaly = mean.copy()
    for _ in range(12):
        anomaly -= (anomaly - ecc * np.sin(anomaly) - mean) / (
            1 - ecc * np.cos(anomaly)
        )
    omega = np.deg2rad(orbit["arg_periastron"])
    axis = (
        orbit["semi_amplitude_primary"]
        * orbit["period"]
        * 1440
        * np.sqrt(1 - ecc**2)
        / (2 * np.pi * 299792.458)
    )
    return axis * (
        (np.cos(anomaly) - ecc) * np.sin(omega)
        + np.sqrt(1 - ecc**2) * np.sin(anomaly) * np.cos(omega)
    )


def measure(
    obs: pd.DataFrame, clock: Clock, config: dict, which: str = "both"
) -> pd.DataFrame:
    rows = []
    orbit, control = config["true_orbit"], config["wrong_orbit"]
    scale = config["signed_true_scale"]
    for year, group in obs.groupby("year"):
        fit = fit_ground(group, which, int(year), clock)
        if fit is None or not fit["usable"]:
            raise ValueError(f"Unexpected loss of {year} for eclipse selection {which}")
        dates, weights = timing_kernel(obs, SimpleNamespace(**fit), clock)
        same = weights @ projected_delay(orbit, dates)
        rows.append(
            {
                **{
                    k: fit[k]
                    for k in (
                        "year",
                        "bjd_effective",
                        "shift_min",
                        "sigma68_min",
                        "n_frames",
                        "n_nights",
                    )
                },
                "true_signed_prediction_min": same * scale,
                "wrong_signed_prediction_min": (
                    weights @ projected_delay(control, dates)
                )
                * config["signed_wrong_scale"],
                "same_min": same,
                "annual_min": (weights @ projected_delay(orbit, dates, 365.25)) * scale,
                "biennial_min": (weights @ projected_delay(orbit, dates, 730.50))
                * scale,
            }
        )
    result = pd.DataFrame(rows)
    np.testing.assert_array_equal(result.year, np.arange(2016, 2027))
    return result


def compare(measured: pd.DataFrame, expected: pd.DataFrame) -> None:
    expected = expected.sort_values("year")
    for col in measured.columns:
        if col in {"year", "n_frames", "n_nights"}:
            np.testing.assert_array_equal(measured[col], expected[col])
        else:
            atol = 2e-6 if col == "bjd_effective" else 1e-5
            np.testing.assert_allclose(
                measured[col], expected[col], rtol=0, atol=atol, err_msg=col
            )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--qlp", type=Path, help="Local copy of the original sector 8 QLP FITS"
    )
    parser.add_argument(
        "--asas", type=Path, help="Local copy of the ASAS-SN sub_ref CSV"
    )
    parser.add_argument("--orbit", type=Path, default=ROOT / "orbit.json")
    parser.add_argument("--compare", type=Path, default=ROOT / "asas-sn.csv")
    parser.add_argument(
        "--output", type=Path, help="Also write the combined and separate timings here"
    )
    args = parser.parse_args()
    config = json.loads(args.orbit.read_text())
    sector = next(row for row in config["tess_qlp"] if row["sector"] == 8)
    clock = template(read_input((sector["url"], sector["sha256"]), args.qlp), config)
    obs = prepare(read_input(ASAS, args.asas), clock)
    result = measure(obs, clock, config)
    compare(result, pd.read_csv(args.compare))
    print(f"Matched {len(result)} yearly timings using {len(obs)} retained exposures.")
    if args.output:
        args.output.mkdir(parents=True, exist_ok=True)
        result.to_csv(args.output / "combined.csv", index=False)
    split = pd.read_csv(ROOT / "split-eclipses.csv", dtype={"conjunction": str})
    for which in ["1", "2"]:
        measured = measure(obs, clock, config, which)
        expected = split.loc[split.conjunction == which].drop(columns="conjunction")
        compare(measured[expected.columns], expected)
        print(f"Matched {len(measured)} yearly timings for eclipse {which}.")
        if args.output:
            measured.to_csv(args.output / f"eclipse-{which}.csv", index=False)


if __name__ == "__main__":
    main()
