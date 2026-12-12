#!/usr/bin/env python3
"""
Deterministic, stdlib-only reproduction script for this SPHEREx DR1 white-dwarf
warm-debris-disk candidate. Reads only the bundled CSV/JSON files in this directory
and reproduces every quoted spectral bin, chi-squared model comparison, emitting-area
calculation, empirical SPHEREx template ranking, chance-alignment probability, and
plot series point without third-party dependencies.
"""
from __future__ import annotations

import csv
import json
import math
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

R_SUN_CM = 6.957e10
R_JUP_CM = 7.1492e9
PC_CM = 3.085677581e18
C_CMS = 2.99792458e10
H_ERG = 6.62607015e-27
KB_ERG = 1.380649e-16

BINS = [
    (0.75, 0.92), (0.92, 1.11),
    (1.11, 1.35), (1.35, 1.64),
    (1.64, 2.00), (2.00, 2.42),
    (2.42, 2.85), (2.85, 3.15), (3.15, 3.50), (3.50, 3.82),
    (3.82, 4.12), (4.12, 4.42),
    (4.42, 4.72), (4.72, 5.02),
]


def planck_norm(wl_um: float, T_K: float) -> float:
    x = min(max(14387.76877 / (wl_um * max(T_K, 50.0)), 1e-4), 700.0)
    b = (wl_um ** -3) / math.expm1(x)
    x4 = min(max(14387.76877 / (4.0 * max(T_K, 50.0)), 1e-4), 700.0)
    b4 = (4.0 ** -3) / math.expm1(x4)
    return b / b4


def mad_sigma(vals: list[float]) -> float:
    med = statistics.median(vals)
    return 1.4826 * statistics.median([abs(v - med) for v in vals])


def weighted_bin(rows: list[dict], lo: float, hi: float, fkey: str, ekey: str) -> dict | None:
    pts = []
    for r in rows:
        try:
            wl = float(r["wl_um"])
            f = float(r[fkey])
            e = float(r[ekey])
        except (ValueError, KeyError, TypeError):
            continue
        if lo <= wl < hi and math.isfinite(f) and math.isfinite(e) and e > 0:
            pts.append((f, e))
    if not pts:
        return None
    fs = [p[0] for p in pts]
    es = [p[1] for p in pts]
    if len(fs) >= 4:
        med = statistics.median(fs)
        sc = max(mad_sigma(fs), statistics.median(es))
        kept = [(f, e) for f, e in pts if abs(f - med) <= 3.5 * sc]
        if len(kept) >= 2:
            fs = [p[0] for p in kept]
            es = [p[1] for p in kept]
    ws = [1.0 / (e * e) for e in es]
    sw = sum(ws)
    fm = sum(w * f for w, f in zip(ws, fs)) / sw
    em = 1.0 / math.sqrt(sw)
    if len(fs) >= 3:
        em = max(em, mad_sigma(fs) / math.sqrt(len(fs)))
    return {
        "wl_lo": lo,
        "wl_hi": hi,
        "wl_mid": round(0.5 * (lo + hi), 4),
        "n_pts": len(fs),
        "flux_ujy": round(fm, 2),
        "err_ujy": round(em, 2),
        "snr": round(fm / em, 2) if em > 0 else 0.0,
    }


def wmean_window(rows: list[dict], lo: float, hi: float, fkey: str = "flux13_ujy", ekey: str = "err13_ujy") -> tuple[float | None, float | None, int]:
    pts = []
    for r in rows:
        try:
            wl = float(r["wl_um"])
            f = float(r[fkey])
            e = float(r[ekey])
        except (ValueError, KeyError, TypeError):
            continue
        if lo <= wl <= hi and math.isfinite(f) and math.isfinite(e) and e > 0:
            pts.append((f, e))
    if not pts:
        return None, None, 0
    fs = [p[0] for p in pts]
    es = [p[1] for p in pts]
    ws = [1.0 / (e * e) for e in es]
    sw = sum(ws)
    fm = sum(w * f for w, f in zip(ws, fs)) / sw
    em = 1.0 / math.sqrt(sw)
    if len(fs) >= 3:
        em = max(em, mad_sigma(fs) / math.sqrt(len(fs)))
    return round(fm, 2), round(em, 2), len(fs)


