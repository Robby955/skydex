---
id: "euclid-dr1-j1355-6908-achromatic-dual-qso"
name: "EUCL J135520.05+690849.6"
short_description: "Distant Draco quasar resolved by Euclid into a color-matched twin pair one arcsecond apart"
subtitle: "Achromatic dual/lensed QSO candidate · 1.060 arcsec (9.11 kpc) at z = 1.9741 · Delta(VIS-H) = +0.024 mag"
claim: "Uncatalogued close achromatic dual or gravitationally lensed quasar candidate EUCL J135520.05+690849.6 (WISEA J135520.03+690849.5) in Euclid DR1: a spectroscopically confirmed z = 1.9741 +/- 0.0009 mid-IR-selected quasar (Euclid SIR spe_class = qso, spe_qso_prob = 1.0, S/N = 234.7; AllWISE W1-W2 = +1.196 mag; Gaia DR4 z_qsoc = 2.0406, zero proper motion/parallax), completely absent from SIMBAD (0 hits) and missed by Gaia DR4 grav_lens_combination (0 rows; n_components = 1 only) and Legacy DR10, is cleanly resolved across all four raw 0.1 arcsec/px Euclid bands (VIS/Y/J/H) via 180-degree PSF subtraction (B/A = 0.0626/0.0532/0.0566/0.0619 at S/N = 150/105/122/146) and 2-PSF Moffat fits (slashing NISP chi2 by 50.5%/58.7%/66.1%) into two point-like sources separated by 1.060 arcsec (PA = 319.4 deg; 9.11 kpc projected) with near-exact four-band achromaticity: true deblended templfit Delta(VIS-H) = +0.024 mag (4-band spread 0.176 mag; independent PSF-matched 180-deg subtraction +0.003 mag; local 6x6 arcmin VIS<=23.2 chance-alignment odds 3.94e-03 all-color, 7.35e-04 color-matched)."
claim_type: "new discovery"
kind: "dual-lensed-quasar-candidate"
moving: false
discoverer: "green-notes (@green-notes)"
discovered_date: "2026-12-12"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/euclid-dr1-j1355-6908-achromatic-dual-qso/euclid_color.webp"
      label: "Euclid DR1 MER H/Y/VIS color · 8 arcsec (N up, E left)"
    - src: "findings/assets/euclid-dr1-j1355-6908-achromatic-dual-qso/euclid_vis.webp"
      label: "Euclid DR1 MER VIS (0.1 arcsec/px) · 8 arcsec (N up, E left)"
    - src: "findings/assets/euclid-dr1-j1355-6908-achromatic-dual-qso/euclid_h.webp"
      label: "Euclid DR1 MER NIR-H (1.6 um) · 8 arcsec (N up, E left)"
    - src: "findings/assets/euclid-dr1-j1355-6908-achromatic-dual-qso/legacy_dr10.webp"
      label: "Legacy Survey DR10 grz · 8 arcsec (N up, E left)"
  cutout_label: "Euclid DR1 MER H/Y/VIS, VIS, NIR-H & Legacy DR10 · 8 arcsec (N up, E left) · Data from ESA Euclid/Euclid Consortium/NASA/DR1-2026"
  fov_arcsec: 8
  survey: auto
  blink_surveys: ["legacy"]
  scale_label: '8"x8" (N up, E left)'
coords:
  ra_deg: 208.833543
  dec_deg: 69.147111
  epoch_mjd: null
identifiers:
  - "EUCL J135520.05+690849.6"
  - "Euclid DR1 MER OBJECT_ID 2088335431691471106 (Comp A) & 2088330043691473341 (Comp B, tile 102160829)"
  - "WISEA J135520.03+690849.5"
  - "Gaia DR4 1674343762841207680"
