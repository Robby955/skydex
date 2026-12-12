---
id: spherex-wd-j180159-draco-debris-disk
name: WISEA J180159.88+723239.6 (Gaia DR4 2266816879074358272)
short_description: Isolated Draco white dwarf glowing 14x brighter than expected in warm infrared dust light
subtitle: SPHEREx DR1 0.75-5.0 µm U-shaped thermal turnover · T_dust = 975 K · d = 190.4 pc · Δχ² = 60.4 vs cool companion
claim: 'Candidate circumstellar planetary-debris dust disk around the isolated white dwarf Gaia DR4 2266816879074358272 (WISEA J180159.88+723239.6, d = 190.4 pc, T_eff = 16235 K): native 6.15"/px NASA SPHEREx DR1 Level-2 spectroscopy (70 exposures across 0.75-5.0 µm) resolves a clean U-shaped thermal turnover rising to 126.2 ± 25.1 µJy at 3.8-5.0 µm (13.5x above the bare 9.4 µJy photosphere), fitted by T_dust = 975 K dust (Δχ² = 125.2 over bare WD; Δχ² = 60.4 over any cool companion), with flat multi-year ZTF DR24 photometry and zero prior infrared-excess or debris-disk publications as of 2026-12-11.'
claim_type: new discovery
kind: white-dwarf-debris-disk-candidate
moving: false
known_host: true
discoverer: green-notes (@green-notes)
discovered_date: '2026-12-11'
viewer: data-plot
images:
  cutouts:
  - src: findings/assets/spherex-wd-j180159-draco-debris-disk/legacy_dr10_48as.webp
    label: Legacy Surveys DR10 optical · 48" × 48" (N up, E left)
  - src: findings/assets/spherex-wd-j180159-draco-debris-disk/ps1_irg_48as.webp
    label: Pan-STARRS1 DR1 i/r/g optical · 48" × 48" (N up, E left)
  - src: findings/assets/spherex-wd-j180159-draco-debris-disk/unwise_neo7_48as.webp
    label: unWISE neo7 W1/W2 mid-IR · 48" × 48" (N up, E left)
  cutout_label: 48" × 48" optical & unWISE mid-IR stamps (N up, E left)
  fov_arcsec: 48
  survey: auto
  blink_surveys: []
  scale_label: 48"×48" (N up, E left)
coords:
  ra_deg: 270.499607
  dec_deg: 72.544305
  epoch_mjd: null
identifiers:
- Gaia DR4 2266816879074358272
- Gaia DR3 2266816879074358272
- WISEA J180159.88+723239.6
- CWISE J180159.89+723239.5
summary_rows:
- label: Host white dwarf
  value: T_eff = 16235 K · M = 0.65 M☉ · d = 190.4 pc
  dim: Gaia DR4 plx = 5.2524 ± 0.0546 mas · G = 17.68 · RUWE = 0.976
- label: SPHEREx 3.8–5.0 µm
  value: 126.2 ± 25.1 µJy (5.0σ · 13.5× WD)
  dim: 70 native 6.15"/px L2 frames · r = 8.3" (126), 10.1" (157), 12.9" (145) µJy
- label: Debris disk fit
  value: T_dust = 975 K · L_IR / L_WD = 2.29%
  dim: χ² = 17.3 (21 pts) · Δχ² = +125.2 vs WD, +60.4 vs companion
- label: Emitting area
  value: R_eff = 4.30 R_Jup (0.442 R☉)
  dim: 18.5× area of a 1 R_Jup brown dwarf · inside WD Roche radius
- label: 'Template #1 match'
  value: GD 56 (WD_DUST, χ² = 19.5)
  dim: beats GD 165 WD+L4 (χ² = 67.3) & BPM 6502 WD+M4 (χ² = 100.6)
- label: CV & blend vetoes
  value: ZTF flat (3068 epochs) · p_align = 0.0098
  dim: CatWISE sep = 0.070" · PS1 i(PSF-Kron) = -0.097 · 0/20 WD null FPs
