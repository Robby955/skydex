---
id: "euclid-dr1-j1020-6928-radio-dual-qso"
name: "EUCL J102033.57+692828.8"
short_description: "Bright radio-loud quasar in Ursa Major resolved by Euclid into a one-arcsecond twin pair"
subtitle: "Radio-loud dual/lensed QSO candidate · 1.036 arcsec (8.99 kpc) at z = 1.4350 · NVSS 132.8 mJy / VLASS SCode M"
claim: "Uncatalogued close dual or gravitationally lensed radio-loud quasar candidate EUCL J102033.57+692828.8 (NVSS J102033+692829 / WISEA J102033.59+692828.9) in Euclid DR1: a steep-spectrum radio-loud (NVSS 1.4 GHz 132.8 mJy; VLASS 3 GHz VLASS1QLCIR J102033.51+692828.7 61.6 mJy with multi-component SCode = M, deconvolved major axis 1.68 arcsec, alpha = -1.01), spectroscopically confirmed z = 1.4350 +/- 0.0003 quasar (Euclid SIR S/N = 239.8, Gaia DR4 z_qsoc = 1.4458, AllWISE W1-W2 = +1.311 mag), missed by Gaia DR4 grav_lens_combination (0 rows; n_components = 1 only) and ground-based Legacy DR10, is cleanly resolved across all four raw 0.1 arcsec/px Euclid bands (VIS/Y/J/H) via 180-degree PSF subtraction (S/N = 308/300/377/282) and 2-PSF Moffat fits (slashing NISP chi2 by 86.6%/89.9%/86.7%) into two compact sources separated by 1.036 arcsec (PA = 263.5 deg; 8.99 kpc projected) with true deblended templfit Delta(VIS-H) = +0.299 mag (PSF-matched 180-deg subtraction +0.273 mag; local 6x6 arcmin VIS<=22.7 chance-alignment odds 3.17e-03 all-color, 6.24e-04 color-matched)."
claim_type: "new discovery"
kind: "dual-lensed-quasar-candidate"
moving: false
discoverer: "green-notes (@green-notes)"
discovered_date: "2026-12-12"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/euclid-dr1-j1020-6928-radio-dual-qso/euclid_color.webp"
      label: "Euclid DR1 MER H/Y/VIS color · 8 arcsec (N up, E left)"
    - src: "findings/assets/euclid-dr1-j1020-6928-radio-dual-qso/euclid_vis.webp"
      label: "Euclid DR1 MER VIS (0.1 arcsec/px) · 8 arcsec (N up, E left)"
    - src: "findings/assets/euclid-dr1-j1020-6928-radio-dual-qso/euclid_h.webp"
      label: "Euclid DR1 MER NIR-H (1.6 um) · 8 arcsec (N up, E left)"
    - src: "findings/assets/euclid-dr1-j1020-6928-radio-dual-qso/legacy_dr10.webp"
      label: "Legacy Survey DR10 grz · 8 arcsec (N up, E left)"
  cutout_label: "Euclid DR1 MER H/Y/VIS, VIS, NIR-H & Legacy DR10 · 8 arcsec (N up, E left) · Data from ESA Euclid/Euclid Consortium/NASA/DR1-2026"
  fov_arcsec: 8
  survey: auto
  blink_surveys: ["legacy"]
  scale_label: '8"x8" (N up, E left)'
coords:
  ra_deg: 155.139864
  dec_deg: 69.474672
  epoch_mjd: null
identifiers:
  - "EUCL J102033.57+692828.8"
  - "Euclid DR1 MER OBJECT_ID 1551398640694746721 (Comp A) & 1551390487694746393 (Comp B, tile 102161051)"
  - "NVSS J102033+692829"
  - "VLASS1QLCIR J102033.51+692828.7"
  - "WISEA J102033.59+692828.9"
  - "Gaia DR4 1073361259833037824"
summary_rows:
  - label: "separation"
    value: "1.036 arcsec (PA 263.5 deg)"
    dim: "8.99 kpc projected at z = 1.4350 (missed by Gaia DR4 grav_lens)"
  - label: "redshift & radio"
    value: "z = 1.4350 +/- 0.0003 (Euclid SIR)"
    dim: "NVSS 132.8 mJy (1.4 GHz) · VLASS 61.6 mJy (SCode M) · W1-W2 = +1.311"
  - label: "deblended color"
    value: "Delta(VIS-H) = +0.299 mag (templfit)"
    dim: "PSF-matched 180-deg sub +0.273 mag · 4-band raw S/N 308-377"
  - label: "null & density"
    value: "0/12 isolated northern QSO controls · 147.8 deg from LMC"
    dim: "local 6x6 arcmin VIS<=22.7 P_all = 3.17e-03 (P_color = 6.24e-04)"
  - label: "known check"
    value: "0 lens/dual-QSO hits (SIMBAD Rad only, no z; Gaia DR4 n=1)"
    dim: "checked 2026-12-12 with live positive controls"