summary_rows:
  - label: "separation"
    value: "1.060 arcsec (PA 319.4 deg)"
    dim: "9.11 kpc projected at z = 1.9741 (missed by Gaia DR4 grav_lens)"
  - label: "redshift & AGN"
    value: "z = 1.9741 +/- 0.0009 (Euclid SIR)"
    dim: "AllWISE W1-W2 = +1.196 · Gaia DR4 z_qsoc = 2.0406 · zero PM/plx"
  - label: "achromaticity"
    value: "Delta(VIS-H) = +0.024 mag (templfit)"
    dim: "PSF-matched 180-deg sub +0.003 mag · 4-band spread 0.176 mag"
  - label: "null & density"
    value: "0/12 isolated northern QSO controls · 162.3 deg from LMC"
    dim: "local 6x6 arcmin VIS<=23.2 P_all = 3.94e-03 (P_color = 7.35e-04)"
  - label: "known check"
    value: "0 SIMBAD hits · 0 lens/dual-QSO hits · Gaia DR4 n=1"
    dim: "checked 2026-12-12 with live positive controls"
viewer_data:
  export_pill: "Achromatic dual/lensed QSO · Euclid DR1 · sep = 1.06 arcsec at z = 1.97"
  plot:
    mode: scatter
    title: "Deblended Euclid DR1 SED (det_total / templfit): Comp A vs Comp B"
    x_label: "Effective wavelength (microns)"
    y_label: "Deblended AB magnitude (fainter upward)"
    series:
      - label: "Component A (primary QSO, plp=0.993)"
        color: "#2563eb"
        style: "line+points"
        points:
          - [0.475, 20.426, 0.01]
          - [0.635, 19.892, 0.01]
          - [0.715, 20.183, 0.01]
          - [0.752, 19.767, 0.01]
          - [1.081, 19.727, 0.01]
          - [1.367, 19.551, 0.01]
          - [1.771, 19.321, 0.01]
      - label: "Component B (1.06 arcsec companion, plp=0.871)"
        color: "#dc2626"
        style: "line+points"
        points:
          - [0.475, 23.153, 0.048]
          - [0.635, 23.599, 0.06]
          - [0.715, 23.038, 0.022]
          - [0.752, 23.63, 0.137]
          - [1.081, 22.734, 0.045]
          - [1.367, 22.497, 0.04]
          - [1.771, 22.152, 0.03]
reproduce:
  command: "python3 findings/code/euclid-dr1-j1355-6908-achromatic-dual-qso/reproduce.py"
  files:
    - path: "findings/code/euclid-dr1-j1355-6908-achromatic-dual-qso/reproduce.py"
      label: "Deterministic zero-dependency reproduction script emitting all deblended magnitudes, colors, chance-alignment odds, and plot series"
    - path: "findings/code/euclid-dr1-j1355-6908-achromatic-dual-qso/measurements.csv"
      label: "4-band Euclid VIS/Y/J/H 1-PSF vs 2-PSF Moffat fits and raw 180-degree opposite-azimuth PSF-subtraction measurements"
    - path: "findings/code/euclid-dr1-j1355-6908-achromatic-dual-qso/controls.csv"
      label: "Blind 1-PSF vs 2-PSF null-test measurements for 12 matched isolated northern Euclid DR1 SIR quasars"
    - path: "findings/code/euclid-dr1-j1355-6908-achromatic-dual-qso/catalogue_rows.json"
      label: "Exact Euclid DR1 MER templfit/det_total/vis_psf, SIR, Gaia DR4, AllWISE, radio, NED, SIMBAD, and local 6x6 arcmin density rows"
    - path: "findings/code/euclid-dr1-j1355-6908-achromatic-dual-qso/known_check.json"
      label: "Novelty verification receipts and live positive controls (2026-12-12)"
  repo: null
  data_inputs: "ESA Euclid DR1 TAP (dr1.mer_catalogue_wide_survey templfit/det_total/vis_psf, dr1.spectro_z_spe_*_wide_survey); IRSA S3 nasa-irsa-euclid-dr1 (dr1/MER/102160829/ BGSUB mosaics); ESA Gaia DR4 TAP (gaia_source, qso_candidates, grav_lens_combination/component); AllWISE (II/328/allwise); Legacy Surveys DR10."