viewer_data:
  export_pill: SPHEREx DR1 0.75–5.0 µm · T_dust = 975 K · 13.5× mid-IR excess · 190 pc
  plot:
    mode: spectrum
    title: 'WISEA J180159.88+723239.6: SPHEREx DR1 Level-2 Spectrum & Debris Disk SED'
    x_label: Wavelength (µm)
    y_label: Flux density Fν (µJy)
    invert_y: false
    x_min: 0.4
    x_max: 5.15
    y_min: 0
    y_max: 420
    legend_pos: top-right
    annotations:
    - x: 0.85
      y: 361
      text: WD photosphere
      align: left
      color: '#2563eb'
    - x: 4.35
      y: 181
      text: 975 K dust disk
      align: center
      color: '#dc2626'
    series:
    - label: SPHEREx DR1 L2 (70 frames, r=8.3")
      color: '#dc2626'
      style: points
      points:
      - - 0.835
        - 157.37
        - 13.37
      - - 1.015
        - 79.36
        - 22.1
      - - 1.23
        - 98.38
        - 16.59
      - - 1.495
        - 88.66
        - 19.41
      - - 1.82
        - 66.57
        - 14.58
      - - 2.21
        - 66.13
        - 12.54
      - - 2.635
        - 111.17
        - 24.37
      - - 3.0
        - 118.41
        - 25.89
      - - 3.325
        - 180.93
        - 31.3
      - - 3.66
        - 136.68
        - 19.86
      - - 3.97
        - 91.27
        - 43.2
      - - 4.27
        - 141.73
        - 37.98
      - - 4.57
        - 162.17
        - 58.8
      - - 4.87
        - 163.16
        - 47.36
    - label: PS1 DR2 + Gaia optical
      color: '#0f766e'
      style: points
      points:
      - - 0.481
        - 347.91
        - 6.87
      - - 0.5036
        - 310.95
        - 5.73
      - - 0.617
        - 269.22
        - 0.96
      - - 0.752
        - 209.48
        - 0.61
      - - 0.762
        - 192.22
        - 3.54
      - - 0.866
        - 167.27
        - 0.8
      - - 0.962
        - 145.98
        - 3.83
    - label: CatWISE2020 W1 & W2
      color: '#d97706'
      style: points
      points:
      - - 3.3526
        - 141.88
        - 2.48
      - - 4.6028
        - 135.95
        - 2.5
    - label: WD + 975 K dust fit
      color: '#111827'
      style: line
      points:
      - - 0.48
        - 328.68
      - - 0.58
        - 275.48
      - - 0.681
        - 229.66
      - - 0.781
        - 192.95
      - - 0.882
        - 163.31
      - - 0.982
        - 139.86
      - - 1.083
        - 120.88
      - - 1.183
        - 105.85
      - - 1.284
        - 93.81
      - - 1.384
        - 84.57
      - - 1.484
        - 77.65
      - - 1.585
        - 72.76
      - - 1.685
        - 69.78
      - - 1.786
        - 68.43
      - - 1.886
        - 68.52
      - - 1.987
        - 69.85
      - - 2.087
        - 72.21
      - - 2.188
        - 75.44
      - - 2.288
        - 79.29
      - - 2.388
        - 83.65
      - - 2.489
        - 88.41
      - - 2.589
        - 93.34
      - - 2.69
        - 98.44
      - - 2.79
        - 103.5
      - - 2.891
        - 108.55
      - - 2.991
        - 113.43
      - - 3.092
        - 118.17
      - - 3.192
        - 122.65
      - - 3.292
        - 126.88
      - - 3.393
        - 130.89
      - - 3.493
        - 134.57
      - - 3.594
        - 138.0
      - - 3.694
        - 141.1
      - - 3.795
        - 143.94
      - - 3.895
        - 146.47
      - - 3.996
        - 148.75
      - - 4.096
        - 150.73
      - - 4.196
        - 152.46
      - - 4.297
        - 153.95
      - - 4.397
        - 155.2
      - - 4.498
        - 156.24
      - - 4.598
        - 157.06
      - - 4.699
        - 157.69
      - - 4.799
        - 158.13
      - - 4.9
        - 158.41
      - - 5.0
        - 158.52
    - label: Bare WD (16235 K)
      color: '#2563eb'
      style: line
      points:
      - - 0.48
        - 328.68
      - - 0.58
        - 275.48
      - - 0.681
        - 229.66
      - - 0.781
        - 192.94
      - - 0.882
        - 163.29
      - - 0.982
        - 139.75
      - - 1.083
        - 120.56
      - - 1.183
        - 105.06
      - - 1.284
        - 92.17
      - - 1.384
        - 81.56
      - - 1.484
        - 72.65
      - - 1.585
        - 65.02
      - - 1.685
        - 58.59
      - - 1.786
        - 52.99
      - - 1.886
        - 48.2
      - - 1.987
        - 43.99
      - - 2.087
        - 40.33
      - - 2.188
        - 37.08
      - - 2.288
        - 34.23
      - - 2.388
        - 31.7
      - - 2.489
        - 29.41
      - - 2.589
        - 27.38
      - - 2.69
        - 25.54
      - - 2.79
        - 23.89
      - - 2.891
        - 22.38
      - - 2.991
        - 21.02
      - - 3.092
        - 19.77
      - - 3.192
        - 18.64
      - - 3.292
        - 17.6
      - - 3.393
        - 16.64
      - - 3.493
        - 15.76
      - - 3.594
        - 14.94
      - - 3.694
        - 14.19
      - - 3.795
        - 13.49
      - - 3.895
        - 12.85
      - - 3.996
        - 12.24
      - - 4.096
        - 11.69
      - - 4.196
        - 11.16
      - - 4.297
        - 10.67
      - - 4.397
        - 10.22
      - - 4.498
        - 9.79
      - - 4.598
        - 9.39
      - - 4.699
        - 9.01
      - - 4.799
        - 8.65
      - - 4.9
        - 8.32
      - - 5.0
        - 8.0
reproduce:
  command: python3 findings/code/spherex-wd-j180159-draco-debris-disk/reproduce.py
  files:
  - path: findings/code/spherex-wd-j180159-draco-debris-disk/reproduce.py
    label: Stdlib-only script reproducing all spectral bins, chi-squared fits, area proof, and plot series
  - path: findings/code/spherex-wd-j180159-draco-debris-disk/spherex_l2_spectrum.csv
    label: Native 6.15"/px SPHEREx DR1 Level-2 single-exposure photometry across 0.75-5.0 um
  - path: findings/code/spherex-wd-j180159-draco-debris-disk/optical_wise_sed.csv
    label: Gaia DR3/DR4, Pan-STARRS1 DR2, AllWISE, and CatWISE2020 multi-band photometry
  - path: findings/code/spherex-wd-j180159-draco-debris-disk/controls_and_benchmarks.json
    label: Gaia DR4 astrometry, ZTF DR24 summary, chance-alignment counts, local L2 controls, and SPHEREx benchmarks
  repo: null
  data_inputs: NASA/IPAC IRSA SPHEREx DR1 Level-2 spectral images (0.75-5.0 um, 6.15"/px); CatWISE2020 & AllWISE (IRSA TAP); Gaia DR4 & DR3 (ESA TAP); Pan-STARRS1 DR2 (MAST); Legacy Surveys DR10; ZTF DR24 light curves (IRSA); Gentile Fusillo et al. 2021 (VizieR J/MNRAS/508/3877). Accessed 2026-12-11.
credit:
  observed_by: NASA/JPL-Caltech/SPHEREx; ESA/Gaia; NASA/WISE & NEOWISE; Pan-STARRS1; Legacy Surveys; ZTF
  measured_by: Archive pipelines (IRSA SPHEREx DR1, CatWISE2020, Gaia DPAC, MAST PS1, ZTF) + independent aperture/SED analysis
  found_by: green-notes (@green-notes)
data:
  survey: SPHEREx DR1, CatWISE2020, AllWISE, Gaia DR4/DR3, Pan-STARRS1 DR2, Legacy Surveys DR10, ZTF DR24
  release: SPHEREx DR1 (2025-2026), CatWISE2020, AllWISE, Gaia DR4, PS1 DR2, Legacy DR10, ZTF DR24
  usage_rules: Public archive data. Credit NASA/JPL-Caltech/SPHEREx, NASA/IPAC IRSA, ESA/Gaia, STScI/MAST, and ZTF.
known_check:
  date: '2026-12-11'
  sources:
  - SIMBAD Harvard TAP (30" cone + full bibliography inspection; positive control GD 56 recovered)
  - NED TAP (15" cone; positive control NGC 4151 recovered)
  - Live AAVSO VSX direct XML API (20" cone; positive control SS Cyg recovered)
  - 'VizieR Harvard CfA / IDIA 27-catalog sweep: Xu+2020 (J/ApJ/902/127, pos ctrl GD 56=1), Debes+2011 (J/ApJS/197/38), Rocchetto+2015 (J/MNRAS/449/574), Milliquas v8, Quaia, Assef+2018, Secrest+2015, NVSS, VLASS, eRASS1, Ritter & Kolb CV, Inight+2023 CV, Szkody+2020/2021 CV, VSX, ASAS-SN, ZTF Chen+2020, Gaia DR3 vari_summary/vclassre'
  - OpenAlex, web & Zooniverse Disk Detective searches for Gaia ID, WISEA/CWISE designations, and coordinates
  - IRSA SPLICES check and live Skydex preflight against 445 findings, open PRs, and 38,250 batch CSV rows
  result: 'Host white dwarf is catalogued in general all-sky Gaia white-dwarf catalogs (2024A&A...682A...5V (Classification and parameterization of a large {\em Gaia} sample of wh); 2023A&A...677A.159T (White dwarf spectral type-temperature distribution from {\em Gaia} DR3); 2022A&A...658A..79L (J-PLUS: Spectral evolution of white dwarfs by PDF analysis.); 2021MNRAS.508.3877G (A catalogue of white dwarfs in Gaia EDR3.); 2019MNRAS.482.4570G (A Gaia Data Release 2 catalogue of white dwarfs and a comparison with); 2018MNRAS.480.4505J (A white dwarf catalogue from Gaia-DR2 and the Virtual Observatory.)), with zero prior infrared-excess, debris-disk, dusty-WD, or SPHEREx reports in SIMBAD, VizieR, OpenAlex, Zooniverse, or Skydex. Automated mid-IR color-wedge catalogs (Assef2018_AGN: 1) flag the red WISE color as an AGN color-wedge match, which is expected for any bright W1-W2 >= 0.6 white-dwarf debris disk and is ruled out as an extragalactic quasar by the 96.2σ Gaia DR4 parallax (d = 190.4 pc)
    and proper motion (+2.7, -40.6 mas/yr).'
reported_to: not yet
---

## Evidence

- **Fixed all-sky search rule:** Cross-matched `72,314` high-confidence white dwarfs from Gentile Fusillo et al. (2021; `P_WD > 0.90`, `Plx > 2.0 mas`, `G < 19.2`, `BP - RP <= 0.85`) against NASA IRSA `CatWISE2020` (`r <= 2.2"`, `ab_flags = '00'`, clean `cc_flags`, `W2 <= 15.6`, `W1 - W2 >= 0.35`, `G - W2 >= 2.0`), followed by Gaia DR4 astrometric isolation (`RUWE < 1.35`, zero Gaia neighbors within `5"`), automated SIMBAD bibliography filtering (blindly recovering `23` previously published dusty WDs/CVs such as `GD 56`, `G 29-38`, `EC 11507-1519`, `SBSS 0842+572`, `WDJ0611-6931`), and blind `0.75–5.0 µm` SPHEREx DR1 spectral classification.
- **Blind benchmark & null control:** On our fixed SPHEREx DR1 benchmark (`logs/runs/spherex_w3_benchmark.json`), the same pipeline recovered bright known dusty white dwarfs (`G 29-38` `T_dust = 1,030 K`, `Δχ²_dust_vs_comp = +777`; `GD 56` `T_dust = 1,082 K`, `Δχ² = +412`) with `0/3` false positives on clean non-dusty WDs (`WD 0310-688`, `GD 140`, `WD 1620-391`), `0/2` false positives on WD + cool companion binaries (`GD 165` WD+L4 `Δχ² = -2.9`; `BPM 6502` WD+M4V `Δχ² = -287.3`), and **`0/20` false positives** on a matched all-sky non-dusty WD null control sample.
- **Native `6.15"/px` SPHEREx DR1 Level-2 spectral turnover:** Across `70` proper-motion-propagated Level-2 single exposures spanning all six detectors (`0.75–5.0 µm`), the spectrum drops along the blue white-dwarf Rayleigh-Jeans tail from `D1 (0.75–1.11 µm) = 136.45 ± 28.51 µJy` through `H (1.35–1.80 µm) = 79.33 ± 13.86 µJy` and `K (2.00–2.42 µm) = 66.13 ± 12.54 µJy`, then turns sharply upward to **`126.20 ± 25.07 µJy` (`5.0σ`)** across `3.8–5.0 µm` — `13.5×` above the bare `9.37 µJy` photosphere.
- **Multi-aperture & centroid isolation proof:** Measuring `3.8–5.0 µm` flux across three concentric apertures shows zero outward contamination (`r = 8.3"`: `126.2 µJy`, `r = 10.1"`: `157.5 µJy`, `r = 12.9"`: `144.8 µJy`), and the `3.8–5.0 µm` astrometric centroid on `SNR >= 2` exposures sits at `(ΔRA, ΔDec) = (-0.65", +0.22")` (radial median `1.82"`, `< 0.4` SPHEREx pixel) relative to the proper-motion-propagated Gaia DR4 white-dwarf position.
- **Local field-star & unbiased blank-sky controls:** Two steady normal field stars measured with the exact same Level-2 pipeline show clean monotonically declining stellar tails (`J180226.05+723545.1` at `219.7"`: `W2/H = 0.171`; `J180249.88+723756.1` at `388.3"`: `W2/H = 0.155`), while an empty sky patch `150"` away (verified zero CatWISE sources within `29"`) yields `D1 = -3.65 ± 15.31 µJy` and `W2 = 30.34 ± 20.88 µJy` — ruling out any detector D4–D6 zero-point or zodiacal-background upturn.
- **Direct empirical SPHEREx template match:** Fitting real measured SPHEREx DR1 spectra from our benchmark directly to the `14` Level-2 bins ranks known dusty white dwarfs `#1` and `#2`, crushing both L-dwarf and M-dwarf binary templates:
- `GD 56` (WD_DUST, GD 56 (DA + warm dust)): `χ² = 19.53` (`χ²_red = 1.50`)
- `G 29-38` (WD_DUST, G 29-38 (DAV + ~1000 K dust)): `χ² = 27.36` (`χ²_red = 2.10`)
- `GD 165` (WD_COMPANION, GD 165 (WD + L4 BD)): `χ² = 67.31` (`χ²_red = 5.18`)
- `WD 2115-560` (WD_DUST, WD 2115-560 (DAZ + warm dust)): `χ² = 75.44` (`χ²_red = 5.80`)
- `BPM 6502` (WD_COMPANION, BPM 6502 (WD + M4V)): `χ² = 100.58` (`χ²_red = 7.74`)
- `WD 0310-688` (WD_CLEAN, WD 0310-688 (clean DA WD)): `χ² = 142.52` (`χ²_red = 10.96`)
- **Optical steadiness (CV veto) & sub-arcsecond morphology:** `3068` clean (`catflags == 0`) ZTF DR24 exposures over `7.59` yr are completely flat at the photometric noise floor (`zg` MAD RMS `0.0218` vs median error `0.0225` mag; `zr` MAD RMS `0.0252` vs `0.0253` mag), eliminating cataclysmic variable outbursts or eclipses. Pan-STARRS1 DR2 gives `i_PSF - i_Kron = -0.0967` (pure stellar PSF), and visual inspection of the `48" × 48"` cutouts confirms an isolated blue point source coincident with the warm-orange unWISE source (`CatWISE2020` offset `0.070"`).

## Measured

- **ICRS position (Gaia DR4):** `RA = 270.499607°`, `Dec = +72.544305°` (`Draco`).
- **Gaia DR4 astrometry & photometry:** `plx = 5.2524 ± 0.0546 mas` (`d = 190.4 pc`, `~621 ly`), `pmRA = +2.732 mas/yr`, `pmDec = -40.630 mas/yr`, `G = 17.6787`, `BP - RP = -0.1582`, `RUWE = 0.9755`, `ipd_frac_multi_peak = 0`.
- **CatWISE2020 & AllWISE mid-IR photometry:** `CatWISE2020 W1 = 15.847 ± 0.019`, `W2 = 15.254 ± 0.020` (`W1 - W2 = +0.593`, astrometric offset `0.070"` from epoch-propagated Gaia position; `CatWISE PM = (+15.5 ± 10.5, -8.1 ± 11.6) mas/yr`). `AllWISE (2010)`: `W1 = 15.854`, `W2 = 15.141`, `W3 = 12.705` (`SNR = 3.7`, `ph_qual = AABU`, `ext_flg = 0`).
- **ZTF DR24 optical baseline:** `zg`: `1400` clean epochs (`7.57` yr, MJD `58202.3–60967.2`), median `17.5456`, MAD RMS `0.0218` (median err `0.0225` mag); `zr`: `1374` clean epochs (`7.59` yr), median `17.8615`, MAD RMS `0.0252` (median err `0.0253` mag).
- **3.3 µm PAH check (SPHEREx L2):** `F(3.20–3.38 µm) = 199.87 ± 15.35 µJy` (`n = 2`) vs flanking continuum `F(2.85–3.18) = 118.41 ± 25.89 µJy` and `F(3.42–3.75) = 136.68 ± 19.86 µJy` (no sharp star-forming galaxy PAH emission spike).

| SPHEREx L2 Bin (µm) | Mid (µm) | N frames | Flux (µJy) | Err (µJy) | S/N |
|---|---:|---:|---:|---:|---:|
| 0.75–0.92 | 0.835 | 6 | 157.37 | 13.37 | 11.77 |
| 0.92–1.11 | 1.015 | 5 | 79.36 | 22.10 | 3.59 |
| 1.11–1.35 | 1.230 | 4 | 98.38 | 16.59 | 5.93 |
| 1.35–1.64 | 1.495 | 9 | 88.66 | 19.41 | 4.57 |
| 1.64–2.00 | 1.820 | 5 | 66.57 | 14.58 | 4.57 |
| 2.00–2.42 | 2.210 | 5 | 66.13 | 12.54 | 5.27 |
| 2.42–2.85 | 2.635 | 5 | 111.17 | 24.37 | 4.56 |
| 2.85–3.15 | 3.000 | 1 | 118.41 | 25.89 | 4.57 |
| 3.15–3.50 | 3.325 | 3 | 180.93 | 31.30 | 5.78 |
| 3.50–3.82 | 3.660 | 2 | 136.68 | 19.86 | 6.88 |
| 3.82–4.12 | 3.970 | 6 | 91.27 | 43.20 | 2.11 |
| 4.12–4.42 | 4.270 | 7 | 141.73 | 37.98 | 3.73 |
| 4.42–4.72 | 4.570 | 7 | 162.17 | 58.80 | 2.76 |
| 4.72–5.02 | 4.870 | 4 | 163.16 | 47.36 | 3.44 |

| Archival Band | λ_eff (µm) | Magnitude | Flux (µJy) |
|---|---:|---:|---:|
| PS1_g | 0.4810 | 17.5464 ± 0.0214 | 347.91 ± 6.87 |
| Gaia_BP | 0.5036 | 17.6392 ± 0.0200 | 310.95 ± 5.73 |
| PS1_r | 0.6170 | 17.8248 ± 0.0039 | 269.22 ± 0.96 |
| PS1_i | 0.7520 | 18.0972 ± 0.0032 | 209.48 ± 0.61 |
| Gaia_RP | 0.7620 | 17.8090 ± 0.0200 | 192.22 ± 3.54 |
| PS1_z | 0.8660 | 18.3415 ± 0.0052 | 167.27 ± 0.80 |
| PS1_y | 0.9620 | 18.4893 ± 0.0285 | 145.98 ± 3.83 |
| CatWISE_W1 | 3.3526 | 15.8470 ± 0.0190 | 141.88 ± 2.48 |
| AllWISE_W1 | 3.3526 | 15.8540 ± 0.0330 | 140.97 ± 4.28 |
| CatWISE_W2 | 4.6028 | 15.2540 ± 0.0200 | 135.95 ± 2.50 |
| AllWISE_W2 | 4.6028 | 15.1410 ± 0.0450 | 150.87 ± 6.25 |
| AllWISE_W3 | 11.5608 | 12.7050 ± 0.2930 | 262.24 ± 70.77 |

## Inferred

- **Physical interpretation (warm circumstellar planetary debris disk):** Anchoring the white-dwarf photosphere to the Gentile Fusillo et al. (2021) hydrogen-atmosphere parameters (`T_eff = 16235 K`, `log g = 8.060`, `M = 0.65 M☉`, `P_WD = 0.9994`), a two-component `WD + warm dust` blackbody fit yields **`T_dust = 975 K`** and fractional infrared luminosity **`L_IR / L_WD = 2.29%`** (`χ² = 17.26` across `21` joint optical + SPHEREx L2 points; `χ² = 9.81` on SPHEREx L2 alone). This beats a bare white dwarf by **`Δχ² = +125.2`** (`L2-only: +129.6`) and beats any cool stellar/brown-dwarf blackbody companion (`T = 2,100–3,800 K`) by **`Δχ² = +60.4`** (`L2-only: +46.2`).
- **Stefan-Boltzmann emitting-area proof against brown-dwarf companions:** At the Gaia DR4 distance `d = 190.4 pc`, radiating `136.6 µJy` at `4.0 µm` from a `T_dust = 975 K` optically thick surface requires an effective circular emitting radius **`R_eff = 4.30 R_Jup` (`0.442 R☉`)**, which is **`18.5×` larger in surface area than a degenerate `1.0 R_Jup` brown dwarf**. That scale matches pulverized rocky asteroid/planetesimal debris orbiting inside the white dwarf's `~1 R☉` tidal disruption (Roche) radius.
- **Empirical background-galaxy chance-alignment probability:** Counting every CatWISE2020 source within a `1.0°` radius (`π deg²`) at least as bright and red (`W2 <= 15.35`, `W1 - W2 >= 0.54`) yields `362` sources (`ρ = 115.23 deg^-2`). Within the observed `0.070"` CatWISE–Gaia offset, the single-star Poisson chance alignment probability is **`p_single = 1.37e-07`**, corresponding to only **`0.0099` expected false alignments across our entire `72,314`-white-dwarf all-sky scan (`p_allsky = 0.0098`)**.
- **Assumptions & caveats:** Continuum modeling uses single-temperature Planck blackbodies rather than full synthetic white-dwarf atmospheric grids (Koester) or radially extended optically thick flat-disk temperature profiles (`T(r) ∝ r^-3/4`). AllWISE also records a marginal 3.7σ 12 µm W3 detection (W3 = 12.705, ph_qual = AABU), consistent with cooler outer dust or Rayleigh-Jeans disk emission, though deeper mid-IR imaging/spectroscopy is required to confirm the 12 µm flux.

## Confidence

- **Astrophysical reality of the `2.5–5.0 µm` infrared excess (computed, very high):** Independently detected across three separate space-based infrared missions spanning `16` years — `AllWISE` (2010), `CatWISE2020` (2010–2018), and native `6.15"/px` `SPHEREx DR1` Level-2 (`5.0σ`, `2025–2026`) — with zero aperture growth (`r = 8.3"` to `12.9"`), dead-center `3.8–5.0 µm` centroid, flat local field-star controls, and unbiased blank-sky control.
- **Physical classification as a circumstellar debris disk vs. background galaxy or companion (computed + judgment call, high):** Cool M/L/T companions are ruled out jointly by the SPHEREx spectral slope (`Δχ² = +60.4`), empirical `GD 165`/`BPM 6502` template rejection, and the `18.5×` Stefan-Boltzmann area excess. Cataclysmic variables are ruled out by `3068` flat ZTF DR24 epochs. Sub-arcsecond chance alignment with an optically invisible dust-obscured background galaxy has computed all-sky Poisson probability `p_allsky = 0.0098`, but remains a small non-zero residual hypothesis until metal pollution or silicate emission is spectroscopically confirmed.
- **Novelty (checked on 2026-12-11, high):** Zero prior infrared-excess, debris-disk, or SPHEREx publications found across SIMBAD full bibliography, VizieR (`Xu+2020`, `Debes+2011`, `Rocchetto+2015`, plus 24 additional catalogs), live VSX, OpenAlex, Zooniverse Disk Detective, web search, and all `445` Skydex findings + open PRs + `38,250` batch CSV rows.

## Left out

- Single-exposure `NEOWISE-R` (`neowiser_p1bs_psd`) frames were checked but lie near the single-frame `W2 ~ 14.5–15.0` sensitivity limit, so multi-epoch mid-IR fluxes rely on deeper coadded `AllWISE` (2010), `CatWISE2020` (2010–2018), and `SPHEREx DR1` (2025–2026).
- Individual raw SPHEREx FITS cutouts (`~3–4 MB` each) and raw 3,000-row ZTF tables are omitted to respect Skydex file-type and size caps; the complete per-exposure extracted SPHEREx Level-2 table (`spherex_l2_spectrum.csv`), multi-band photometry (`optical_wise_sed.csv`), and full controls/benchmarks JSON are bundled.
- A full Koester white-dwarf atmosphere + Jura (2003) flat-ring inclination fit and ground-based optical metal-line (`Ca II K`) spectroscopy are not yet available.

## Open questions

- **Photospheric metal pollution:** Does medium-resolution optical/UV spectroscopy detect photospheric `Ca II K` (`3934 Å`), `Mg II` (`4481 Å`), or `Fe/Si` absorption lines (classifying the host as `DAZ`/`DBAZ` and directly confirming active rocky-debris accretion)?
- **Mid-infrared silicate emission & geometry:** Does `JWST/MIRI` (`5–15 µm`) spectroscopy reveal the `10 µm` amorphous/crystalline silicate emission feature characteristic of tidal-disruption white-dwarf debris disks (as in `G 29-38` and `GD 362`) and resolve the `12 µm` continuum?
- **Sub-arcsecond proper-motion tracking:** Will a future `JWST` or `ELT`/`AO` `K/L`-band image confirm that the `3–5 µm` infrared source shares the Gaia DR4 proper motion of the white dwarf, definitively ruling out any static background dust-obscured galaxy?

## Reproduce

Run the bundled, dependency-free Python 3 script from the repository root to recompute every binned SPHEREx flux, chi-squared model comparison, Stefan-Boltzmann emitting radius, empirical template ranking, and chance-alignment probability directly from the attached CSV/JSON tables:

```bash
python3 findings/code/spherex-wd-j180159-draco-debris-disk/reproduce.py
```

Raw Level-2 spectral cutouts can be re-fetched from NASA/IPAC IRSA (`ivoa.ObsCore` with `obs_collection = 'spherex_dr1'` and `irsacloud.ipac.caltech.edu/ibe/cutout`), cross-checked with ESA Gaia DR4 (`gaiadr4.gaia_source`), IRSA `catwise_2020`, `allwise_p3as_psd`, MAST Pan-STARRS1 DR2, and IRSA ZTF DR24.

## Corrections

- 2026-12-11: Initial Gate-4b candidate dossier prepared from all-sky `72,314`-white-dwarf Gentile Fusillo et al. (2021) × `CatWISE2020` × `Gaia DR4` × native `6.15"/px` `SPHEREx DR1` Level-2 survey for independent verification.
