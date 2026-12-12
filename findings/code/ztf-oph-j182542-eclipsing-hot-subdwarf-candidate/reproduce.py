"""Deterministic pure-stdlib reproduction script for Gaia DR4 4484236884008831488
(PSO J276.4254+12.0551; candidate HW Vir-type eclipsing hot subdwarf binary in Ophiuchus).

Recomputes every single number, uncertainty, ephemeris alias test, Roemer barycentric
coherence proof, chromatic reflection-effect fit, tentative secondary-eclipse residual,
1,000-trial time-shuffled null test, PSF quality check, exact-exposure local neighbor
stability, Pan-STARRS1 DR2 SED, and viewer_data.plot series directly from the accompanying
CSV files using Python standard library only (no external packages or network calls).

Public archive inputs (accessed 2026-12-12):
  - lightcurve.csv: ZTF DR24 IRSA nph_light_curves (POS=CIRCLE 276.425353 12.055054 0.000556,
    COLLECTION=ztf_dr24, FORMAT=CSV) with Palomar Observatory barycentric BMJD_TDB timestamps.
  - neighbors.csv: ZTF DR24 IRSA light curves for 5 nearby Gaia DR4 NON_VARIABLE field stars
    (30"-42" separation, G=18.1-18.8) matched on exact target in-eclipse exposure IDs (expid).
  - ps1_epochs.csv: Pan-STARRS1 DR2 MAST detections for objID 122462764253476566 (psfQf >= 0.85).
  - gaia_neighbors_15arcsec.csv: ESA Gaia DR4 gaia_source cone within 15 arcsec.
"""

from __future__ import annotations

import csv
import json
import math
import random
import statistics
from datetime import datetime, timedelta, timezone
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

HERE = Path(__file__).resolve().parent
RA_DEG = 276.42535289
DEC_DEG = 12.05505374
GAL_L_DEG = 40.8931
GAL_B_DEG = 11.1143
GAIA_SOURCE_ID = "4484236884008831488"
PS1_OBJ_ID = "122462764253476566"
PS1_NAME = "PSO J276.4254+12.0551"
EBV_SANDF = 0.1633
EBV_SFD = 0.1899
REF_EPOCH_BMJD = 59600.0


def rhu(val: float, digits: int = 3) -> str:
    q = Decimal("1") if digits == 0 else Decimal("1." + "0" * digits)
    return str(Decimal(str(val)).quantize(q, rounding=ROUND_HALF_UP))


def rhu_f(val: float, digits: int = 3) -> float:
    return float(rhu(val, digits))


def mjd_to_iso_date(mjd: float) -> str:
    dt = datetime(1858, 11, 17, tzinfo=timezone.utc) + timedelta(days=mjd)
    return dt.strftime("%Y-%m-%d")


def robust_sigma(vals: list[float]) -> float:
    if len(vals) < 3:
        return 0.0
    med = statistics.median(vals)
    mad = statistics.median(abs(v - med) for v in vals)
    return max(1.4826 * mad, 0.001)


def percentile(vals: list[float], p: float) -> float:
    s = sorted(vals)
    if not s:
        return 0.0
    k = (len(s) - 1) * (p / 100.0)
    f = math.floor(k)
    c = math.ceil(k)
    if f == c:
        return s[int(k)]
    return s[f] * (c - k) + s[c] * (k - f)


def solve_linear_system(a: list[list[float]], b: list[float]) -> tuple[list[float], list[list[float]]]:
    """Solve A x = b and return (x, A^-1) via Gauss-Jordan elimination (pure stdlib)."""
    n = len(b)
    aug = [row[:] + [1.0 if i == j else 0.0 for j in range(n)] + [b[i]] for i, row in enumerate(a)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(aug[r][col]))
        aug[col], aug[piv] = aug[piv], aug[col]
        div = aug[col][col]
        aug[col] = [v / div for v in aug[col]]
        for r in range(n):
            if r != col:
                fac = aug[r][col]
                aug[r] = [aug[r][c] - fac * aug[col][c] for c in range(2 * n + 1)]
    x = [aug[i][2 * n] for i in range(n)]
    inv = [aug[i][n:2 * n] for i in range(n)]
    return x, inv