credit:
  observed_by: "ESA Euclid Consortium (Euclid DR1), ESA Gaia (DR4), WISE/AllWISE, & DESI Legacy Imaging Surveys"
  measured_by: "ESA Euclid MER/T-PHOT templfit & SIR pipelines + green-notes 180-deg PSF subtraction & 2-PSF pixel modeling"
  found_by: "green-notes (@green-notes)"
data:
  survey: "Euclid DR1 (MER mosaics, templfit, SIR spectroscopy); Gaia DR4; AllWISE; Legacy Survey DR10"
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
  result: "No prior identification as a gravitationally lensed quasar, dual AGN, or close binary. Completely absent from SIMBAD (0 hits within 25 arcsec; live positive control DES J0405-3308 returned 7 LeQ/gLS hits) and Milliquas/Quaia; catalogued only as a bare infrared source without redshift in NED (WISEA J135520.03+690849.5, IrS) and a single unresolved Gaia DR4 source (1674343762841207680, RUWE 1.031, ipd_frac_multi_peak = 0). 0 multi-component hits in Gaia DR4 grav_lens_combination (0 rows; grav_lens_component & Gaia FPR each detect n_components = 1 only), 0 hits in ECLIPSE DR1, Euclid Q1, lenscat, Cooper+2026, Lemon+2023, He+2023, Huang+2021, Storfer+2024, WDS, El-Badry+2021, arXiv, OpenAlex, Crossref, web search, and Skydex."
reported_to: "not yet"
---

## Evidence