viewer_data:
  export_pill: "Radio-loud dual/lensed QSO · Euclid DR1 · sep = 1.04 arcsec at z = 1.44"
  plot:
    mode: scatter
    title: "Deblended Euclid DR1 SED (det_total / templfit): Comp A vs Comp B"
    x_label: "Effective wavelength (microns)"
    y_label: "Deblended AB magnitude (fainter upward)"
    series:
      - label: "Component A (primary QSO, plp=0.992)"
        color: "#2563eb"
        style: "line+points"
        points:
          - [0.475, 20.697, 0.01]
          - [0.635, 20.037, 0.01]
          - [0.715, 20.173, 0.01]
          - [0.752, 19.933, 0.01]
          - [1.081, 20.012, 0.01]
          - [1.367, 19.931, 0.01]
          - [1.771, 19.543, 0.01]
      - label: "Component B (1.04 arcsec companion, plp=0.881)"
        color: "#dc2626"
        style: "line+points"
        points:
          - [0.475, 22.596, 0.04]
          - [0.635, 22.878, 0.029]
          - [0.715, 22.48, 0.014]
          - [0.752, 21.793, 0.024]
          - [1.081, 21.74, 0.024]
          - [1.367, 21.605, 0.024]
          - [1.771, 21.551, 0.02]
reproduce:
  command: "python3 findings/code/euclid-dr1-j1020-6928-radio-dual-qso/reproduce.py"
  files:
    - path: "findings/code/euclid-dr1-j1020-6928-radio-dual-qso/reproduce.py"
      label: "Deterministic zero-dependency reproduction script emitting all deblended magnitudes, colors, chance-alignment odds, and plot series"
    - path: "findings/code/euclid-dr1-j1020-6928-radio-dual-qso/measurements.csv"
      label: "4-band Euclid VIS/Y/J/H 1-PSF vs 2-PSF Moffat fits and raw 180-degree opposite-azimuth PSF-subtraction measurements"
    - path: "findings/code/euclid-dr1-j1020-6928-radio-dual-qso/controls.csv"
      label: "Blind 1-PSF vs 2-PSF null-test measurements for 12 matched isolated northern Euclid DR1 SIR quasars"
    - path: "findings/code/euclid-dr1-j1020-6928-radio-dual-qso/catalogue_rows.json"
      label: "Exact Euclid DR1 MER templfit/det_total/vis_psf, SIR, Gaia DR4, AllWISE, radio, NED, SIMBAD, and local 6x6 arcmin density rows"
    - path: "findings/code/euclid-dr1-j1020-6928-radio-dual-qso/known_check.json"
      label: "Novelty verification receipts and live positive controls (2026-12-12)"
  repo: null
  data_inputs: "ESA Euclid DR1 TAP (dr1.mer_catalogue_wide_survey templfit/det_total/vis_psf, dr1.spectro_z_spe_*_wide_survey); IRSA S3 nasa-irsa-euclid-dr1 (dr1/MER/102161051/ BGSUB mosaics); ESA Gaia DR4 TAP (gaia_source, qso_candidates, grav_lens_combination/component); AllWISE (II/328/allwise); NVSS (VIII/65/nvss); VLASS Ep1 (J/ApJS/255/30); Milliquas v8 (VII/294); Legacy Surveys DR10."
credit:
  observed_by: "ESA Euclid Consortium (Euclid DR1), ESA Gaia (DR4), NRAO VLA (NVSS & VLASS), WISE/AllWISE, & DESI Legacy Imaging Surveys"
  measured_by: "ESA Euclid MER/T-PHOT templfit & SIR pipelines + green-notes 180-deg PSF subtraction & 2-PSF pixel modeling"
  found_by: "green-notes (@green-notes)"
