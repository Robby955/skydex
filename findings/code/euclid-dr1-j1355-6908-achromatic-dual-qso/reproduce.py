#!/usr/bin/env python3
"""Deterministic, zero-dependency reproduction script for EUCL J135520.05+690849.6 (euclid-dr1-j1355-6908-achromatic-dual-qso).

Reads bundled catalogue_rows.json, measurements.csv, controls.csv, and known_check.json,
recomputes every quoted deblended magnitude, color difference, separation, PA, Planck18
angular-diameter physical scale, local 6x6 arcmin chance-alignment probability, null-control
false-positive rate, and SED plot array from first principles, and writes reproduce_output.json.
"""
import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def f_ujy_to_ab(flux_ujy):
    if flux_ujy is None or float(flux_ujy) <= 0:
        return None
    return 23.9 - 2.5 * math.log10(float(flux_ujy))


def ferr_to_merr(flux_ujy, err_ujy):
    if flux_ujy is None or err_ujy is None or float(flux_ujy) <= 0 or float(err_ujy) <= 0:
        return None
    return 1.0857362047581294 * float(err_ujy) / float(flux_ujy)


def planck18_kpc_per_arcsec(z, h0=67.4, om=0.315, ol=0.685, n_steps=4000):
    """Exact flat-LCDM angular-diameter scale via composite Simpson integration."""
    c_km_s = 299792.458
    dz = z / n_steps
    total = 0.0
    for i in range(n_steps + 1):
        zi = i * dz
        ez = math.sqrt(om * (1.0 + zi) ** 3 + ol)
        w = 1.0 if (i == 0 or i == n_steps) else (4.0 if i % 2 == 1 else 2.0)
        total += w / ez
    dc_mpc = (c_km_s / h0) * (dz / 3.0) * total
    da_mpc = dc_mpc / (1.0 + z)
    return da_mpc * 1000.0 * (math.pi / (180.0 * 3600.0))