def solve_nnls_2x2(b1: list[float], b2: list[float], fl: list[float], er: list[float]) -> tuple[float, float, float]:
    """Exact non-negative 2-component weighted least squares in pure stdlib Python."""
    a11 = sum((x / e) ** 2 for x, e in zip(b1, er))
    a22 = sum((y / e) ** 2 for y, e in zip(b2, er))
    a12 = sum((x * y) / (e * e) for x, y, e in zip(b1, b2, er))
    r1 = sum((x * f) / (e * e) for x, f, e in zip(b1, fl, er))
    r2 = sum((y * f) / (e * e) for y, f, e in zip(b2, fl, er))
    det = a11 * a22 - a12 * a12
    cands = []
    if det > 1e-30:
        c0 = (a22 * r1 - a12 * r2) / det
        c1 = (-a12 * r1 + a11 * r2) / det
        if c0 >= 0.0 and c1 >= 0.0:
            cands.append((c0, c1))
    # Boundary solutions
    c0_only = max(0.0, r1 / max(a11, 1e-30))
    c1_only = max(0.0, r2 / max(a22, 1e-30))
    cands.extend([(c0_only, 0.0), (0.0, c1_only)])
    best_chi2, best_c0, best_c1 = 1e30, 0.0, 0.0
    for c0, c1 in cands:
        chi2 = sum(((f - (c0 * x + c1 * y)) / e) ** 2 for x, y, f, e in zip(b1, b2, fl, er))
        if chi2 < best_chi2:
            best_chi2, best_c0, best_c1 = chi2, c0, c1
    return best_chi2, best_c0, best_c1


def fit_sed(wls: list[float], fls: list[float], ers: list[float], teff_wd: float, anchor_opt: bool = False) -> dict:
    b_wd = [planck_norm(w, teff_wd) for w in wls]
    if anchor_opt:
        opt_idx = [i for i, w in enumerate(wls) if w < 0.95]
        num = sum((fls[i] * b_wd[i]) / (ers[i] ** 2) for i in opt_idx)
        den = sum((b_wd[i] ** 2) / (ers[i] ** 2) for i in opt_idx)
        s_wd0 = max(0.0, num / max(den, 1e-30))
    else:
        num = sum((f * b) / (e * e) for f, b, e in zip(fls, b_wd, ers))
        den = sum((b * b) / (e * e) for b, e in zip(b_wd, ers))
        s_wd0 = max(0.0, num / max(den, 1e-30))
    chi2_wd = sum(((f - s_wd0 * b) / e) ** 2 for f, b, e in zip(fls, b_wd, ers))

    def scan_temp(t_lo: float, t_hi: float, n_grid: int = 80) -> dict:
        best = {"chi2": 1e30, "T": 0.0, "s_wd": 0.0, "s_2": 0.0}
        for k in range(n_grid):
            T2 = t_lo + (t_hi - t_lo) * (k / max(n_grid - 1, 1))
            b2 = [planck_norm(w, T2) for w in wls]
            chi2, c0, c1 = solve_nnls_2x2(b_wd, b2, fls, ers)
            if chi2 < best["chi2"]:
                best = {"chi2": chi2, "T": T2, "s_wd": c0, "s_2": c1}
        return best

    m_comp = scan_temp(2100.0, 3800.0, 80)
    m_dust = scan_temp(500.0, 1750.0, 80)

    # Integrate F_lambda ~ F_nu / wl^2 on log grid 0.04..80 um for L_IR / L_WD
    n_g = 2000
    ln0, ln1 = math.log(0.04), math.log(80.0)
    grid = [math.exp(ln0 + (ln1 - ln0) * i / (n_g - 1)) for i in range(n_g)]
    fwd = [m_dust["s_wd"] * planck_norm(w, teff_wd) / (w * w) for w in grid]
    fdu = [m_dust["s_2"] * planck_norm(w, m_dust["T"]) / (w * w) for w in grid]
    l_wd = sum(0.5 * (fwd[i] + fwd[i + 1]) * (grid[i + 1] - grid[i]) for i in range(n_g - 1))
    l_du = sum(0.5 * (fdu[i] + fdu[i + 1]) * (grid[i + 1] - grid[i]) for i in range(n_g - 1))
    frac_pct = 100.0 * (l_du / l_wd) if l_wd > 0 else 0.0

    pred_w1_wd = m_dust["s_wd"] * planck_norm(3.3526, teff_wd)
    pred_w2_wd = m_dust["s_wd"] * planck_norm(4.6028, teff_wd)

    return {
        "n_pts": len(wls),
        "teff_wd_K": round(teff_wd, 1),
        "chi2_wd_only": round(chi2_wd, 2),
        "chi2_wd_comp": round(m_comp["chi2"], 2),
        "T_comp_K": round(m_comp["T"], 1),
        "chi2_wd_dust": round(m_dust["chi2"], 2),
        "T_dust_K": round(m_dust["T"], 1),
        "dchi2_dust_vs_wd": round(chi2_wd - m_dust["chi2"], 2),
        "dchi2_dust_vs_comp": round(m_comp["chi2"] - m_dust["chi2"], 2),
        "s_wd_4um_ujy": round(m_dust["s_wd"], 3),
        "s_dust_4um_ujy": round(m_dust["s_2"], 2),
        "pred_wd_w1_ujy": round(pred_w1_wd, 2),
        "pred_wd_w2_ujy": round(pred_w2_wd, 2),
        "L_IR_over_L_WD_pct": round(frac_pct, 3),
    }