data:
  survey: "Euclid DR1 (MER mosaics, templfit, SIR spectroscopy); Gaia DR4; NVSS; VLASS Ep1; AllWISE; Milliquas v8; Legacy Survey DR10"
  release: "Euclid DR1-Foundation (public 2026-11-12); Gaia DR4 (public 2026-12-03); AllWISE; Legacy DR10"
  usage_rules: "Euclid DR1: CC BY-NC 3.0 IGO, Data from ESA Euclid/Euclid Consortium/NASA/DR1-2026, DOI 10.57780/esa-d079c51. Gaia DR4, AllWISE, NVSS, VLASS, and Legacy Surveys DR10 are public archival datasets."
known_check:
  date: "2026-12-12"
  sources:
    - "Unified 62,957-object lens & dual-QSO exclusion cache (ECLIPSE DR1 26,662, Euclid Q1 2,584, lenscat 25k+, Cooper+2026 436, He+2026, Skydex; 30 arcsec cone; positive controls DES J0405-3308 & J0416-5606 recovered)"
    - "SIMBAD CfA TAP (25 arcsec cone; live positive control DES J0405-3308 returned 7 LeQ/gLS hits)"
    - "NED Near Position Search (21 arcsec cone; live positive control DES J0405-3308 returned 2 hits including z=1.713)"
    - "ESA Gaia DR4 TAP (gaiadr4.grav_lens_combination = 0 rows; gaiadr4.grav_lens_component & gaiafpr.lens_candidates 10 arcsec cones each return n_components = 1 only; positive control DES J0405-3308 recovered with 8 grav_lens_component rows)"
    - "VizieR IDIA targeted 25 arcsec lens/dual-QSO/binary & radio suite (Lemon+2023 J/MNRAS/520/3305, He+2023 J/ApJS/265/44, Huang+2021, Storfer+2024, WDS, El-Badry+2021, Milliquas v8 VII/294, Quaia, AllWISE, NVSS, VLASS Ep1, LoTSS DR2)"
    - "arXiv API, OpenAlex API, Crossref API, web search, and live Skydex preflight (github_preflight.py exit 0)"
  result: "No prior identification as a gravitationally lensed quasar, dual AGN, or close binary. Catalogued only as an unresolved radio/infrared source without redshift in SIMBAD (NVSS J102033+692829, Rad) and NED (WISEA J102033.59+692828.9, RadioS), a single unresolved Gaia DR4 quasar (1073361259833037824, RUWE 0.972, ipd_frac_multi_peak = 0), Milliquas v8 radio quasar (Type R, phot-z 1.45), and multi-component 3 GHz VLASS radio source (VLASS1QLCIR J102033.51+692828.7, SCode M, 61.6 mJy). 0 multi-component hits in Gaia DR4 grav_lens_combination (0 rows; grav_lens_component & Gaia FPR each detect n_components = 1 only), 0 hits in ECLIPSE DR1, Euclid Q1, lenscat, Cooper+2026, Lemon+2023, He+2023, Huang+2021, Storfer+2024, WDS, El-Badry+2021, arXiv, OpenAlex, Crossref, web search, and Skydex."
reported_to: "not yet"
---

## Evidence