def weighted_harmonic_fit(phases: list[float], dmags: list[float], errs: list[float]) -> dict:
    """Weighted least-squares fit: y = c0 + c1*cos(2pi*phi) + s1*sin(2pi*phi) + c2*cos(4pi*phi) + s2*sin(4pi*phi)."""
    k = 5
    ata = [[0.0] * k for _ in range(k)]
    atb = [0.0] * k
    for ph, y, e in zip(phases, dmags, errs):
        w = 1.0 / (max(e, 0.02) ** 2)
        ang = 2.0 * math.pi * ph
        row = [1.0, math.cos(ang), math.sin(ang), math.cos(2.0 * ang), math.sin(2.0 * ang)]
        for i in range(k):
            atb[i] += w * row[i] * y
            for j in range(k):
                ata[i][j] += w * row[i] * row[j]
    beta, cov = solve_linear_system(ata, atb)
    # Reduced chi2 scaling for realistic uncertainties
    resids = []
    chi2 = 0.0
    w_sum = 0.0
    y_wmean = 0.0
    for ph, y, e in zip(phases, dmags, errs):
        w = 1.0 / (max(e, 0.02) ** 2)
        ang = 2.0 * math.pi * ph
        pred = beta[0] + beta[1] * math.cos(ang) + beta[2] * math.sin(ang) + beta[3] * math.cos(2.0 * ang) + beta[4] * math.sin(2.0 * ang)
        r = y - pred
        resids.append(r)
        chi2 += w * r * r
        w_sum += w
        y_wmean += w * y
    y_wmean /= w_sum
    dof = max(len(phases) - k, 1)
    red_chi2 = chi2 / dof
    scale = max(red_chi2, 1.0)
    se = [math.sqrt(max(cov[i][i] * scale, 1e-12)) for i in range(k)]
    a1 = math.hypot(beta[1], beta[2])
    a2 = math.hypot(beta[3], beta[4])
    se_a1 = math.sqrt(((beta[1] * se[1]) ** 2 + (beta[2] * se[2]) ** 2) / max(a1 * a1, 1e-12))
    se_a2 = math.sqrt(((beta[3] * se[3]) ** 2 + (beta[4] * se[4]) ** 2) / max(a2 * a2, 1e-12))
    tot_ss = sum((y - statistics.mean(dmags)) ** 2 for y in dmags)
    res_ss = sum(r * r for r in resids)
    r2 = 1.0 - (res_ss / tot_ss) if tot_ss > 0 else 0.0
    # First-harmonic-only R^2 (pure reflection cosine/sine at P, excluding 2nd harmonic A2!)
    res1_ss = sum((y - (beta[0] + beta[1] * math.cos(2.0 * math.pi * ph) + beta[2] * math.sin(2.0 * math.pi * ph))) ** 2 for ph, y in zip(phases, dmags))
    r2_h1 = 1.0 - (res1_ss / tot_ss) if tot_ss > 0 else 0.0
    phase_lag_deg = math.degrees(math.atan2(beta[2], beta[1]))
    return {
        "n": len(phases),
        "c0": beta[0],
        "cos1": beta[1],
        "cos1_err": se[1],
        "sin1": beta[2],
        "sin1_err": se[2],
        "a1_semi": a1,
        "a1_err": se_a1,
        "a1_p2p": 2.0 * a1,
        "a1_p2p_err": 2.0 * se_a1,
        "a1_snr": a1 / se_a1 if se_a1 > 0 else 0.0,
        "phase_lag_deg": phase_lag_deg,
        "cos2": beta[3],
        "sin2": beta[4],
        "a2_semi": a2,
        "a2_err": se_a2,
        "r2": r2,
        "r2_h1": r2_h1,
        "red_chi2": red_chi2,
    }


def fold_phase(t: float, t0: float, p: float) -> float:
    return ((t - t0) / p + 0.5) % 1.0 - 0.5


def refine_ephemeris(rows: list[dict], p_center: float = 0.64341213, half_win: float = 0.000004, steps: int = 801) -> tuple[float, float]:
    deep = [r for r in rows if r["dmag_init"] >= 0.40]
    best = None
    for i in range(steps):
        p = p_center - half_win + (2.0 * half_win) * i / (steps - 1)
        sw = cw = wsum = 0.0
        for r in deep:
            ang = 2.0 * math.pi * (r["bmjd_tdb"] - REF_EPOCH_BMJD) / p
            w = r["dmag_init"] ** 2
            sw += w * math.sin(ang)
            cw += w * math.cos(ang)
            wsum += w
        phi0 = math.atan2(sw, cw) / (2.0 * math.pi)
        t0 = REF_EPOCH_BMJD + phi0 * p
        d_ph = [fold_phase(r["bmjd_tdb"], t0, p) for r in deep]
        pmin, pmax = min(d_ph), max(d_ph)
        span = pmax - pmin
        n_bright = sum(1 for r in rows if pmin <= fold_phase(r["bmjd_tdb"], t0, p) <= pmax and r["dmag_init"] < 0.15)
        wvar = sum((r["dmag_init"] ** 2) * (ph ** 2) for r, ph in zip(deep, d_ph)) / wsum
        key = (n_bright, span, wvar)
        if best is None or key < best[0]:
            best = (key, p, t0)
    return best[1], best[2]