def linear_interp(x: float, xs: list[float], ys: list[float]) -> float:
    if x <= xs[0]:
        return ys[0]
    if x >= xs[-1]:
        return ys[-1]
    for i in range(len(xs) - 1):
        if xs[i] <= x <= xs[i + 1]:
            t = (x - xs[i]) / max(xs[i + 1] - xs[i], 1e-12)
            return ys[i] + t * (ys[i + 1] - ys[i])
    return ys[-1]


def compute_all() -> dict:
    with (HERE / "spherex_l2_spectrum.csv").open("r", encoding="utf-8") as fh:
        l2_rows = list(csv.DictReader(fh))
    with (HERE / "optical_wise_sed.csv").open("r", encoding="utf-8") as fh:
        sed_rows = list(csv.DictReader(fh))
    meta = json.loads((HERE / "controls_and_benchmarks.json").read_text(encoding="utf-8"))

    teff_wd = float(meta["target"]["teff_gf21_K"])
    dist_pc = float(meta["target"]["dist_pc_dr4"])

    # 1. Bin native SPHEREx DR1 Level-2 (6.15"/px, r_ap=1.35 px = 8.3")
    binned = [b for lo, hi in BINS if (b := weighted_bin(l2_rows, lo, hi, "flux13_ujy", "err13_ujy")) is not None]

    # Macro-band summary & multi-aperture growth test
    f_d1, e_d1, n_d1 = wmean_window(l2_rows, 0.75, 1.11, "flux13_ujy", "err13_ujy")
    f_h, e_h, n_h = wmean_window(l2_rows, 1.35, 1.80, "flux13_ujy", "err13_ujy")
    f_k, e_k, n_k = wmean_window(l2_rows, 2.00, 2.42, "flux13_ujy", "err13_ujy")
    f_w2_13, e_w2_13, n_w2 = wmean_window(l2_rows, 3.80, 5.00, "flux13_ujy", "err13_ujy")
    f_w2_16, e_w2_16, _ = wmean_window(l2_rows, 3.80, 5.00, "flux16_ujy", "err16_ujy")
    f_w2_20, e_w2_20, _ = wmean_window(l2_rows, 3.80, 5.00, "flux20_ujy", "err20_ujy")
    f_pah, e_pah, n_pah = wmean_window(l2_rows, 3.20, 3.38, "flux13_ujy", "err13_ujy")
    f_pcont_lo, e_plo, n_plo = wmean_window(l2_rows, 2.85, 3.18, "flux13_ujy", "err13_ujy")
    f_pcont_hi, e_phi, n_phi = wmean_window(l2_rows, 3.42, 3.75, "flux13_ujy", "err13_ujy")

    # 3.8-5.0 um astrometric centroid offset on SNR >= 2.0 frames
    dras, ddecs, coffs = [], [], []
    for r in l2_rows:
        try:
            if 3.80 <= float(r["wl_um"]) <= 5.00 and float(r["snr16"]) >= 2.0:
                dras.append(float(r["dra_as"]))
                ddecs.append(float(r["ddec_as"]))
                coffs.append(float(r["c_off_as"]))
        except (ValueError, TypeError):
            pass

    # 2. L2-only SED fit (0.75-5.0 um)
    w_l2 = [b["wl_mid"] for b in binned]
    f_l2 = [b["flux_ujy"] for b in binned]
    e_l2 = [max(b["err_ujy"], 0.04 * abs(b["flux_ujy"])) for b in binned]
    l2_fit = fit_sed(w_l2, f_l2, e_l2, teff_wd, anchor_opt=False)

    # 3. Joint Optical (PS1/Gaia) + SPHEREx L2 SED fit
    opt_pts = []
    wise_pts = []
    for r in sed_rows:
        pt = {
            "band": r["band"],
            "wl_um": float(r["wl_um"]),
            "mag": float(r["mag"]),
            "mag_err": float(r["mag_err"]),
            "flux_ujy": float(r["flux_ujy"]),
            "err_ujy": float(r["err_ujy"]),
        }
        if r["band"].startswith(("PS1_", "Gaia_", "GALEX_")):
            opt_pts.append(pt)
        else:
            wise_pts.append(pt)

    w_j = [p["wl_um"] for p in opt_pts] + [b["wl_mid"] for b in binned]
    f_j = [p["flux_ujy"] for p in opt_pts] + [b["flux_ujy"] for b in binned]
    e_j = [max(p["err_ujy"], 0.05 * p["flux_ujy"]) for p in opt_pts] + [max(b["err_ujy"], 0.05 * abs(b["flux_ujy"])) for b in binned]
    joint_fit = fit_sed(w_j, f_j, e_j, teff_wd, anchor_opt=True)

    # Excess multiplier at 4.6 um (both SPHEREx L2 and CatWISE W2 vs bare WD photosphere)
    w2_mult_l2 = round(f_w2_13 / joint_fit["pred_wd_w2_ujy"], 1) if (f_w2_13 and joint_fit["pred_wd_w2_ujy"] > 0) else None
    cw_w2_flux = next((p["flux_ujy"] for p in wise_pts if p["band"] == "CatWISE_W2"), None)
    w2_mult_cw = round(cw_w2_flux / joint_fit["pred_wd_w2_ujy"], 1) if (cw_w2_flux and joint_fit["pred_wd_w2_ujy"] > 0) else None

    # 4. Exact Stefan-Boltzmann emitting radius at Gaia DR4 distance
    wl_cm = 4.0e-4
    nu = C_CMS / wl_cm
    b_nu = (2.0 * H_ERG * (nu ** 3) / (C_CMS ** 2)) / math.expm1((H_ERG * nu) / (KB_ERG * joint_fit["T_dust_K"]))
    omega_sr = (joint_fit["s_dust_4um_ujy"] * 1e-29) / b_nu
    r_eff_cm = (dist_pc * PC_CM) * math.sqrt(omega_sr / math.pi)
    r_jup = round(r_eff_cm / R_JUP_CM, 2)
    r_sun = round(r_eff_cm / R_SUN_CM, 3)

    # 5. Direct empirical SPHEREx DR1 template chi2 ranking
    emp_rank = []
    for tmpl in meta["empirical_benchmarks"]:
        tx = [float(p["wl_mid"]) for p in tmpl["binned"]]
        ty = [float(p["flux_ujy"]) for p in tmpl["binned"]]
        ft = [linear_interp(w, tx, ty) for w in w_l2]
        num = sum((f * t) / (e * e) for f, t, e in zip(f_l2, ft, e_l2))
        den = sum((t * t) / (e * e) for t, e in zip(ft, e_l2))
        sc = max(0.0, num / max(den, 1e-30))
        chi2 = sum(((f - sc * t) / e) ** 2 for f, t, e in zip(f_l2, ft, e_l2))
        emp_rank.append({
            "template": tmpl["name"],
            "class": tmpl["class"],
            "label": tmpl["label"],
            "chi2": round(chi2, 2),
            "red_chi2": round(chi2 / max(len(w_l2) - 1, 1), 2),
        })
    emp_rank.sort(key=lambda x: x["chi2"])

    # 6. Chance-alignment Poisson calculation from empirical 1-deg CatWISE count
    ca = meta["chance_alignment"]
    rho = float(ca["n_in_1deg_radius"]) / math.pi
    cone = math.pi * ((float(ca["sep_as"]) / 3600.0) ** 2)
    p_single = rho * cone
    exp_72k = 72314.0 * p_single
    p_72k = 1.0 - math.exp(-exp_72k)

    # 7. Viewer plot curves (pure WD photosphere & WD + warm debris disk across 0.45-5.0 um)
    curve_wls = [round(0.48 + (5.00 - 0.48) * i / 45.0, 3) for i in range(46)]
    wd_curve = [[w, round(joint_fit["s_wd_4um_ujy"] * planck_norm(w, teff_wd), 2)] for w in curve_wls]
    comb_curve = [
        [w, round(joint_fit["s_wd_4um_ujy"] * planck_norm(w, teff_wd) + joint_fit["s_dust_4um_ujy"] * planck_norm(w, joint_fit["T_dust_K"]), 2)]
        for w in curve_wls
    ]
    l2_plot_pts = [[b["wl_mid"], b["flux_ujy"], b["err_ujy"]] for b in binned]
    opt_plot_pts = [[round(p["wl_um"], 4), round(p["flux_ujy"], 2), round(p["err_ujy"], 2)] for p in sorted(opt_pts, key=lambda x: x["wl_um"])]
    wise_plot_pts = [[round(p["wl_um"], 4), round(p["flux_ujy"], 2), round(p["err_ujy"], 2)] for p in wise_pts if p["band"].startswith("CatWISE_")]

    return {
        "target": meta["target"],
        "l2_n_frames": len(l2_rows),
        "l2_bands": {
            "D1": [f_d1, e_d1, n_d1],
            "H": [f_h, e_h, n_h],
            "K": [f_k, e_k, n_k],
            "W2_r135": [f_w2_13, e_w2_13, n_w2],
            "W2_r165": [f_w2_16, e_w2_16, n_w2],
            "W2_r210": [f_w2_20, e_w2_20, n_w2],
            "W2_snr_r135": round(f_w2_13 / e_w2_13, 2) if (f_w2_13 and e_w2_13) else None,
            "W2_over_H": round(f_w2_13 / f_h, 2) if (f_w2_13 and f_h and f_h > 0) else None,
            "W2_over_K": round(f_w2_13 / f_k, 2) if (f_w2_13 and f_k and f_k > 0) else None,
            "PAH_3p3": [f_pah, e_pah, n_pah],
            "PAH_cont_lo": [f_pcont_lo, e_plo, n_plo],
            "PAH_cont_hi": [f_pcont_hi, e_phi, n_phi],
        },
        "w2_centroid_as": {
            "n_frames_snr2": len(dras),
            "med_dra": round(statistics.median(dras), 2) if dras else None,
            "med_ddec": round(statistics.median(ddecs), 2) if ddecs else None,
            "med_radial_off": round(statistics.median(coffs), 2) if coffs else None,
        },
        "l2_binned": binned,
        "l2_only_fit": l2_fit,
        "joint_fit": joint_fit,
        "w2_excess_mult_l2": w2_mult_l2,
        "w2_excess_mult_catwise": w2_mult_cw,
        "emitting_area": {
            "R_eff_Rjup": r_jup,
            "R_eff_Rsun": r_sun,
            "area_vs_1Rjup_BD": round(r_jup * r_jup, 1),
        },
        "empirical_template_ranking": emp_rank,
        "chance_alignment": {
            "n_in_1deg": int(ca["n_in_1deg_radius"]),
            "rho_per_deg2": round(rho, 2),
            "sep_as": float(ca["sep_as"]),
            "p_single": float(f"{p_single:.3e}"),
            "expected_in_72314": round(exp_72k, 4),
            "p_allsky_72314": round(p_72k, 4),
        },
        "ztf_dr24": meta["ztf_dr24"],
        "field_controls": meta["field_controls"],
        "blank_sky_l2": meta["blank_sky_l2"],
        "plot_series": {
            "l2_binned": l2_plot_pts,
            "optical": opt_plot_pts,
            "catwise": wise_plot_pts,
            "wd_model": wd_curve,
            "wd_dust_model": comb_curve,
        },
    }