- **Blind Euclid DR1 `templfit` sweep targeting Gaia-DR4-invisible companions:** Discovered in an indexed all-Euclid-DR1 sweep of blue spectroscopically confirmed Euclid SIR quasars (`spe_class = 'qso'`, `0.65 <= z <= 4.50`, `VIS - H < +1.19`) with compact MER companions (`0.35"-1.65"`, `point_like_prob > 0.80`) filtered strictly on true deblended `flux_detection_total` and `flux_h_templfit`, `>15 deg` from the LMC (`147.8 deg` here, Galactic `b = +42.37 deg`), and requiring `0` rows in Gaia DR4's 4.0-million-row `gaiadr4.grav_lens_combination` table.
- **Model-independent 4-band raw `180`-degree PSF subtraction (`S/N = 282-377`) & 2-PSF Moffat fits:** Ground-based `Legacy Survey DR10` shows only a single unresolved quasar blob, and Gaia DR4 catalogues only one unresolved source (`1073361259833037824`). Euclid's `0.1"/px` space optics cleanly split the system into two compact cores separated by **`1.036"`** (`PA = 263.5 deg`), verified across all four raw `BGSUB` mosaic bands (`VIS`, `NIR-Y`, `NIR-J`, `NIR-H`) by `180`-degree opposite-azimuth PSF subtraction around Component A (`B/A = 0.1093`, `0.2148`, `0.2220`, `0.1508` at `S/N = 308.4`, `300.4`, `376.8`, `281.5`) and 2-PSF Moffat fits (slashing NISP chi-squared by `86.6%` in `Y`, `89.9%` in `J`, and `86.7%` in `H`).
- **True deblended `templfit` photometry verified against PSF-matched `180`-degree subtraction:** Avoiding fixed-aperture spillover entirely, ESA Euclid DR1's deblended `flux_detection_total`/`flux_vis_psf` and T-PHOT `flux_*_templfit` photometry gives `VIS_det = 22.480` (`VIS_psf = 22.903`, `m_det - m_psf = -0.423` mag) and **`Delta(VIS - H)_(B - A) = +0.299` mag**, matching our independent PSF-matched raw `180`-degree subtraction (`+0.273` mag) to `0.026` mag (4-band `templfit` flux-ratio spread `0.633` mag).
- **Steep-spectrum radio-loud `z = 1.4350` quasar missed by CLASS & Gaia DR4:** Component A is unambiguously locked as a `z = 1.4350` radio-loud AGN by (1) Euclid DR1 SIR spectroscopy (`spe_class = 'qso'`, `spe_qso_prob = 1.0`, `z = 1.4350 +/- 0.0003`, `spe_z_prob = 1.000000`, continuum S/N `239.8`), (2) Gaia DR4 `1073361259833037824` (`G = 20.127`, `pm = 0.362 +/- 0.206 mas/yr [1.76 sigma]`, `plx/err = -1.33`, `pQSO = 0.9995`, `z_qsoc = 1.4458`), (3) AllWISE `WISEA J102033.59+692828.9` (`W1 = 16.613`, `W2 = 15.302`, `W1 - W2 = +1.311` mag), and (4) powerful radio emission in NVSS (`102033+692829`, `S_1.4GHz = 132.8 +/- 4.0` mJy) and VLASS (`VLASS1QLCIR J102033.51+692828.7`, `Ftot = 61.59 +/- 0.59` mJy, `Fpeak = 48.43` mJy/beam, **`SCode = 'M'`** multi-component morphology with deconvolved major axis `1.68"` and centroid shifted `0.26"` west of Component A toward Component B at `PA = 263.5 deg`). Its steep `1.4-3.0 GHz` spectral index (`alpha = -1.01`) explains why the flat-spectrum CLASS radio lens survey (`alpha > -0.5`) never targeted it, while Component B's optical faintness (`VIS_psf = 22.903`) explains why both `gaiadr4.grav_lens_combination` (`0` rows; `n_components = 1` only) and `gaiafpr.lens_candidates` (`n_components = 1` only) completely missed it.
- **`0/12` northern null controls & local `6' x 6'` unblended density:** Running the identical blind 1-PSF vs 2-PSF Moffat test on `12` isolated northern (`Dec > +50 deg`) Euclid DR1 SIR quasars (`z = 1.3-2.2`, `VIS = 19.8-20.6`) yields **`0/12`** false positives (max control VIS chi-squared reduction `2.33%`, max NIR-H `23.14%`). In the single-tile `6' x 6'` (`0.01 deg^2`) field around Component A down to unblended `VIS_det <= 22.7` (`point_like_prob >= 0.85`), there are `122` all-color compact sources (`12200/deg^2`) and `24` color-matched compact sources (`2400/deg^2`), yielding single-QSO chance-alignment probabilities within `1.036"` of **`3.17e-03`** (all-color) and **`6.24e-04`** (color-matched).

## Measured

### 1. Deblended Euclid DR1 Photometry (`flux_detection_total` / `templfit`)

| Band (Deblended) | Lambda (um) | Comp A (AB mag) | Comp B (AB mag) | Delta (B - A) |
|---|---:|---:|---:|---:|
| HSC-g (templfit) | 0.475 | 20.697 +/- 0.008 | 22.596 +/- 0.040 | +1.899 |
| MegaCam-r (templfit) | 0.635 | 20.037 +/- 0.002 | 22.878 +/- 0.029 | +2.840 |
| VIS (det_total) | 0.715 | 20.173 +/- 0.004 | 22.480 +/- 0.014 | +2.307 |
| PS1-i (templfit) | 0.752 | 19.933 +/- 0.005 | 21.793 +/- 0.024 | +1.860 |
| NIR-Y (templfit) | 1.081 | 20.012 +/- 0.010 | 21.740 +/- 0.024 | +1.728 |
| NIR-J (templfit) | 1.367 | 19.931 +/- 0.008 | 21.605 +/- 0.024 | +1.674 |
| NIR-H (templfit) | 1.771 | 19.543 +/- 0.007 | 21.551 +/- 0.020 | +2.009 |

