"""Optional TESS QLP replay. Refit each eclipse from aperture photometry."""

import argparse
from pathlib import Path
import hashlib
import json
import numpy as np
import pandas as pd
from astropy.io import fits
import requests
from scipy.optimize import least_squares

HERE = Path(__file__).resolve().parent


def fit_event(x, flux, exposure):
    """Symmetric eclipse with free center, local intercept, slope, depth, width and shape."""
    # Include a baseline and both flanks. There is no orbit in the measurement.
    for sign in (-1, 1):
        u = x * sign
        if (u > 165).sum() < 2 or ((u > 20) & (u < 130)).sum() < 2:
            return None
    sample = x[:, None] + exposure * np.arange(-3, 4) / 7

    def residual(par):
        base, slope, depth, center, width, power = par
        profile = np.exp(-(np.abs((sample - center) / width) ** power)).mean(axis=1)
        return base + slope * x / 300 - depth * profile - flux

    fit = least_squares(
        residual,
        [1, 0, 0.04, 0, 75, 2],
        bounds=([0.8, -0.1, 0.005, -60, 30, 1.2], [1.2, 0.1, 0.12, 60, 130, 5]),
        loss="soft_l1",
        f_scale=0.002,
        x_scale="jac",
    )
    if not fit.success:
        raise RuntimeError(fit.message)
    return float(fit.x[3]), bool(fit.active_mask[3])


def fetch(entry, folder):
    path = folder / entry["url"].split("/")[-1]
    if not path.exists():
        response = requests.get(entry["url"], timeout=(10, 90))
        response.raise_for_status()
        if hashlib.sha256(response.content).hexdigest() != entry["sha256"]:
            raise ValueError(f"Unexpected MAST payload for sector {entry['sector']}")
        path.write_bytes(response.content)
    if hashlib.sha256(path.read_bytes()).hexdigest() != entry["sha256"]:
        raise ValueError(f"Unexpected checksum for {path}")
    return path


def measure_sap(model, folder):
    rows = []
    period = model["inner_period_days"]
    for entry in model["tess_qlp"]:
        sector = entry["sector"]
        path = fetch(entry, folder)
        with fits.open(path) as hd:
            hdr, d = hd[1].header, hd[1].data
            assert int(hd[0].header["SECTOR"]) == sector and hdr["TIMESYS"] == "TDB"
            t = d["TIME"].astype(float) + hdr["BJDREFI"] + hdr.get("BJDREFF", 0)
            y = d["SAP_FLUX"].astype(float)
            good = (d["QUALITY"] == 0) & np.isfinite(t) & np.isfinite(y)
            t, y = t[good], y[good]
            exp = hdr["TIMEDEL"] * 1440
        for eclipse, phase in enumerate(model["center_phases"], 1):
            origin = model["ref_bjd"] + phase * period
            for cycle in np.unique(np.rint((t - origin) / period)):
                mid = origin + period * cycle
                minutes = (t - mid) * 1440
                sel = np.abs(minutes) < 300
                fit = fit_event(minutes[sel], y[sel], exp)
                if fit is not None:
                    rows.append(
                        dict(
                            sector=sector,
                            eclipse=eclipse,
                            cycle=int(cycle),
                            reference_bjd=mid,
                            n=sel.sum(),
                            shift_min=fit[0],
                            edge=fit[1],
                        )
                    )
    d = pd.DataFrame(rows)
    assert not d.duplicated(["sector", "eclipse", "cycle"]).any()
    assert set(d.sector) == set(model["accepted_sectors"])

    if d.edge.any():
        raise ValueError("One or more centers reached the window boundary")
    return d.drop(columns="edge")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cache", type=Path, help="QLP cache and output directory")
    args = parser.parse_args()
    args.cache.mkdir(parents=True, exist_ok=True)
    model = json.loads((HERE / "orbit.json").read_text())
    events = measure_sap(model, args.cache)
    dest = args.cache / "remeasured.csv"
    events.to_csv(dest, index=False)
    ref = pd.read_csv(HERE / "tess-events.csv")
    pd.testing.assert_frame_equal(events, ref, check_exact=False, rtol=0, atol=0.001)
    print(
        f"Reproduced {len(events)} event times to 0.001 min across {events.sector.nunique()} sectors."
    )


if __name__ == "__main__":
    main()