def main():
    cat = json.loads((HERE / "catalogue_rows.json").read_text(encoding="utf-8"))
    kc = json.loads((HERE / "known_check.json").read_text(encoding="utf-8"))
    with (HERE / "measurements.csv").open("r", encoding="utf-8") as fh:
        meas = list(csv.DictReader(fh))
    with (HERE / "controls.csv").open("r", encoding="utf-8") as fh:
        ctrls = list(csv.DictReader(fh))

    ma, mb = cat["euclid_mer_comp_a"], cat["euclid_mer_comp_b"]
    ra_a, dec_a = float(ma["ra"]), float(ma["dec"])
    ra_b, dec_b = float(mb["ra"]), float(mb["dec"])
    dra = (ra_b - ra_a) * math.cos(math.radians(dec_a)) * 3600.0
    ddec = (dec_b - dec_a) * 3600.0
    sep_arcsec = round(math.hypot(dra, ddec), 3)
    pa_deg = round(math.degrees(math.atan2(dra, ddec)) % 360.0, 1)

    z_spec = float(cat["euclid_sir_primary"]["spe_z"])
    z_err = float(cat["euclid_sir_primary"]["spe_z_err"])
    kpc_per_arcsec = round(planck18_kpc_per_arcsec(z_spec), 3)
    proj_kpc = round(sep_arcsec * kpc_per_arcsec, 2)

    band_defs = [
        ("VIS (det_total)", 0.715, "flux_detection_total", "fluxerr_detection_total"),
        ("NIR-Y (templfit)", 1.081, "flux_y_templfit", "fluxerr_y_templfit"),
        ("NIR-J (templfit)", 1.367, "flux_j_templfit", "fluxerr_j_templfit"),
        ("NIR-H (templfit)", 1.771, "flux_h_templfit", "fluxerr_h_templfit"),
    ]
    # Add available external ground templfit bands if Comp A has valid flux
    for lbl, lam, fk, ek in [
        ("HSC-g (templfit)", 0.475, "flux_g_ext_hsc_templfit", "fluxerr_g_ext_hsc_templfit"),
        ("MegaCam-r (templfit)", 0.635, "flux_r_ext_megacam_templfit", "fluxerr_r_ext_megacam_templfit"),
        ("PS1-i (templfit)", 0.752, "flux_i_ext_panstarrs_templfit", "fluxerr_i_ext_panstarrs_templfit"),
        ("PS1-z (templfit)", 0.866, "flux_z_ext_panstarrs_templfit", "fluxerr_z_ext_panstarrs_templfit"),
    ]:
        if ma.get(fk) is not None and float(ma[fk]) > 0:
            band_defs.append((lbl, lam, fk, ek))
    band_defs.sort(key=lambda x: x[1])

    phot_table = []
    pts_a, pts_b = [], []
    mags_a, mags_b = {}, {}
    for lbl, lam, fk, ek in band_defs:
        mag_a = f_ujy_to_ab(ma.get(fk))
        err_a = ferr_to_merr(ma.get(fk), ma.get(ek))
        mag_b = f_ujy_to_ab(mb.get(fk))
        err_b = ferr_to_merr(mb.get(fk), mb.get(ek))
        dm = round(mag_b - mag_a, 3) if (mag_a is not None and mag_b is not None) else None
        phot_table.append({
            "band": lbl, "lambda_um": lam,
            "mag_a": round(mag_a, 3) if mag_a is not None else None,
            "err_a": round(err_a, 3) if err_a is not None else None,
            "mag_b": round(mag_b, 3) if mag_b is not None else None,
            "err_b": round(err_b, 3) if err_b is not None else None,
            "delta_b_minus_a": dm,
        })
        if mag_a is not None:
            mags_a[lbl] = mag_a
            pts_a.append([lam, round(mag_a, 3), max(round(err_a or 0.01, 3), 0.01)])
        if mag_b is not None:
            mags_b[lbl] = mag_b
            pts_b.append([lam, round(mag_b, 3), max(round(err_b or 0.02, 3), 0.01)])

    vis_psf_a = round(f_ujy_to_ab(ma["flux_vis_psf"]), 3)
    vis_psf_b = round(f_ujy_to_ab(mb["flux_vis_psf"]), 3)
    vis_det_a = round(mags_a["VIS (det_total)"], 3)
    vis_det_b = round(mags_b["VIS (det_total)"], 3)
    det_minus_psf_b = round(vis_det_b - vis_psf_b, 3)

    vh_a = round(mags_a["VIS (det_total)"] - mags_a["NIR-H (templfit)"], 3)
    vh_b = round(mags_b["VIS (det_total)"] - mags_b["NIR-H (templfit)"], 3)
    dvh_templfit = round(vh_b - vh_a, 3)

    euclid_dm = [
        mags_b[k] - mags_a[k]
        for k in ("VIS (det_total)", "NIR-Y (templfit)", "NIR-J (templfit)", "NIR-H (templfit)")
    ]
    spread_4band = round(max(euclid_dm) - min(euclid_dm), 3)

    # Local 6x6 arcmin (0.01 deg^2) single-tile Poisson chance-alignment odds
    loc = cat["local_6x6_density"]
    area_arcsec2 = 0.01 * (3600.0 ** 2)
    rho_all = int(loc["n_all"]) / area_arcsec2
    rho_col = int(loc["n_col"]) / area_arcsec2
    p_all = 1.0 - math.exp(-math.pi * (sep_arcsec ** 2) * rho_all)
    p_col = 1.0 - math.exp(-math.pi * (sep_arcsec ** 2) * rho_col)

    # AllWISE W1-W2
    aw = cat.get("allwise") or {}
    w1_w2 = round(float(aw["W1mag"]) - float(aw["W2mag"]), 3) if aw.get("W1mag") and aw.get("W2mag") else None

    # Optional radio spectral index (1.4 GHz NVSS to 3.0 GHz VLASS)
    radio_alpha = None
    if cat.get("nvss") and cat.get("vlass"):
        s14 = float(cat["nvss"]["S1.4"])
        s30 = float(cat["vlass"]["Ftot"])
        radio_alpha = round(math.log(s30 / s14) / math.log(3.0 / 1.4), 2)

    # Controls summary
    n_ctrl = len(ctrls)
    n_fp = sum(1 for c in ctrls if str(c["fp_flag"]).lower() == "true")
    max_ctrl_vis = max(float(c["vis_chi2_red_pct"]) for c in ctrls)
    max_ctrl_h = max(float(c["h_chi2_red_pct"]) for c in ctrls)

    out = {
        "id": "euclid-dr1-j1355-6908-achromatic-dual-qso",
        "name": "EUCL J135520.05+690849.6",
        "ra_a_deg": round(ra_a, 6), "dec_a_deg": round(dec_a, 6),
        "ra_b_deg": round(ra_b, 6), "dec_b_deg": round(dec_b, 6),
        "sep_arcsec": sep_arcsec, "pa_deg": pa_deg,
        "z_spec": round(z_spec, 4), "z_err": round(z_err, 4),
        "kpc_per_arcsec": kpc_per_arcsec, "proj_kpc": proj_kpc,
        "vis_det_a": vis_det_a, "vis_det_b": vis_det_b,
        "vis_psf_a": vis_psf_a, "vis_psf_b": vis_psf_b, "det_minus_psf_b": det_minus_psf_b,
        "vh_a": vh_a, "vh_b": vh_b, "dvh_templfit": dvh_templfit, "spread_4band": spread_4band,
        "dvh_rot180_psf_matched": cat["rot180_psf_matched_dvh"],
        "w1_minus_w2": w1_w2, "radio_alpha_1p4_3p0": radio_alpha,
        "local_6x6": {
            "vis_cutoff": loc["vis_cutoff"],
            "n_all": int(loc["n_all"]), "density_all_deg2": int(loc["n_all"]) * 100,
            "p_all": float(f"{p_all:.2e}"),
            "n_col": int(loc["n_col"]), "density_col_deg2": int(loc["n_col"]) * 100,
            "p_col": float(f"{p_col:.2e}"),
        },
        "controls": {
            "n_total": n_ctrl, "n_fp": n_fp,
            "max_vis_chi2_red_pct": round(max_ctrl_vis, 2),
            "max_h_chi2_red_pct": round(max_ctrl_h, 2),
        },
        "photometry_table": phot_table,
        "measurements_4band": meas,
        "known_check_date": kc["date"],
        "plot_series": {"comp_a": pts_a, "comp_b": pts_b},
    }
    (HERE / "reproduce_output.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(json.dumps({
        "id": out["id"], "sep_arcsec": sep_arcsec, "pa_deg": pa_deg,
        "z_spec": out["z_spec"], "proj_kpc": proj_kpc,
        "dvh_templfit": dvh_templfit, "dvh_180": out["dvh_rot180_psf_matched"],
        "p_all": out["local_6x6"]["p_all"], "p_col": out["local_6x6"]["p_col"],
        "controls_fp": f"{n_fp}/{n_ctrl}",
    }, indent=2))


if __name__ == "__main__":
    main()