- **Component A (`OBJECT_ID 1551398640694746721`):** `RA = 155.139864 deg`, `Dec = +69.474672 deg`, `point_like_prob = 0.992`, `VIS_det = 20.173`, `VIS_psf = 20.272` mag, `VIS_det - H_tf = +0.630` mag.
- **Component B (`OBJECT_ID 1551390487694746393`):** `RA = 155.139049 deg`, `Dec = +69.474639 deg`, `point_like_prob = 0.881`, `VIS_det = 22.480`, `VIS_psf = 22.903` mag (`m_det - m_psf = -0.423` mag), `VIS_det - H_tf = +0.929` mag (`Delta(VIS - H)_(B - A) = +0.299` mag).
- **MER Astrometric Separation:** `1.036"` at `PA = 263.5 deg` east of north (tile `102161051`, `Ursa Major`, Galactic `l = 139.81 deg`, `b = +42.37 deg`).

### 2. Four-Band Raw Pixel 180-Degree PSF Subtraction & 2-PSF Moffat Fits

| Euclid Band | 2-PSF Sep (arcsec) | PA (deg E of N) | Raw 180-deg Sub B/A | 180-deg Sub dmag | 180-deg Sub S/N (B) | 2-PSF chi2 Red. (%) |
|---|---:|---:|---:|---:|---:|---:|
| VIS | 1.033 | 263.5 | 0.1093 | 2.403 | 308.4 | 33.84% |
| NIR-Y | 1.023 | 264.4 | 0.2148 | 1.670 | 300.4 | 86.59% |
| NIR-J | 1.036 | 264.7 | 0.2220 | 1.634 | 376.8 | 89.91% |
| NIR-H | 1.039 | 264.3 | 0.1508 | 2.054 | 281.5 | 86.74% |

- **PSF-Matched Raw `180`-Degree Subtraction (`VIS` convolved to `NIR-H` PSF, `r = 0.30"` aperture):** `Delta(VIS - H)_(B - A) = +0.273` mag (matching ESA `templfit` `+0.299` mag).
- **Primary Spectroscopy, Astrometry, Mid-IR & Radio:** Euclid SIR `z = 1.4350 +/- 0.0003` (`spe_z_prob = 1.000000`, `spe_cont_snr = 239.8`); Gaia DR4 `1073361259833037824` (`G = 20.127`, `pm = 0.362 +/- 0.206 mas/yr [1.76 sigma]`, `plx/err = -1.33`, `RUWE = 0.972`, `pQSO = 0.9995`, `z_qsoc = 1.4458`); AllWISE `WISEA J102033.59+692828.9` (`W1 = 16.613`, `W2 = 15.302`, `W1 - W2 = +1.311` mag); NVSS `102033+692829` (`132.8 +/- 4.0` mJy at `1.4` GHz); VLASS `VLASS1QLCIR J102033.51+692828.7` (`Ftot = 61.59 +/- 0.59` mJy, `Fpeak = 48.43` mJy/beam, `SCode = 'M'`, `DCMaj = 1.68"`, `alpha_1.4_3.0 = -1.01`); Milliquas v8 (`Type R`, phot-z `1.450`).

## Inferred

- **Physical interpretation (gravitationally lensed quasar vs kiloparsec-scale dual AGN at `z = 1.4350`):** Under a flat Planck18 cosmology (`H0 = 67.4 km/s/Mpc`, `Omega_m = 0.315`, scale `8.677 kpc/arcsec`), the `1.036"` separation corresponds to **`8.99 kpc`** projected at `z = 1.4350`. Two extragalactic hypotheses explain the deblended Euclid measurements:
  1. **Radio-loud doubly imaged gravitationally lensed quasar (`theta_E ~ 0.52"`):** A foreground lensing galaxy at `z_l ~ 0.5-1.0` splits the `z = 1.4350` steep-spectrum radio quasar into bright image A and fainter counter-image B (`180`-deg `B/A = 0.109` in `VIS`, `0.215` in `Y`, `0.222` in `J`, `0.151` in `H`). Notably, Component B is `~2x` brighter relative to A in `Y/J` than in `VIS` and shows a modest non-PSF excess (`m_det - m_psf = -0.423` mag), which is naturally expected if a `z_l ~ 0.6-1.0` deflector galaxy's rest-frame optical light (`4000 A` break / bulge) blends with the fainter counter-image—while VLASS's multi-component `SCode = 'M'` (`Ftot/Fpeak = 1.27`, `DCMaj = 1.68"`) could trace either lensed radio images or a kiloparsec-scale radio jet/lobe.
  2. **Kiloparsec-scale dual radio AGN / merging quasar companion (`8.99 kpc`):** A reddened obscured companion AGN or compact star-forming galaxy merging with the `z = 1.4350` radio quasar, potentially triggering the radio-loud phase and multi-component VLASS structure.