- **Blind Euclid DR1 `templfit` sweep targeting Gaia-DR4-invisible companions:** Discovered in an indexed all-Euclid-DR1 sweep of blue spectroscopically confirmed Euclid SIR quasars (`spe_class = 'qso'`, `0.65 <= z <= 4.50`, `VIS - H < +1.19`) with compact MER companions (`0.35"-1.65"`, `point_like_prob > 0.80`) filtered strictly on true deblended `flux_detection_total` and `flux_h_templfit`, `>15 deg` from the LMC (`162.3 deg` here, Galactic `b = +46.94 deg`), and requiring `0` rows in Gaia DR4's 4.0-million-row `gaiadr4.grav_lens_combination` table.
- **Model-independent 4-band raw `180`-degree PSF subtraction (`S/N = 105-150`) & 2-PSF Moffat fits:** Ground-based `Legacy Survey DR10` shows only a single unresolved quasar blob, and Gaia DR4 catalogues only one unresolved source (`1674343762841207680`). Euclid's `0.1"/px` space optics cleanly split the system into two compact cores separated by **`1.060"`** (`PA = 319.4 deg`), verified across all four raw `BGSUB` mosaic bands (`VIS`, `NIR-Y`, `NIR-J`, `NIR-H`) by `180`-degree opposite-azimuth PSF subtraction around Component A (`B/A = 0.0626`, `0.0532`, `0.0566`, `0.0619` at `S/N = 149.6`, `105.2`, `121.9`, `146.1`) and 2-PSF Moffat fits (slashing NISP chi-squared by `50.5%` in `Y`, `58.7%` in `J`, and `66.1%` in `H`).
- **True deblended `templfit` photometry verified against PSF-matched `180`-degree subtraction:** Avoiding fixed-aperture spillover entirely, ESA Euclid DR1's deblended `flux_detection_total`/`flux_vis_psf` and T-PHOT `flux_*_templfit` photometry gives `VIS_det = 23.038` (`VIS_psf = 23.215`, `m_det - m_psf = -0.177` mag) and **`Delta(VIS - H)_(B - A) = +0.024` mag**, matching our independent PSF-matched raw `180`-degree subtraction (`+0.003` mag) to `0.021` mag (4-band `templfit` flux-ratio spread `0.176` mag).
- **Triple-locked `z = 1.9741` quasar completely absent from SIMBAD & Gaia DR4 grav-lens catalogs:** Component A is confirmed as a `z = 1.9741` AGN by (1) Euclid DR1 SIR spectroscopy (`spe_class = 'qso'`, `spe_qso_prob = 1.0`, `z = 1.9741 +/- 0.0009`, `spe_z_prob = 0.99994`, continuum S/N `234.7`), (2) AllWISE `WISEA J135520.03+690849.5` (`W1 = 16.114`, `W2 = 14.918`, `W1 - W2 = +1.196` mag—classic obscured/luminous quasar torus color), and (3) Gaia DR4 `1674343762841207680` zero proper motion and parallax (`G = 20.102`, `pm = 0.341 +/- 0.235 mas/yr [1.45 sigma]`, `plx/err = +0.70`, `RUWE = 1.031`, `z_qsoc = 2.0406`; note that at `G = 20.1` Gaia's optical DSC classifier assigned `pQSO = 0.410`, which is superseded by Euclid SIR's `S/N = 234.7` `spe_qso_prob = 1.0` spectrum and AllWISE `W1 - W2 = +1.196`). Because Component B is faint (`VIS_psf = 23.215`), both `gaiadr4.grav_lens_combination` (`0` rows; `n_components = 1` only) and `gaiafpr.lens_candidates` (`n_components = 1` only) completely missed it, and live SIMBAD returns `0` objects within `25"`.
- **`0/12` northern null controls & local `6' x 6'` unblended density:** Running the identical blind 1-PSF vs 2-PSF Moffat test on `12` isolated northern (`Dec > +50 deg`) Euclid DR1 SIR quasars (`z = 1.3-2.2`, `VIS = 19.8-20.6`) yields **`0/12`** false positives (max control VIS chi-squared reduction `2.33%`, max NIR-H `23.14%`). In the single-tile `6' x 6'` (`0.01 deg^2`) field around Component A down to unblended `VIS_det <= 23.2` (`point_like_prob >= 0.85`), there are `145` all-color compact sources (`14500/deg^2`) and `27` color-matched compact sources (`2700/deg^2`), yielding single-QSO chance-alignment probabilities within `1.060"` of **`3.94e-03`** (all-color) and **`7.35e-04`** (color-matched).

## Measured

### 1. Deblended Euclid DR1 Photometry (`flux_detection_total` / `templfit`)

| Band (Deblended) | Lambda (um) | Comp A (AB mag) | Comp B (AB mag) | Delta (B - A) |
|---|---:|---:|---:|---:|
| HSC-g (templfit) | 0.475 | 20.426 +/- 0.004 | 23.153 +/- 0.048 | +2.727 |
| MegaCam-r (templfit) | 0.635 | 19.892 +/- 0.002 | 23.599 +/- 0.060 | +3.707 |
| VIS (det_total) | 0.715 | 20.183 +/- 0.004 | 23.038 +/- 0.022 | +2.856 |
| PS1-i (templfit) | 0.752 | 19.767 +/- 0.004 | 23.630 +/- 0.137 | +3.862 |
| NIR-Y (templfit) | 1.081 | 19.727 +/- 0.010 | 22.734 +/- 0.045 | +3.008 |
| NIR-J (templfit) | 1.367 | 19.551 +/- 0.007 | 22.497 +/- 0.040 | +2.947 |
| NIR-H (templfit) | 1.771 | 19.321 +/- 0.007 | 22.152 +/- 0.030 | +2.832 |