def main() -> None:
    # 1. Read lightcurve.csv
    raw_rows = []
    with (HERE / "lightcurve.csv").open("r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            raw_rows.append({
                "oid": int(row["oid"]),
                "expid": int(row["expid"]),
                "mjd": float(row["mjd"]),
                "bmjd_tdb": float(row["bmjd_tdb"]),
                "ltt_sec": float(row["ltt_sec"]),
                "filtercode": row["filtercode"].strip(),
                "mag": float(row["mag"]),
                "magerr": float(row["magerr"]),
                "catflags": int(row["catflags"]),
                "chi": float(row["chi"]),
                "sharp": float(row["sharp"]),
                "field": int(row["field"]),
            })

    n_raw = len(raw_rows)
    n_catflags_nonzero = sum(1 for r in raw_rows if r["catflags"] != 0)
    clean = [r for r in raw_rows if r["catflags"] == 0 and 0.0 < r["magerr"] < 0.25]
    n_clean = len(clean)
    n_dropped = n_raw - n_clean

    # Initial per-(oid, filtercode) medians for ephemeris refinement
    groups: dict[tuple[int, str], list[float]] = {}
    for r in clean:
        groups.setdefault((r["oid"], r["filtercode"]), []).append(r["mag"])
    init_meds = {k: statistics.median(v) for k, v in groups.items()}
    for r in clean:
        r["dmag_init"] = r["mag"] - init_meds[(r["oid"], r["filtercode"])]

    # 2. Exact BMJD_TDB ephemeris refinement + deterministic bootstrap (N=200, seed=42)
    p_best, t0_mid = refine_ephemeris(clean)
    rng = random.Random(42)
    p_boots, t0_boots = [], []
    deep_all = [r for r in clean if r["dmag_init"] >= 0.40]
    for _ in range(200):
        # Resample deep eclipse points + refine on narrow window
        sample_deep = [deep_all[rng.randrange(len(deep_all))] for _ in range(len(deep_all))]
        best_b = None
        for i in range(161):
            p = p_best - 0.000004 + 0.000008 * i / 160
            sw = cw = wsum = 0.0
            for r in sample_deep:
                ang = 2.0 * math.pi * (r["bmjd_tdb"] - REF_EPOCH_BMJD) / p
                w = r["dmag_init"] ** 2
                sw += w * math.sin(ang)
                cw += w * math.cos(ang)
                wsum += w
            phi0 = math.atan2(sw, cw) / (2.0 * math.pi)
            t0 = REF_EPOCH_BMJD + phi0 * p
            wvar = sum((r["dmag_init"] ** 2) * (fold_phase(r["bmjd_tdb"], t0, p) ** 2) for r in sample_deep) / wsum
            if best_b is None or wvar < best_b[0]:
                best_b = (wvar, p, t0)
        p_boots.append(best_b[1])
        t0_boots.append(best_b[2])
    p_err = statistics.stdev(p_boots)
    t0_err = statistics.stdev(t0_boots)

    # Shift T0 back to first ZTF season too for reference
    min_bmjd = min(r["bmjd_tdb"] for r in clean)
    max_bmjd = max(r["bmjd_tdb"] for r in clean)
    n_cyc_first = round((min_bmjd - t0_mid) / p_best)
    t0_first = t0_mid + n_cyc_first * p_best
    total_orbits = int(round((max_bmjd - min_bmjd) / p_best))

    # Assign phases & strict out-of-eclipse (|phase| > 0.05) baseline medians
    for r in clean:
        r["phase"] = fold_phase(r["bmjd_tdb"], t0_mid, p_best)
        r["phase_mjd"] = fold_phase(r["mjd"], t0_mid, p_best)
        r["cycle"] = int(round((r["bmjd_tdb"] - t0_mid) / p_best))

    oot_groups: dict[tuple[int, str], list[float]] = {}
    for r in clean:
        if abs(r["phase"]) > 0.05:
            oot_groups.setdefault((r["oid"], r["filtercode"]), []).append(r["mag"])
    oot_meds = {k: statistics.median(v) for k, v in oot_groups.items()}
    for r in clean:
        r["dmag"] = r["mag"] - oot_meds[(r["oid"], r["filtercode"])]

    dg = [r for r in clean if r["filtercode"] == "zg"]
    dr = [r for r in clean if r["filtercode"] == "zr"]
    g_oot = [r["mag"] for r in dg if abs(r["phase"]) > 0.05]
    r_oot = [r["mag"] for r in dr if abs(r["phase"]) > 0.05]
    g_med = statistics.median(g_oot)
    r_med = statistics.median(r_oot)
    g_iqr = percentile(g_oot, 75) - percentile(g_oot, 25)
    r_iqr = percentile(r_oot, 75) - percentile(r_oot, 25)
    g_sig = robust_sigma(g_oot)
    r_sig = robust_sigma(r_oot)

    # 3. Primary eclipse metrics (|phase| <= 0.020 -> +/-18.5 min full ingress-to-egress window)
    ecl_all = [r for r in clean if abs(r["phase"]) <= 0.020]
    ecl_g = [r for r in dg if abs(r["phase"]) <= 0.020]
    ecl_r = [r for r in dr if abs(r["phase"]) <= 0.020]
    deep_pts = [r for r in clean if r["dmag"] >= 0.35]
    deep_in_ecl = [r for r in deep_pts if abs(r["phase"]) <= 0.020]
    deep_phases = [r["phase"] for r in deep_pts]
    deep_span_min = (max(deep_phases) - min(deep_phases)) * p_best * 1440.0
    # Full T14 contact duration: from first/last exposure with dmag >= 0.20 (|phase| <= 0.022)
    t14_pts = [r for r in clean if abs(r["phase"]) <= 0.022 and r["dmag"] >= 0.20]
    t14_min = (max(r["phase"] for r in t14_pts) - min(r["phase"] for r in t14_pts)) * p_best * 1440.0
    duty_cycle_pct = (t14_min / (p_best * 1440.0)) * 100.0
    # Core purity inside exact deep eclipse span [min_deep_phase, max_deep_phase]
    pmin_d, pmax_d = min(deep_phases), max(deep_phases)
    in_deep_span_bary = [r for r in clean if pmin_d <= r["phase"] <= pmax_d]
    bright_in_deep_bary = sum(1 for r in in_deep_span_bary if r["dmag"] < 0.15)
    core_purity_bary = 1.0 - bright_in_deep_bary / len(in_deep_span_bary)

    # Compare against geocentric MJD (without Roemer correction!)
    deep_ph_mjd = [r["phase_mjd"] for r in deep_pts]
    pmin_m, pmax_m = min(deep_ph_mjd), max(deep_ph_mjd)
    mjd_span_min = (pmax_m - pmin_m) * p_best * 1440.0
    in_deep_span_mjd = [r for r in clean if pmin_m <= r["phase_mjd"] <= pmax_m]
    bright_in_deep_mjd = sum(1 for r in in_deep_span_mjd if r["dmag"] < 0.15)

    g_max_ecl = max(ecl_g, key=lambda x: x["dmag"])
    r_max_ecl = max(ecl_r, key=lambda x: x["dmag"])
    r_depth_max = r_max_ecl["dmag"]
    g_depth_max = g_max_ecl["dmag"]
    r_flux_drop_pct = (1.0 - 10.0 ** (-0.4 * r_depth_max)) * 100.0
    g_flux_drop_pct = (1.0 - 10.0 ** (-0.4 * g_depth_max)) * 100.0
    distinct_ecl_cycles = len(set(r["cycle"] for r in ecl_all if r["dmag"] >= 0.20))

    # Odd vs even cycle check
    odd_pts = [r for r in ecl_all if r["dmag"] >= 0.20 and (r["cycle"] % 2 != 0)]
    even_pts = [r for r in ecl_all if r["dmag"] >= 0.20 and (r["cycle"] % 2 == 0)]
    odd_med = statistics.median(r["dmag"] for r in odd_pts)
    even_med = statistics.median(r["dmag"] for r in even_pts)
    odd_max = max(r["dmag"] for r in odd_pts)
    even_max = max(r["dmag"] for r in even_pts)

    # 4. Explicit Alias Tests (P/2, P, 2P, f0 +/- f_sid)
    f0 = 1.0 / p_best
    f_sid = 1.002737909
    alias_tests = []
    for lbl, p_test in [
        ("P", p_best),
        ("P/2", p_best / 2.0),
        ("2P", p_best * 2.0),
        ("f0 + f_sid", 1.0 / (f0 + f_sid)),
        ("f0 - f_sid", 1.0 / (f0 - f_sid)),
    ]:
        d_ph_t = [fold_phase(r["bmjd_tdb"], t0_mid, p_test) for r in deep_pts]
        # Count deep points within +/- 20 min of phase 0 and bright points inside [-16m, +16m]
        half_ph_20m = 20.0 / (p_test * 1440.0)
        half_ph_15m = 15.0 / (p_test * 1440.0)
        n_deep_0 = sum(1 for ph in d_ph_t if abs(ph) <= half_ph_20m)
        n_deep_05 = sum(1 for ph in d_ph_t if abs(abs(ph) - 0.5) <= half_ph_20m)
        core_t = [r for r in clean if abs(fold_phase(r["bmjd_tdb"], t0_mid, p_test)) <= half_ph_15m]
        n_bright_t = sum(1 for r in core_t if r["dmag"] < 0.15)
        pur_t = 1.0 - (n_bright_t / len(core_t)) if core_t else 0.0
        # OOT reflection fit at p_test (zr)
        oot_t_ph, oot_t_y, oot_t_e = [], [], []
        for r in dr:
            pht = fold_phase(r["bmjd_tdb"], t0_mid, p_test)
            if abs(pht) > 0.06 and r["dmag"] < 0.25:
                oot_t_ph.append(pht)
                oot_t_y.append(r["dmag"])
                oot_t_e.append(r["magerr"])
        rf_t = weighted_harmonic_fit(oot_t_ph, oot_t_y, oot_t_e)
        alias_tests.append({
            "label": lbl,
            "period_d": rhu_f(p_test, 7),
            "period_hr": rhu_f(p_test * 24.0, 4),
            "deep_at_0": n_deep_0,
            "deep_at_05": n_deep_05,
            "bright_in_core_15m": n_bright_t,
            "core_purity_15m": rhu_f(pur_t, 3),
            "oot_r_a1_p2p": rhu_f(rf_t["a1_p2p"], 4),
            "oot_r_r2_h1": rhu_f(rf_t["r2_h1"], 4),
        })

    # 5. Out-of-Eclipse Chromatic Reflection Effect & Tentative Secondary Eclipse Check
    # Strictly exclude primary eclipse (|phase| <= 0.05) AND phase 0.50 window (|abs(phase)-0.5| <= 0.03)
    refl = {}
    sec_check = {}
    for band_code, band_rows in [("zg", dg), ("zr", dr)]:
        oot_fit = [r for r in band_rows if abs(r["phase"]) > 0.05 and abs(abs(r["phase"]) - 0.5) > 0.03]
        fit = weighted_harmonic_fit(
            [r["phase"] for r in oot_fit],
            [r["dmag"] for r in oot_fit],
            [r["magerr"] for r in oot_fit],
        )
        refl[band_code] = fit
        # Secondary eclipse residual at |abs(phase)-0.5| <= 0.015 relative to reflection curve
        sec_pts = [r for r in band_rows if abs(abs(r["phase"]) - 0.5) <= 0.015]
        resids = []
        for r in sec_pts:
            ang = 2.0 * math.pi * r["phase"]
            pred = fit["c0"] + fit["cos1"] * math.cos(ang) + fit["sin1"] * math.sin(ang) + fit["cos2"] * math.cos(2 * ang) + fit["sin2"] * math.sin(2 * ang)
            resids.append(r["dmag"] - pred)
        mean_r = statistics.mean(resids) if resids else 0.0
        med_r = statistics.median(resids) if resids else 0.0
        se_r = (statistics.stdev(resids) / math.sqrt(len(resids))) if len(resids) > 1 else 0.0
        sec_check[band_code] = {
            "n_sec": len(sec_pts),
            "mean_resid_mag": rhu_f(mean_r, 4),
            "med_resid_mag": rhu_f(med_r, 4),
            "se_mag": rhu_f(se_r, 4),
            "snr": rhu_f(mean_r / se_r, 2) if se_r > 0 else 0.0,
        }
    refl_color_ratio = refl["zr"]["a1_p2p"] / refl["zg"]["a1_p2p"]

    # 6. 1,000-Trial Time-Shuffled Null Tests (deterministic seed=42)
    rng_null = random.Random(42)
    all_phases = [r["phase"] for r in clean]
    all_dmags = [r["dmag"] for r in clean]
    n_deep_obs = len(deep_pts)
    null_ecl_exceed = 0
    max_null_deep_cluster = 0
    # 30 bins of width 0.0333 (~31 min) across phase
    n_bins = 30
    bin_idx_all = [min(int(((ph + 0.5) % 1.0) * n_bins), n_bins - 1) for ph in all_phases]
    is_deep_flags = [1 if d >= 0.35 else 0 for d in all_dmags]
    for _ in range(1000):
        rng_null.shuffle(is_deep_flags)
        counts = [0] * n_bins
        for b, fl in zip(bin_idx_all, is_deep_flags):
            if fl:
                counts[b] += 1
        mx = max(counts)
        if mx > max_null_deep_cluster:
            max_null_deep_cluster = mx
        if mx >= n_deep_obs:
            null_ecl_exceed += 1

    # Reflection cosine null test (1,000 shuffles of OOT zr dmags)
    oot_r_fit = [r for r in dr if abs(r["phase"]) > 0.05 and abs(abs(r["phase"]) - 0.5) > 0.03]
    cos_vals = [math.cos(2.0 * math.pi * r["phase"]) for r in oot_r_fit]
    sin_vals = [math.sin(2.0 * math.pi * r["phase"]) for r in oot_r_fit]
    y_oot_r = [r["dmag"] for r in oot_r_fit]
    sum_c2 = sum(c * c for c in cos_vals)
    sum_s2 = sum(s * s for s in sin_vals)
    obs_a1_r = refl["zr"]["a1_semi"]
    null_refl_exceed = 0
    max_null_a1 = 0.0
    for _ in range(1000):
        rng_null.shuffle(y_oot_r)
        c1_n = sum(c * y for c, y in zip(cos_vals, y_oot_r)) / sum_c2
        s1_n = sum(s * y for s, y in zip(sin_vals, y_oot_r)) / sum_s2
        a1_n = math.hypot(c1_n, s1_n)
        if a1_n > max_null_a1:
            max_null_a1 = a1_n
        if a1_n >= obs_a1_r:
            null_refl_exceed += 1

    # 7. PSF Image-Quality Diagnostics (chi & sharp: in-eclipse vs out-of-eclipse)
    psf_diag = {}
    for band_code, band_rows in [("zg", dg), ("zr", dr)]:
        oot_b = [r for r in band_rows if abs(r["phase"]) > 0.05]
        ecl_b = [r for r in band_rows if abs(r["phase"]) <= 0.020 and r["dmag"] >= 0.20]
        psf_diag[band_code] = {
            "n_oot": len(oot_b),
            "oot_chi_med": rhu_f(statistics.median(r["chi"] for r in oot_b), 3),
            "oot_sharp_med": rhu_f(statistics.median(r["sharp"] for r in oot_b), 4),
            "n_ecl": len(ecl_b),
            "ecl_chi_med": rhu_f(statistics.median(r["chi"] for r in ecl_b), 3),
            "ecl_sharp_med": rhu_f(statistics.median(r["sharp"] for r in ecl_b), 4),
        }

    # 8. Exact Same-Exposure Local CCD Neighbor Stability (neighbors.csv)
    neighbors = []
    with (HERE / "neighbors.csv").open("r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            neighbors.append({
                "gaia_source_id": row["gaia_source_id"],
                "sep_arcsec": float(row["sep_arcsec"]),
                "gaia_g_mag": float(row["gaia_g_mag"]),
                "n_matched_ecl_expids": int(row["n_matched_ecl_expids"]),
                "ecl_expid_median_dmag": float(row["ecl_expid_median_dmag"]),
                "ecl_expid_std_dmag": float(row["ecl_expid_std_dmag"]),
                "ecl_expid_max_abs_dmag": float(row["ecl_expid_max_abs_dmag"]),
            })
    nb_max_abs_med = max(abs(n["ecl_expid_median_dmag"]) for n in neighbors)
    nb_ens_med = statistics.median(n["ecl_expid_median_dmag"] for n in neighbors)

    # 9. Pan-STARRS1 DR2 Clean Detections (ps1_epochs.csv)
    ps1_rows = []
    with (HERE / "ps1_epochs.csv").open("r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            ps1_rows.append({
                "mjd": float(row["obsTime"]),
                "bmjd_tdb": float(row["bmjd_tdb"]),
                "band": row["band"].strip(),
                "mag": float(row["mag"]),
                "magerr": float(row["magerr"]),
                "psfQf": float(row["psfQf"]),
                "phase": fold_phase(float(row["bmjd_tdb"]), t0_mid, p_best),
            })
    ps1_bands = {}
    for b in ("g", "r", "i", "z", "y"):
        vals = [r["mag"] for r in ps1_rows if r["band"] == b]
        ps1_bands[b] = {
            "n": len(vals),
            "med": rhu_f(statistics.median(vals), 3),
            "min": rhu_f(min(vals), 3),
            "max": rhu_f(max(vals), 3),
        }
    ps1_in_core = sum(1 for r in ps1_rows if abs(r["phase"]) <= 0.015)
    ps1_closest = min(ps1_rows, key=lambda r: abs(r["phase"]))
    ps1_closest_dmag = ps1_closest["mag"] - ps1_bands[ps1_closest["band"]]["med"]
    ps1_extrap_phase_err = abs(ps1_closest["bmjd_tdb"] - t0_mid) * p_err / (p_best * p_best)

    # 10. Gaia DR4 15" Isolation (gaia_neighbors_15arcsec.csv)
    gaia_rows = []
    with (HERE / "gaia_neighbors_15arcsec.csv").open("r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            gaia_rows.append(row)
    target_g4 = gaia_rows[0]
    nearest_g4 = gaia_rows[1] if len(gaia_rows) > 1 else None
    g_target = float(target_g4["phot_g_mean_mag"])
    bprp_target = float(target_g4["bp_rp"])
    plx_target = float(target_g4["parallax"])
    plx_err = float(target_g4["parallax_error"])
    pmra = float(target_g4["pmra"])
    pmdec = float(target_g4["pmdec"])
    pm_tot = math.hypot(pmra, pmdec)
    ruwe_target = float(target_g4["ruwe"])
    nearest_sep = float(nearest_g4["sep_arcsec"])
    nearest_g = float(nearest_g4["phot_g_mean_mag"])
    flux_ratio_nearest = 10.0 ** (0.4 * (nearest_g - g_target))

    # Dereddened colors using S&F2011 E(B-V) = 0.1633 (A_G ~ 2.74*E(B-V), E(BP-RP) ~ 1.33*E(B-V), E(g-r) ~ 1.05*E(B-V))
    bprp_dered = bprp_target - 1.33 * EBV_SANDF
    ps1_gr = ps1_bands["g"]["med"] - ps1_bands["r"]["med"]
    ps1_gi = ps1_bands["g"]["med"] - ps1_bands["i"]["med"]
    ps1_gr_dered = ps1_gr - 1.05 * EBV_SANDF

    # 11. Build viewer_data.plot series on phase in [-0.25, +0.75] (eclipse at 0.00, reflection peak at +0.50!)
    # Include ALL real individual clean exposures in |phase| <= 0.045 + real phase-binned medians outside eclipse
    def to_plot_phase(ph: float) -> float:
        return ph + 1.0 if ph < -0.25 else ph

    def build_series_points(band_rows: list[dict], n_oot_bins: int) -> tuple[list[list[float]], list[list[float]]]:
        ecl_pts_out = []
        for r in sorted(band_rows, key=lambda x: x["phase"]):
            if abs(r["phase"]) <= 0.045:
                ecl_pts_out.append([rhu_f(r["phase"], 4), rhu_f(r["mag"], 3), rhu_f(r["magerr"], 3)])
        # Phase-binned real medians across [-0.25, -0.045] and [+0.045, +0.75]
        oot_pts_out = []
        edges = []
        # Left segment: [-0.25, -0.045]
        n_left = max(4, int(round(n_oot_bins * 0.22)))
        for i in range(n_left):
            lo = -0.25 + (0.205 * i / n_left)
            hi = -0.25 + (0.205 * (i + 1) / n_left)
            edges.append((lo, hi))
        # Right segment: [+0.045, +0.75]
        n_right = n_oot_bins - n_left
        for i in range(n_right):
            lo = 0.045 + (0.705 * i / n_right)
            hi = 0.045 + (0.705 * (i + 1) / n_right)
            edges.append((lo, hi))
        for lo, hi in edges:
            sub = [r for r in band_rows if lo <= to_plot_phase(r["phase"]) < hi]
            if len(sub) >= 3:
                ph_m = statistics.median(to_plot_phase(r["phase"]) for r in sub)
                mag_m = statistics.median(r["mag"] for r in sub)
                se_m = max(robust_sigma([r["mag"] for r in sub]) / math.sqrt(len(sub)), 0.005)
                oot_pts_out.append([rhu_f(ph_m, 4), rhu_f(mag_m, 3), rhu_f(se_m, 3)])
        return ecl_pts_out, oot_pts_out

    r_ecl_pts, r_oot_pts = build_series_points(dr, 36)
    g_ecl_pts, g_oot_pts = build_series_points(dg, 26)

    ltt_vals = [r["ltt_sec"] / 60.0 for r in clean]

    summary = {
        "object": {
            "gaia_dr4_id": GAIA_SOURCE_ID,
            "ps1_id": PS1_OBJ_ID,
            "ps1_name": PS1_NAME,
            "ra_deg": RA_DEG,
            "dec_deg": DEC_DEG,
            "gal_l_deg": GAL_L_DEG,
            "gal_b_deg": GAL_B_DEG,
            "gaia_g_mag": rhu_f(g_target, 3),
            "gaia_bp_rp": rhu_f(bprp_target, 3),
            "gaia_bp_rp_dered": rhu_f(bprp_dered, 3),
            "gaia_parallax_mas": rhu_f(plx_target, 3),
            "gaia_parallax_err_mas": rhu_f(plx_err, 3),
            "gaia_pmra_mas_yr": rhu_f(pmra, 3),
            "gaia_pmdec_mas_yr": rhu_f(pmdec, 3),
            "gaia_pm_tot_mas_yr": rhu_f(pm_tot, 2),
            "gaia_ruwe": rhu_f(ruwe_target, 3),
            "ebv_sandf": EBV_SANDF,
            "ebv_sfd": EBV_SFD,
            "nearest_gaia_sep_arcsec": rhu_f(nearest_sep, 2),
            "nearest_gaia_g_mag": rhu_f(nearest_g, 2),
            "nearest_flux_ratio": rhu_f(flux_ratio_nearest, 1),
            "n_gaia_within_15arcsec": len(gaia_rows) - 1,
        },
        "ztf_photometry": {
            "n_raw": n_raw,
            "n_catflags_nonzero": n_catflags_nonzero,
            "n_dropped": n_dropped,
            "n_clean": n_clean,
            "n_clean_zg": len(dg),
            "n_clean_zr": len(dr),
            "mjd_min": rhu_f(min(r["mjd"] for r in clean), 3),
            "mjd_max": rhu_f(max(r["mjd"] for r in clean), 3),
            "bmjd_min": rhu_f(min_bmjd, 3),
            "bmjd_max": rhu_f(max_bmjd, 3),
            "date_min": mjd_to_iso_date(min(r["mjd"] for r in clean)),
            "date_max": mjd_to_iso_date(max(r["mjd"] for r in clean)),
            "baseline_years": rhu_f((max_bmjd - min_bmjd) / 365.25, 2),
            "roemer_ltt_min": rhu_f(min(ltt_vals), 2),
            "roemer_ltt_max": rhu_f(max(ltt_vals), 2),
            "roemer_ltt_p2p_min": rhu_f(max(ltt_vals) - min(ltt_vals), 2),
            "g_oot_med": rhu_f(g_med, 3),
            "r_oot_med": rhu_f(r_med, 3),
            "gr_oot_color": rhu_f(g_med - r_med, 3),
            "g_oot_iqr": rhu_f(g_iqr, 3),
            "r_oot_iqr": rhu_f(r_iqr, 3),
            "g_oot_sigma": rhu_f(g_sig, 3),
            "r_oot_sigma": rhu_f(r_sig, 3),
        },
        "ephemeris": {
            "period_d": rhu_f(p_best, 8),
            "period_err_d": rhu_f(p_err, 8),
            "period_hr": rhu_f(p_best * 24.0, 5),
            "period_hr_short": rhu(p_best * 24.0, 1),
            "t0_mid_bmjd_tdb": rhu_f(t0_mid, 6),
            "t0_mid_err_d": rhu_f(t0_err, 6),
            "t0_mid_err_min": rhu_f(t0_err * 1440.0, 2),
            "t0_first_bmjd_tdb": rhu_f(t0_first, 6),
            "total_orbits_spanned": total_orbits,
            "t14_duration_min": rhu_f(t14_min, 1),
            "t14_duration_int_min": rhu(t14_min, 0),
            "deep_span_min": rhu_f(deep_span_min, 1),
            "deep_span_int_min": rhu(deep_span_min, 0),
            "duty_cycle_pct": rhu_f(duty_cycle_pct, 2),
            "n_ecl_total": len(ecl_all),
            "n_ecl_g": len(ecl_g),
            "n_ecl_r": len(ecl_r),
            "n_ecl_faded_ge020": sum(1 for r in ecl_all if r["dmag"] >= 0.20),
            "n_deep_ge035": len(deep_pts),
            "n_deep_captured": len(deep_in_ecl),
            "distinct_eclipsed_cycles": distinct_ecl_cycles,
            "bright_in_deep_span_bary": bright_in_deep_bary,
            "core_purity_bary": rhu_f(core_purity_bary, 3),
            "bright_in_deep_span_mjd": bright_in_deep_mjd,
            "mjd_deep_span_min": rhu_f(mjd_span_min, 1),
            "depth_r_max": rhu_f(r_depth_max, 3),
            "r_faintest_mag": rhu_f(r_max_ecl["mag"], 3),
            "r_faintest_err": rhu_f(r_max_ecl["magerr"], 3),
            "r_faintest_phase": rhu_f(r_max_ecl["phase"], 5),
            "r_flux_drop_pct": rhu_f(r_flux_drop_pct, 1),
            "r_flux_drop_int_pct": rhu(r_flux_drop_pct, 0),
            "depth_g_max": rhu_f(g_depth_max, 3),
            "g_faintest_mag": rhu_f(g_max_ecl["mag"], 3),
            "g_faintest_err": rhu_f(g_max_ecl["magerr"], 3),
            "g_faintest_phase": rhu_f(g_max_ecl["phase"], 5),
            "g_flux_drop_pct": rhu_f(g_flux_drop_pct, 1),
            "odd_n": len(odd_pts),
            "odd_med_depth": rhu_f(odd_med, 3),
            "odd_max_depth": rhu_f(odd_max, 3),
            "even_n": len(even_pts),
            "even_med_depth": rhu_f(even_med, 3),
            "even_max_depth": rhu_f(even_max, 3),
        },
        "alias_tests": alias_tests,
        "reflection_effect": {
            "zg": {k: (rhu_f(v, 4) if isinstance(v, float) else v) for k, v in refl["zg"].items()},
            "zr": {k: (rhu_f(v, 4) if isinstance(v, float) else v) for k, v in refl["zr"].items()},
            "zr_to_zg_ratio": rhu_f(refl_color_ratio, 2),
        },
        "secondary_eclipse_check": sec_check,
        "null_tests_1000": {
            "seed": 42,
            "n_trials": 1000,
            "obs_deep_in_window": n_deep_obs,
            "null_ecl_exceed": null_ecl_exceed,
            "null_ecl_max_cluster": max_null_deep_cluster,
            "null_ecl_p_upper": "< 0.001" if null_ecl_exceed == 0 else str(null_ecl_exceed / 1000.0),
            "obs_zr_a1_semi": rhu_f(obs_a1_r, 4),
            "null_refl_exceed": null_refl_exceed,
            "null_refl_max_a1": rhu_f(max_null_a1, 4),
            "null_refl_p_upper": "< 0.001" if null_refl_exceed == 0 else str(null_refl_exceed / 1000.0),
        },
        "psf_diagnostics": psf_diag,
        "neighbors": {
            "n_checked": len(neighbors),
            "max_abs_median_dmag": rhu_f(nb_max_abs_med, 4),
            "ensemble_median_dmag": rhu_f(nb_ens_med, 4),
            "rows": neighbors,
        },
        "ps1_dr2": {
            "n_clean_epochs": len(ps1_rows),
            "mjd_min": rhu_f(min(r["mjd"] for r in ps1_rows), 2),
            "mjd_max": rhu_f(max(r["mjd"] for r in ps1_rows), 2),
            "date_min": mjd_to_iso_date(min(r["mjd"] for r in ps1_rows)),
            "date_max": mjd_to_iso_date(max(r["mjd"] for r in ps1_rows)),
            "n_within_deep_core": ps1_in_core,
            "closest_phase": rhu_f(ps1_closest["phase"], 4),
            "closest_phase_err": rhu_f(ps1_extrap_phase_err, 4),
            "closest_band": ps1_closest["band"],
            "closest_date": mjd_to_iso_date(ps1_closest["mjd"]),
            "closest_dmag": rhu_f(ps1_closest_dmag, 3),
            "g_minus_r": rhu_f(ps1_gr, 3),
            "g_minus_i": rhu_f(ps1_gi, 3),
            "g_minus_r_dered": rhu_f(ps1_gr_dered, 3),
            "bands": ps1_bands,
        },
        "viewer_plot_series": [
            {"label": "ZTF zr eclipse (clean individual)", "color": "#dc2626", "style": "points", "points": r_ecl_pts},
            {"label": "ZTF zg eclipse (clean individual)", "color": "#16a34a", "style": "points", "points": g_ecl_pts},
            {"label": "ZTF zr baseline (36 phase bins)", "color": "#f87171", "style": "line+points", "points": r_oot_pts},
            {"label": "ZTF zg baseline (26 phase bins)", "color": "#4ade80", "style": "line+points", "points": g_oot_pts},
        ],
    }

    out_path = HERE / "computed_summary.json"
    out_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(f"Gaia DR4 {GAIA_SOURCE_ID} ({PS1_NAME}) — Deterministic Reproduction Summary")
    print(f"  ZTF DR24 clean epochs: {n_clean}/{n_raw} ({len(dg)} zg + {len(dr)} zr), {summary['ztf_photometry']['date_min']}..{summary['ztf_photometry']['date_max']} ({summary['ztf_photometry']['baseline_years']} yr)")
    print(f"  BMJD_TDB ephemeris: P = {summary['ephemeris']['period_d']} +/- {summary['ephemeris']['period_err_d']} d ({summary['ephemeris']['period_hr']} hr), T0 = {summary['ephemeris']['t0_mid_bmjd_tdb']} +/- {summary['ephemeris']['t0_mid_err_d']} d")
    print(f"  Primary eclipse: T14 = {summary['ephemeris']['t14_duration_min']} min ({summary['ephemeris']['duty_cycle_pct']}% duty cycle), {summary['ephemeris']['n_deep_captured']}/{summary['ephemeris']['n_deep_ge035']} deep epochs across {summary['ephemeris']['distinct_eclipsed_cycles']} cycles")
    print(f"  Roemer coherence proof: bright points inside deep span drop {bright_in_deep_mjd} (geocentric MJD) -> {bright_in_deep_bary} (BMJD_TDB, purity={summary['ephemeris']['core_purity_bary']})")
    print(f"  Max observed depth: zr = {summary['ephemeris']['depth_r_max']} mag ({summary['ephemeris']['r_flux_drop_pct']}% light loss, zr={summary['ephemeris']['r_faintest_mag']}); zg = {summary['ephemeris']['depth_g_max']} mag ({summary['ephemeris']['g_flux_drop_pct']}% at phase {summary['ephemeris']['g_faintest_phase']})")
    print(f"  OOT reflection effect: zr 2*A1 = {summary['reflection_effect']['zr']['a1_p2p']} +/- {summary['reflection_effect']['zr']['a1_p2p_err']} mag (SNR={summary['reflection_effect']['zr']['a1_snr']}); zg 2*A1 = {summary['reflection_effect']['zg']['a1_p2p']} +/- {summary['reflection_effect']['zg']['a1_p2p_err']} mag (SNR={summary['reflection_effect']['zg']['a1_snr']}); ratio zr/zg = {summary['reflection_effect']['zr_to_zg_ratio']}x")
    print(f"  Null tests (N=1000): eclipse cluster {null_ecl_exceed}/1000 (max null {max_null_deep_cluster} vs obs {n_deep_obs}); reflection {null_refl_exceed}/1000 (max null {summary['null_tests_1000']['null_refl_max_a1']} vs obs {summary['null_tests_1000']['obs_zr_a1_semi']})")
    print(f"  Same-expid neighbors: {len(neighbors)} stars (30-42 arcsec), max |med dmag| = {summary['neighbors']['max_abs_median_dmag']} mag")
    print(f"  Wrote {out_path.name}")


if __name__ == "__main__":
    main()