def main() -> None:
    res = compute_all()
    if "--json" in sys.argv:
        print(json.dumps(res, indent=2))
        return
    t = res["target"]
    jf = res["joint_fit"]
    lf = res["l2_only_fit"]
    b = res["l2_bands"]
    ea = res["emitting_area"]
    ca = res["chance_alignment"]
    print(f"=== {t['name']} ({t['gaia_id']}) ===")
    print(f"ICRS: ({t['ra_deg']:.6f}, {t['dec_deg']:+.6f}) | d = {t['dist_pc_dr4']:.1f} pc (Gaia DR4 plx={t['plx_dr4']:.4f} mas, RUWE={t['ruwe_dr4']:.3f})")
    print(f"SPHEREx DR1 L2 ({res['l2_n_frames']} frames, 6.15\"/px): D1={b['D1'][0]}+/-{b['D1'][1]} H={b['H'][0]}+/-{b['H'][1]} K={b['K'][0]}+/-{b['K'][1]} W2(r=8.3\")={b['W2_r135'][0]}+/-{b['W2_r135'][1]} uJy (SNR={b['W2_snr_r135']})")
    print(f"Aperture growth check (3.8-5.0 um): r=8.3\" -> {b['W2_r135'][0]} uJy | r=10.1\" -> {b['W2_r165'][0]} uJy | r=12.9\" -> {b['W2_r210'][0]} uJy")
    print(f"W2 excess vs bare WD ({jf['pred_wd_w2_ujy']} uJy): {res['w2_excess_mult_l2']}x (SPHEREx L2) / {res['w2_excess_mult_catwise']}x (CatWISE2020)")
    print(f"L2-only SED fit (14 bins): chi2(WD)={lf['chi2_wd_only']} | chi2(WD+comp)={lf['chi2_wd_comp']} | chi2(WD+dust {lf['T_dust_K']}K)={lf['chi2_wd_dust']} | dchi2(d-WD)={lf['dchi2_dust_vs_wd']} dchi2(d-comp)={lf['dchi2_dust_vs_comp']}")
    print(f"Joint Optical+L2 fit ({jf['n_pts']} pts): chi2(WD)={jf['chi2_wd_only']} | chi2(WD+comp)={jf['chi2_wd_comp']} | chi2(WD+dust {jf['T_dust_K']}K)={jf['chi2_wd_dust']} | dchi2(d-WD)={jf['dchi2_dust_vs_wd']} dchi2(d-comp)={jf['dchi2_dust_vs_comp']} | L_IR/L_WD={jf['L_IR_over_L_WD_pct']}%")
    print(f"Stefan-Boltzmann emitting area: R_eff = {ea['R_eff_Rjup']} R_Jup ({ea['R_eff_Rsun']} R_Sun) = {ea['area_vs_1Rjup_BD']}x area of a 1 R_Jup brown dwarf")
    print(f"Empirical SPHEREx template top 4: {[(r['template'], r['class'], r['chi2']) for r in res['empirical_template_ranking'][:4]]}")
    print(f"Empirical chance alignment: rho={ca['rho_per_deg2']}/deg^2, sep={ca['sep_as']}\", p_single={ca['p_single']:.2e}, p_allsky(72,314 WDs)={ca['p_allsky_72314']:.4f}")


if __name__ == "__main__":
    main()