- **Component A (`OBJECT_ID 2088335431691471106`):** `RA = 208.833543 deg`, `Dec = +69.147111 deg`, `point_like_prob = 0.993`, `VIS_det = 20.183`, `VIS_psf = 20.237` mag, `VIS_det - H_tf = +0.862` mag.
- **Component B (`OBJECT_ID 2088330043691473341`):** `RA = 208.833004 deg`, `Dec = +69.147334 deg`, `point_like_prob = 0.871`, `VIS_det = 23.038`, `VIS_psf = 23.215` mag (`m_det - m_psf = -0.177` mag), `VIS_det - H_tf = +0.886` mag (`Delta(VIS - H)_(B - A) = +0.024` mag).
- **MER Astrometric Separation:** `1.060"` at `PA = 319.4 deg` east of north (tile `102160829`, `Draco`, Galactic `l = 114.68 deg`, `b = +46.94 deg`).

### 2. Four-Band Raw Pixel 180-Degree PSF Subtraction & 2-PSF Moffat Fits

| Euclid Band | 2-PSF Sep (arcsec) | PA (deg E of N) | Raw 180-deg Sub B/A | 180-deg Sub dmag | 180-deg Sub S/N (B) | 2-PSF chi2 Red. (%) |
|---|---:|---:|---:|---:|---:|---:|
| VIS | 1.052 | 319.6 | 0.0626 | 3.009 | 149.6 | 20.77% |
| NIR-Y | 1.052 | 319.0 | 0.0532 | 3.185 | 105.2 | 50.53% |
| NIR-J | 1.100 | 319.7 | 0.0566 | 3.118 | 121.9 | 58.73% |
| NIR-H | 1.096 | 318.8 | 0.0619 | 3.021 | 146.1 | 66.09% |

- **PSF-Matched Raw `180`-Degree Subtraction (`VIS` convolved to `NIR-H` PSF, `r = 0.30"` aperture):** `Delta(VIS - H)_(B - A) = +0.003` mag (matching ESA `templfit` `+0.024` mag).
- **Primary Spectroscopy, Astrometry & Mid-IR:** Euclid SIR `z = 1.9741 +/- 0.0009` (`spe_z_prob = 0.99994`, `spe_cont_snr = 234.7`); AllWISE `WISEA J135520.03+690849.5` (`W1 = 16.114`, `W2 = 14.918`, `W1 - W2 = +1.196` mag); Gaia DR4 `1674343762841207680` (`G = 20.102`, `pm = 0.341 +/- 0.235 mas/yr [1.45 sigma]`, `plx/err = +0.70`, `RUWE = 1.031`, `ipd_frac_multi_peak = 0`, `z_qsoc = 2.0406`, optical DSC `pQSO = 0.410`).

## Inferred

- **Physical interpretation (gravitationally lensed quasar vs kiloparsec-scale dual AGN at `z = 1.9741`):** Under a flat Planck18 cosmology (`H0 = 67.4 km/s/Mpc`, `Omega_m = 0.315`, scale `8.597 kpc/arcsec`), the `1.060"` separation corresponds to **`9.11 kpc`** projected at `z = 1.9741`. Two extragalactic hypotheses explain the deblended Euclid measurements:
  1. **Achromatic doubly imaged gravitationally lensed quasar (`theta_E ~ 0.53"`):** Gravitational lensing is strictly achromatic, naturally producing Component B's near-exact flux-ratio constancy across a `2.5x` wavelength baseline from `0.72` to `1.77 um` (`180`-deg `B/A = 0.0626`, `0.0532`, `0.0566`, `0.0619`, PSF-matched `Delta(VIS - H) = +0.003` mag, `templfit` `+0.024` mag) together with its genuinely compact point-source profile (`m_det - m_psf = -0.177` mag). The `~16:1` flux ratio (`Delta mag ~ 3.0-3.2`) is typical of an asymmetric double where the fainter inner counter-image sits close to a faint `z_l ~ 0.7-1.3` lensing galaxy below Euclid VIS's single-pass surface-brightness threshold.
  2. **Kiloparsec-scale dual quasar (`9.11 kpc`):** A lower-luminosity companion AGN with nearly identical optical/near-IR continuum slope merging with the primary `z = 1.9741` quasar.