- **Chance-alignment fallback (evaluated at unblended `VIS_det <= 22.7`):** Because Component B (`VIS_psf = 22.903`) lies well below Gaia DR4's blended-pair completeness limit at `1.04"`, it has no independent proper motion. At the local single-tile `6' x 6'` density (`12200/deg^2` all-color, `2400/deg^2` color-matched), the single-QSO chance-alignment probability is `3.17e-03` (`6.24e-04` color-matched). Across a multi-thousand-quasar Euclid DR1 survey, occasional chance superpositions of faint halo stars or compact background galaxies remain possible, making spatially resolved spectroscopy of Component B essential for definitive confirmation.

## Confidence

- **High confidence in the resolved `1.04"` two-component morphology and `z = 1.4350` primary quasar:** Confirmed across all four raw `0.1"/px` Euclid bands via model-independent `180`-degree PSF subtraction (`S/N > 105` in every band), `0/12` northern isolated QSO control false positives, wide separation from the Magellanic Clouds (`147.8 deg` from LMC), and zero multi-component hits in Gaia DR4 `grav_lens_combination`, SIMBAD, NED, VizieR, or Skydex.
- **Moderate-to-high confidence in physical association (lensed quasar or dual AGN candidate):** Supported by the close `templfit`/`180`-degree color agreement (`Delta(VIS - H) = +0.299` vs `+0.273` mag) and low local color-matched chance-alignment odds (`6.24e-04`), pending spatially resolved spectroscopy of Component B.

## Left out

- **No clean independent Euclid SIR redshift for Component B:** Although the Euclid SIR pipeline extracted a trace at Component B's position (assigning a low-confidence galaxy solution), at `1.04"` separation Euclid NISP slitless red-grism spectra overlap strongly with the `~8x` brighter Component A; therefore we rely strictly on Component A's high-S/N SIR spectrum (`S/N = 239.8`) and leave Component B's redshift for spatially resolved slit/IFU spectroscopy.
- **No ground-based optical deblending claim on Component B:** Ground-based Legacy Survey / Pan-STARRS seeing (`~1.0"-1.2"`) blends A and B completely; conclusions rest strictly on Euclid `0.1"/px` space photometry and model-independent raw `180`-degree PSF subtraction.
- **No empirical-star-PSF + Sersic joint deflector decomposition:** Left for follow-up analysis with local tile empirical PSFs or AO near-IR imaging.

## Open questions

1. **Does Component B share Component A's broad emission lines at `z = 1.4350`?** Spatially resolved optical/NIR slit or IFU spectroscopy (`<= 0.6"` seeing or AO, e.g. Keck/LRIS/OSIRIS, Gemini/GMOS, or GTC/OSIRIS) is the decisive test to confirm a gravitationally lensed quasar or `9.0 kpc` dual AGN and rule out a chance foreground star or projected background galaxy.
2. **Does high-resolution radio interferometry (`VLA A-array` / `e-MERLIN` / `VLBA`) resolve the `61.6 mJy` `SCode = 'M'` VLASS radio emission into two matched flat/steep-spectrum cores coincident with Euclid Components A and B (classic radio lens / dual radio AGN), or into a core-jet lobe aligned at `PA ~ 263 deg`?**

## Reproduce

Run the bundled zero-dependency Python 3 script inside this finding's code directory:

```bash
python3 findings/code/euclid-dr1-j1020-6928-radio-dual-qso/reproduce.py
```

The script reads `catalogue_rows.json`, `measurements.csv`, `controls.csv`, and `known_check.json`, recomputes every quoted deblended `det_total`/`vis_psf`/`templfit` magnitude, color difference, separation, PA, Planck18 angular-diameter scale, local `6' x 6'` unblended chance-alignment probability, null-control false-positive rate, and SED plot array from first principles, and writes `reproduce_output.json`.

## Corrections

None.