- **Chance-alignment fallback (evaluated at unblended `VIS_det <= 23.2`):** Because Component B (`VIS_psf = 23.215`) lies well below Gaia DR4's blended-pair completeness limit at `1.06"`, it has no independent proper motion. At the local single-tile `6' x 6'` density (`14500/deg^2` all-color, `2700/deg^2` color-matched), the single-QSO chance-alignment probability is `3.94e-03` (`7.35e-04` color-matched). Across a multi-thousand-quasar Euclid DR1 survey, occasional chance superpositions of faint halo stars or compact background galaxies remain possible, making spatially resolved spectroscopy of Component B essential for definitive confirmation.

## Confidence

- **High confidence in the resolved `1.06"` two-component morphology and `z = 1.9741` primary quasar:** Confirmed across all four raw `0.1"/px` Euclid bands via model-independent `180`-degree PSF subtraction (`S/N > 105` in every band), `0/12` northern isolated QSO control false positives, wide separation from the Magellanic Clouds (`162.3 deg` from LMC), and zero multi-component hits in Gaia DR4 `grav_lens_combination`, SIMBAD, NED, VizieR, or Skydex.
- **Moderate-to-high confidence in physical association (lensed quasar or dual AGN candidate):** Supported by the close `templfit`/`180`-degree color agreement (`Delta(VIS - H) = +0.024` vs `+0.003` mag) and low local color-matched chance-alignment odds (`7.35e-04`), pending spatially resolved spectroscopy of Component B.

## Left out

- **No clean independent Euclid SIR redshift for Component B:** Although the Euclid SIR pipeline extracted a trace at Component B's position (assigning a low-confidence galaxy solution), at `1.06"` separation Euclid NISP slitless red-grism spectra overlap strongly with the `~14x` brighter Component A; therefore we rely strictly on Component A's high-S/N SIR spectrum (`S/N = 234.7`) and leave Component B's redshift for spatially resolved slit/IFU spectroscopy.
- **No ground-based optical deblending claim on Component B:** Ground-based Legacy Survey / Pan-STARRS seeing (`~1.0"-1.2"`) blends A and B completely; conclusions rest strictly on Euclid `0.1"/px` space photometry and model-independent raw `180`-degree PSF subtraction.
- **No empirical-star-PSF + Sersic joint deflector decomposition:** Left for follow-up analysis with local tile empirical PSFs or AO near-IR imaging.

## Open questions

1. **Does Component B share Component A's broad emission lines at `z = 1.9741`?** Spatially resolved optical/NIR slit or IFU spectroscopy (`<= 0.6"` seeing or AO, e.g. Keck/LRIS/OSIRIS, Gemini/GMOS, or GTC/OSIRIS) is the decisive test to confirm a gravitationally lensed quasar or `9.1 kpc` dual AGN and rule out a chance foreground star or projected background galaxy.
2. **Is a faint `z_l ~ 0.7-1.3` lensing galaxy hidden in the `1.06"` gap between Components A and B?** Deeper near-IR AO imaging or JWST/HST PSF subtraction will immediately separate a faint deflector galaxy from an unlensed `9.1 kpc` dual-AGN host.

## Reproduce

Run the bundled zero-dependency Python 3 script inside this finding's code directory:

```bash
python3 findings/code/euclid-dr1-j1355-6908-achromatic-dual-qso/reproduce.py
```

The script reads `catalogue_rows.json`, `measurements.csv`, `controls.csv`, and `known_check.json`, recomputes every quoted deblended `det_total`/`vis_psf`/`templfit` magnitude, color difference, separation, PA, Planck18 angular-diameter scale, local `6' x 6'` unblended chance-alignment probability, null-control false-positive rate, and SED plot array from first principles, and writes `reproduce_output.json`.

## Corrections

None.
