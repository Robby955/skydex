---
id: "ztf-oph-j182542-eclipsing-hot-subdwarf-candidate"
name: "Gaia DR4 4484236884008831488 (PSO J276.4254+12.0551)"
short_description: "Blue Ophiuchus star drops 88% in brief 33-minute eclipses every 15.4 hours"
subtitle: "Uncatalogued 15.44-hour eclipsing hot subdwarf binary candidate in Ophiuchus with a chromatic reflection effect"
claim: "Candidate uncatalogued HW Virginis-type eclipsing hot subdwarf binary (Gaia DR4 4484236884008831488, P = 0.64341213 +/- 0.00000122 d = 15.44189 hr) showing deep 33.0-minute primary eclipses (up to 2.309 mag / 88.1% flux drop in ZTF zr) across 24 distinct cycles and a phase-locked chromatic out-of-eclipse reflection effect (0.0700 mag peak-to-peak in zr vs. 0.0324 mag in zg)."
claim_type: "new discovery"
kind: "eclipsing-binary-candidate"
moving: false
discoverer: "green-notes (@green-notes)"
discovered_date: "2026-12-12"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/ztf-oph-j182542-eclipsing-hot-subdwarf-candidate/ps1_irg.webp"
      label: 'Pan-STARRS1 i/r/g color stack · 60"×60" (N up, E left)'
    - src: "findings/assets/ztf-oph-j182542-eclipsing-hot-subdwarf-candidate/unwise_neo7.webp"
      label: 'unWISE NEO7 W2/W1 mid-IR stack · 60"×60" (N up, E left)'
  fov_arcsec: 60
  survey: ps1
  scale_label: '60"×60" (N up, E left)'
coords:
  ra_deg: 276.42535289
  dec_deg: 12.05505374
  epoch_mjd: 59600.012638
identifiers:
  - "Gaia DR4 4484236884008831488"
  - "Gaia DR3 4484236884008831488"
  - "PSO J276.4254+12.0551"
  - "ZTF18abnvuxf"
  - "ZTF18admpwbw"
summary_rows:
  - label: "Orbital period"
    value: "15.44189 hr (0.64341213 d)"
    dim: "+/- 0.00000122 d (BMJD_TDB, 4306 orbits)"
  - label: "Primary eclipse"
    value: "2.309 mag (88.1% flux drop)"
    dim: "T14 = 33.0 min, 24 cycles, 0 bright interlopers"
  - label: "Reflection effect"
    value: "0.0700 mag (zr) / 0.0324 mag (zg)"
    dim: "Peak-to-peak (2.16x stronger in red, phase lag +1.33 deg)"
  - label: "Baseline & color"
    value: "zg = 18.116, zr = 18.389 (G = 18.205)"
    dim: "BP-RP = -0.037 (dereddened -0.254), RUWE = 1.039"
viewer_data:
  export_pill: "P = 15.4419 hr · 2.31 mag eclipse (88% drop) · 0.070 mag zr reflection"
  plot:
    mode: phase
    x_label: "Orbital phase (BMJD_TDB; primary eclipse at 0.0, reflection peak at 0.5)"
    y_label: "ZTF Magnitude (AB)"
    invert_y: true
    series:
      - label: "ZTF zr eclipse (clean individual)"
        color: "#dc2626"
        style: "points"
        points:
          - [-0.0447, 18.463, 0.033]
          - [-0.0434, 18.479, 0.034]
          - [-0.0412, 18.442, 0.033]
          - [-0.0405, 18.394, 0.032]
          - [-0.0397, 18.464, 0.033]
          - [-0.0383, 18.423, 0.033]
          - [-0.0374, 18.372, 0.032]
          - [-0.0365, 18.435, 0.033]
          - [-0.0362, 18.466, 0.034]
          - [-0.0351, 18.388, 0.032]
          - [-0.0351, 18.39, 0.032]
          - [-0.0342, 18.403, 0.032]
          - [-0.0305, 18.378, 0.032]
          - [-0.0303, 18.406, 0.032]
          - [-0.0302, 18.39, 0.032]
          - [-0.0292, 18.404, 0.032]
          - [-0.029, 18.32, 0.031]
          - [-0.0269, 18.383, 0.032]
          - [-0.0259, 18.429, 0.033]
          - [-0.025, 18.408, 0.032]
          - [-0.023, 18.468, 0.034]
          - [-0.0229, 18.378, 0.032]
          - [-0.0213, 18.437, 0.033]
          - [-0.0168, 18.662, 0.038]
          - [-0.0153, 18.835, 0.042]
          - [-0.0132, 18.799, 0.041]
          - [-0.0126, 19.142, 0.051]
          - [-0.0118, 19.293, 0.057]
          - [-0.0099, 19.469, 0.064]
          - [-0.0056, 20.698, 0.138]
          - [0.007, 20.673, 0.136]
          - [0.0089, 19.87, 0.084]
          - [0.0105, 19.4, 0.061]
          - [0.0107, 19.51, 0.066]
          - [0.0117, 19.258, 0.056]
          - [0.0125, 19.148, 0.052]
          - [0.0145, 18.929, 0.045]
          - [0.015, 18.902, 0.044]
          - [0.0162, 18.716, 0.039]
          - [0.0177, 18.726, 0.039]
          - [0.0178, 18.649, 0.037]
          - [0.0185, 18.724, 0.039]
          - [0.025, 18.413, 0.032]
          - [0.0254, 18.45, 0.033]
          - [0.0261, 18.346, 0.031]
          - [0.0293, 18.425, 0.033]
          - [0.0317, 18.452, 0.033]
          - [0.032, 18.383, 0.032]
          - [0.033, 18.437, 0.033]
          - [0.036, 18.385, 0.032]
          - [0.0367, 18.366, 0.032]
          - [0.0376, 18.448, 0.033]
          - [0.0378, 18.41, 0.032]
          - [0.0383, 18.514, 0.034]
          - [0.0396, 18.423, 0.033]
          - [0.0409, 18.429, 0.033]
          - [0.0413, 18.393, 0.032]
          - [0.0436, 18.347, 0.031]
          - [0.0438, 18.378, 0.032]
          - [0.0444, 18.424, 0.033]
      - label: "ZTF zg eclipse (clean individual)"
        color: "#16a34a"
        style: "points"
        points:
          - [-0.0432, 18.163, 0.029]
          - [-0.0425, 18.083, 0.028]
          - [-0.0374, 18.11, 0.029]
          - [-0.0367, 18.094, 0.028]
          - [-0.033, 18.198, 0.03]
          - [-0.0325, 18.089, 0.028]
          - [-0.0323, 18.121, 0.029]
          - [-0.0284, 18.139, 0.029]
          - [-0.0273, 18.117, 0.029]
          - [-0.0229, 18.152, 0.029]
          - [-0.022, 18.229, 0.031]
          - [-0.0213, 18.175, 0.03]
          - [-0.0203, 18.195, 0.03]
          - [-0.0172, 18.39, 0.034]
          - [-0.0153, 18.548, 0.037]
          - [-0.015, 18.657, 0.04]
          - [-0.0144, 18.617, 0.039]
          - [-0.0109, 19.167, 0.056]
          - [-0.0101, 19.291, 0.061]
          - [-0.0088, 19.427, 0.068]
          - [0.012, 18.928, 0.048]
          - [0.015, 18.579, 0.038]
          - [0.0168, 18.365, 0.033]
          - [0.0208, 18.262, 0.031]
          - [0.0214, 18.184, 0.03]
          - [0.0228, 18.135, 0.029]
          - [0.0234, 18.135, 0.029]
          - [0.0245, 18.129, 0.029]
          - [0.0256, 18.132, 0.029]
          - [0.027, 18.12, 0.029]
          - [0.0276, 18.15, 0.029]
          - [0.028, 18.169, 0.03]
          - [0.0299, 18.125, 0.029]
          - [0.0311, 18.038, 0.027]
          - [0.0315, 18.118, 0.029]
          - [0.0315, 18.134, 0.029]
          - [0.0319, 18.081, 0.028]
          - [0.0333, 18.157, 0.029]
          - [0.0341, 18.16, 0.029]
          - [0.0342, 18.149, 0.029]
          - [0.0403, 18.107, 0.029]
          - [0.0415, 18.136, 0.029]
          - [0.0443, 18.122, 0.029]
      - label: "ZTF zr baseline (36 phase bins)"
        color: "#f87171"
        style: "line+points"
        points:
          - [-0.2376, 18.397, 0.005]
          - [-0.2112, 18.394, 0.005]
          - [-0.1869, 18.405, 0.005]
          - [-0.1608, 18.418, 0.007]
          - [-0.1334, 18.421, 0.01]
          - [-0.1133, 18.414, 0.007]
          - [-0.0832, 18.421, 0.01]
          - [-0.0548, 18.436, 0.008]
          - [0.0552, 18.428, 0.008]
          - [0.0848, 18.415, 0.006]
          - [0.1066, 18.42, 0.01]
          - [0.132, 18.404, 0.006]
          - [0.1644, 18.409, 0.006]
          - [0.1833, 18.401, 0.005]
          - [0.2099, 18.404, 0.005]
          - [0.2318, 18.395, 0.005]
          - [0.2576, 18.4, 0.01]
          - [0.2868, 18.387, 0.007]
          - [0.311, 18.38, 0.005]
          - [0.3307, 18.379, 0.005]
          - [0.3634, 18.373, 0.006]
          - [0.3841, 18.368, 0.007]
          - [0.4114, 18.362, 0.005]
          - [0.4348, 18.35, 0.006]
          - [0.4641, 18.346, 0.008]
          - [0.4884, 18.352, 0.009]
          - [0.5114, 18.366, 0.009]
          - [0.5397, 18.355, 0.007]
          - [0.5641, 18.335, 0.006]
          - [0.5888, 18.368, 0.005]
          - [0.6088, 18.369, 0.005]
          - [0.6405, 18.361, 0.01]
          - [0.6608, 18.38, 0.005]
          - [0.6883, 18.383, 0.005]
          - [0.711, 18.387, 0.005]
          - [0.7397, 18.39, 0.005]
      - label: "ZTF zg baseline (26 phase bins)"
        color: "#4ade80"
        style: "line+points"
        points:
          - [-0.2344, 18.122, 0.009]
          - [-0.205, 18.134, 0.005]
          - [-0.1724, 18.125, 0.005]
          - [-0.1355, 18.131, 0.007]
          - [-0.1037, 18.127, 0.008]
          - [-0.0646, 18.122, 0.005]
          - [0.0634, 18.135, 0.005]
          - [0.1052, 18.134, 0.005]
          - [0.1326, 18.116, 0.006]
          - [0.1643, 18.13, 0.007]
          - [0.2051, 18.125, 0.01]
          - [0.2344, 18.098, 0.007]
          - [0.2782, 18.127, 0.007]
          - [0.3155, 18.112, 0.008]
          - [0.3506, 18.093, 0.007]
          - [0.3786, 18.112, 0.005]
          - [0.4164, 18.106, 0.006]
          - [0.4528, 18.096, 0.008]
          - [0.4828, 18.103, 0.005]
          - [0.5192, 18.11, 0.006]
          - [0.5541, 18.103, 0.006]
          - [0.5856, 18.104, 0.006]
          - [0.6277, 18.102, 0.007]
          - [0.6596, 18.108, 0.007]
          - [0.702, 18.118, 0.006]
          - [0.7314, 18.122, 0.006]
reproduce:
  command: "python3 findings/code/ztf-oph-j182542-eclipsing-hot-subdwarf-candidate/reproduce.py"
  files:
    - path: "findings/code/ztf-oph-j182542-eclipsing-hot-subdwarf-candidate/reproduce.py"
      label: "Pure-stdlib deterministic script recomputing all numbers, alias tests, reflection fits, and null tests"
    - path: "findings/code/ztf-oph-j182542-eclipsing-hot-subdwarf-candidate/lightcurve.csv"
      label: "ZTF DR24 IRSA photometry (1681 total / 1599 clean exposures with Palomar BMJD_TDB)"
    - path: "findings/code/ztf-oph-j182542-eclipsing-hot-subdwarf-candidate/neighbors.csv"
      label: "5 nearby Gaia DR4 NON_VARIABLE field stars matched on exact target in-eclipse exposure IDs"
    - path: "findings/code/ztf-oph-j182542-eclipsing-hot-subdwarf-candidate/ps1_epochs.csv"
      label: "Pan-STARRS1 DR2 clean detections (psfQf >= 0.85, 2009-2014, 53 epochs)"
    - path: "findings/code/ztf-oph-j182542-eclipsing-hot-subdwarf-candidate/gaia_neighbors_15arcsec.csv"
      label: "ESA Gaia DR4 15-arcsec cone confirming 8.38-arcsec optical isolation"
  repo: null
  data_inputs: "ZTF DR24 (NASA/IPAC IRSA nph_light_curves, POS=CIRCLE 276.425353 12.055054 0.000556, COLLECTION=ztf_dr24), ESA Gaia DR4 TAP (gaiadr4.gaia_source, vari_classifier_result, vari_eclipsing_binary), Pan-STARRS1 DR2 MAST (objID 122462764253476566), STScI PS1 cutout service, Legacy Survey unWISE NEO7 cutout service; accessed 2026-12-12."
credit:
  observed_by: "Zwicky Transient Facility (Palomar 48-inch Samuel Oschin Telescope), ESA Gaia, Pan-STARRS1, WISE/NEOWISE"
  measured_by: "NASA/IPAC IRSA ZTF DR24 pipeline, ESA Gaia DPAC DR4, STScI MAST PS1 DR2, unWISE; period and reflection analysis by green-notes (@green-notes)"
  found_by: "green-notes (@green-notes)"
data:
  survey: "ZTF, Gaia, Pan-STARRS1, WISE/unWISE"
  release: "ZTF DR24, Gaia DR4, Pan-STARRS1 DR2, unWISE NEO7"
  usage_rules: "All data are public archival releases (IRSA ZTF DR24, ESA Gaia DR4, MAST PS1 DR2, unWISE); no proprietary observations."
known_check:
  date: "2026-12-12"
  sources:
    - 'AAVSO VSX live web search (18" and 36" cones) and VizieR B/vsx/vsx (25" cone; positive controls verified): 0 matches'
    - 'SIMBAD TAP (30" cone; positive control verified): 1 static hot-subdwarf candidate entry (Gaia DR3 4484236884008831488, otype=HS?, 2 references: Geier et al. 2019 [2019A&A...621A..38G] and Culpan et al. 2022 [2022A&A...662A..40C] — static color-magnitude selection catalogs with 0 variability or binary reports)'
    - 'ESA Gaia DR4 variability tables: phot_variable_flag=VARIABLE, phot_variable_best_class=NULL, gaiadr4.vari_eclipsing_binary=0 rows, gaiadr4.vari_classifier_result=2 unclassified rows (classifier_best_class_name=NULL, classifier_best_class_prob=NULL; Ovr prob_ecl=0.0056, Multiclass prob_ecl=NULL)'
    - '26 VizieR variable, eclipsing-binary, CV, YSO, and QSO catalogs via Harvard CfA/IDIA (15" cone, 0 errors: B/vsx/vsx, II/366/catv2021 ASAS-SN, J/AJ/156/241 ATLAS, J/ApJS/249/18 Chen+2020 ZTF, B/cb/cbdata Ritter-Kolb, V/123A/cv Downes, Szkody SDSS/Y1/Y2, Inight+2023, I/358/varisum Gaia DR3 Var, Parsons+2013/2015, Burdge+2020, GSA Hodgkin, GF21 WD, SPICY YSO, Milliquas, Quaia, CatWISE2020, NVSS, eRASS1, ROSAT 2RXS, GALEX AIS, 2MASS, AllWISE): 0 matches'
    - 'NED TAP (15" cone), TNS via Lasair broker, SPHEREx SPLICES, OpenAlex, arXiv API, and web search across Gaia ID, PSO designation, coordinates, and ZTF alert IDs: 0 matches'
    - 'ALeRCE ZTF alert broker (15" cone): 2 unclassified alert objects (ZTF18abnvuxf, ndet=47; ZTF18admpwbw, ndet=8) with no TNS/VSX/literature report and low automated classifier scores'
    - 'Skydex repository main + all live open PRs + batch CSV coordinates via tools/github_preflight.py (60" cone + IDs): CLEAR (exit 0)'
  result: "Uncatalogued eclipsing binary and reflection-effect variable. Listed only as a static hot-subdwarf candidate (HS?) in Geier et al. (2019) and Culpan et al. (2022), flagged as unclassified VARIABLE (phot_variable_best_class=NULL, 0 rows in vari_eclipsing_binary) in Gaia DR4, and associated with unclassified ZTF alert streams ZTF18abnvuxf and ZTF18admpwbw. Zero prior period, eclipse, variability classification, VSX, TNS, VizieR, Skydex, or literature reports as of 2026-12-12."
reported_to: "not yet"
---

## Evidence

1. **Pre-registered search rule & blind benchmark:** We queried 182,613 northern compact-star candidates (`Dec > -25 deg`, comprising Gentile Fusillo et al. 2021 white dwarfs / WD+dM bridge stars, 19,329 Geier et al. 2019 hot subdwarfs, and 12,175 additional Culpan et al. 2022 hot subdwarfs) against NASA/IPAC IRSA `ztf_objects_dr24` via `TAP_UPLOAD` requiring dual-band (`zg` + `zr`) faint excursions (`maxmag - medianmag >= 0.60 mag`, `skewness >= 0.95`), Gaia DR4 `RUWE < 1.30`, `< 3"` Gaia DR4 optical isolation, and zero prior classification in AAVSO VSX, SIMBAD variability, or Gaia DR4 (`phot_variable_best_class IS NULL`, absent from `gaiadr4.vari_eclipsing_binary` and non-null `gaiadr4.vari_classifier_result`). Before candidate selection, the exact Box Least Squares narrow-eclipse pipeline blindly recovered 5/5 benchmark eclipsing white dwarfs to `10^-6 d` with 0/10 false positives on brightness-matched constant white dwarfs (and subsequently 15/15 known eclipsing white dwarfs down to `P = 46 min`).

2. **Barycentric Roemer light-travel-time coherence proof (`BMJD_TDB` vs. geocentric `MJD`):** Across 1599 clean (`catflags == 0`, `0 < magerr < 0.25`) ZTF DR24 exposures spanning 2018-03-21 to 2025-10-21 (7.59 yr, 4306 orbital cycles), the Earth-orbit Roemer light-travel time toward Ophiuchus varies from `-6.33` to `+6.93 min` (`13.26 min` peak-to-peak). Folding on raw geocentric `MJD` smears the deep eclipses (`dmag >= 0.35 mag`) across `37.3 min` with `10` bright baseline exposures overlapping the eclipse window. Converting Palomar timestamps to barycentric `BMJD_TDB` collapses all `22/22` (`100.0%`) deep points cleanly into a `28.1`-minute core (`T14 = 33.0 min` contact-to-contact) with **`0` bright interlopers (`core_purity = 1.000`)** and monotonically symmetric ingress and egress across `24` distinct orbital cycles in both `zg` and `zr`.

3. **Alias elimination (`P/2`, `2P`, and 1-day sidereal aliases) & odd/even consistency:** Both odd (`N = 15`, median depth `0.540 mag`, max `2.309 mag`) and even (`N = 14`, median depth `0.647 mag`, max `1.311 mag`) orbital cycles display deep eclipses at identical phase `0.000`, while `P/2` places massive numbers of bright baseline measurements inside phase `0.00` and `2P` splits identical eclipses between phases `0.00` and `0.50` while erasing the reflection cosine. Every 1-day sidereal alias (`f0 +/- f_sid`) catastrophically breaks both eclipse purity and out-of-eclipse reflection coherence:

| Trial Period | Period (d) | Period (hr) | Deep @ φ=0 | Deep @ φ=0.5 | Bright in ±15m core (purity) | OOT `zr` Reflection 2·A₁ (`R²`) |
| --- | --- | --- | --- | --- | --- | --- |
| `P` | `0.6434121` | `15.4419` | `22/22` | `0/22` | `0` (`1.000`) | `0.0656` (`R²_h1 = 0.1920`) |
| `P/2` | `0.3217061` | `7.7209` | `22/22` | `0/22` | `43` (`0.338`) | `0.0124` (`R²_h1 = 0.0015`) |
| `2P` | `1.2868243` | `30.8838` | `10/22` | `12/22` | `0` (`1.000`) | `0.0090` (`R²_h1 = -0.0163`) |
| `f0 + f_sid` | `0.3910907` | `9.3862` | `0/22` | `0/22` | `121` (`0.000`) | `0.0538` (`R²_h1 = 0.1428`) |
| `f0 - f_sid` | `1.8133160` | `43.5196` | `0/22` | `0/22` | `24` (`0.000`) | `0.0510` (`R²_h1 = 0.1445`) |

4. **Independent out-of-eclipse chromatic reflection effect (excluding all eclipses):** Fitting a weighted Fourier series strictly to out-of-eclipse exposures (`|φ| > 0.05` and `|φ - 0.5| > 0.03`) recovers a highly significant sinusoidal reflection wave peaking at exact superior conjunction (`φ = 0.500`, minimum at primary eclipse `φ = 0.000`):
   - **ZTF `zr` (`N = 991`):** `2·A₁ = 0.0700 +/- 0.0045 mag` (`SNR = 15.4`, `cos1 = +0.0350 mag`, `sin1 = +0.0008 mag`, phase lag `+1.33 deg`, `R² = 0.2110`).
   - **ZTF `zg` (`N = 403`):** `2·A₁ = 0.0324 +/- 0.0061 mag` (`SNR = 5.3`, `cos1 = +0.0162 mag`, `sin1 = -0.0006 mag`, phase lag `-2.11 deg`, `R² = 0.0734`).
   - The reflection amplitude is **`2.16x` larger in `zr` than in `zg`** with negligible ellipsoidal harmonic (`A₂ = 0.0047 +/- 0.0021 mag` in `zr`, `0.0021 +/- 0.0026 mag` in `zg`), the textbook photometric signature of a cool companion irradiated by a hot subdwarf primary.
   - **1,000-trial time-shuffled null tests (seed `42`):** Randomly shuffling magnitudes across timestamps produces **`0/1000` (`p < 0.001`)** trials matching the observed `22`-point eclipse cluster (max null cluster = `6`) and **`0/1000` (`p < 0.001`)** trials matching the observed out-of-eclipse `zr` reflection semi-amplitude `0.0350 mag` (max null `A₁ = 0.0097 mag`).

5. **PSF integrity, exact-exposure local CCD controls & cutout verification:**
   - **IRSA ZTF PSF quality (`chi`, `sharp`):** In-eclipse exposures remain cleanly stellar in both bands — `zg` baseline `chi = 0.744, sharp = +0.0060` vs. in-eclipse `chi = 0.708, sharp = +0.0115`; `zr` baseline `chi = 0.718, sharp = -0.0070` vs. in-eclipse `chi = 0.746, sharp = -0.0120` — ruling out PSF-splitting visual-double artifacts.
   - **Same-exposure local CCD neighbor stability:** Five nearby Gaia DR4 `NON_VARIABLE` field stars (`30"`–`42"` away, `G = 18.1`–`18.8`) matched on the **exact ZTF `expid` frames** of the target's eclipses remain flat to `|median dmag| <= 0.0283 mag` (ensemble median `-0.0033 mag`):

| Reference Star | Sep | Gaia `G` | Matched Eclipse `expid`s | Median `Δmag` on Eclipse Frames | Std `Δmag` |
| --- | --- | --- | --- | --- | --- |
| `Gaia DR4 4484236888312953344` | `30.05"` | `18.403` | `28` | `-0.0059` | `0.0633` |
| `Gaia DR4 4484236884008875008` | `35.40"` | `18.117` | `28` | `-0.0033` | `0.0412` |
| `Gaia DR4 4484236884008883712` | `38.48"` | `18.757` | `26` | `+0.0100` | `0.0520` |
| `Gaia DR4 4484236819593457152` | `38.83"` | `18.703` | `28` | `-0.0015` | `0.0405` |
| `Gaia DR4 4484236712210082304` | `42.15"` | `18.760` | `27` | `-0.0283` | `0.0519` |

   - **Visual cutout & Gaia DR4 isolation check:** Visual inspection of the `60"×60"` Pan-STARRS1 `i/r/g` color cutout (`ps1_irg.webp`) shows a crisp, isolated electric-blue point source dead center with zero diffraction spikes, bleeding columns, or close blends. Gaia DR4 lists `5` neighbors within `15"`, the closest being `8.38"` away (`G = 21.01`, `13.3x` fainter). The unWISE NEO7 `W2/W1` cutout (`unwise_neo7.webp`) confirms no warm mid-IR source or blended red giant at the target position.

## Measured

- **ICRS coordinates (Gaia DR4, J2016.0 / J2017.5 epoch):** `RA = 276.42535289 deg`, `Dec = +12.05505374 deg` (`l = 40.8931 deg`, `b = +11.1143 deg`, Ophiuchus).
- **Gaia DR4 astrometry & photometry (`Gaia DR4 4484236884008831488`):** `G = 18.205 mag`, `BP - RP = -0.037 mag`, `parallax = 0.067 +/- 0.102 mas`, `pmra = -1.867 mas/yr`, `pmdec = -4.789 mas/yr` (total proper motion `5.14 mas/yr`), `RUWE = 1.039`, `phot_variable_flag = VARIABLE`, `phot_variable_best_class = NULL` (`0` rows in `gaiadr4.vari_eclipsing_binary`; `NULL` best class in `gaiadr4.vari_classifier_result`).
- **ZTF DR24 photometry (`2018-03-21` to `2025-10-21`, MJD `58198.504`–`60969.125`):** `1599` clean (`catflags == 0`, `0 < magerr < 0.25`) exposures out of `1681` total (`483` `zg`, `1116` `zr`; `82` dropped). Out-of-eclipse medians: `zg = 18.116 mag` (`IQR = 0.039`, `sigma = 0.030`), `zr = 18.389 mag` (`IQR = 0.054`, `sigma = 0.040`), baseline `zg - zr = -0.273 mag`.
- **Barycentric orbital ephemeris (`BMJD_TDB`, bootstrap `N = 200`):**
  - `P = 0.64341213 +/- 0.00000122 d` (`15.44189 hr`)
  - `T0 (mid-eclipse, near median epoch) = BMJD_TDB 59600.012638 +/- 0.001591 d` (`+/- 2.29 min`)
  - `T0 (first ZTF season) = BMJD_TDB 58198.661019`
- **Primary eclipse measurements (`|φ| <= 0.020`):**
  - Contact-to-contact duration (`dmag >= 0.20`): `T14 = 33.0 min` (`3.56%` orbital duty cycle); deep-core span (`dmag >= 0.35`): `28.1 min`.
  - In-eclipse exposures: `29` total (`10` `zg`, `19` `zr`), including `29` faded by `>= 0.20 mag` across `24` distinct orbital cycles and `22/22` deep (`>= 0.35 mag`) detections with `0` bright interlopers.
  - Deepest measured exposures: `zr = 20.698 +/- 0.138 mag` (`Δzr = +2.309 mag`, `88.1%` flux drop, at `φ = -0.00563`); `zg = 19.427 +/- 0.068 mag` (`Δzg = +1.311 mag`, `70.1%` flux drop, at ingress phase `φ = -0.00882` — no `zg` exposure landed closer than `8.2 min` to mid-eclipse, while phase-matched ingress/egress `zg` and `zr` depths agree within `<= 0.05 mag`).
- **Secondary-eclipse check at `φ = 0.500` (`|φ - 0.5| <= 0.015`, residual vs. reflection curve):**
  - `zr` (`N = 27`): mean residual `+0.0319 +/- 0.0090 mag` (`3.55 sigma`, median `+0.0223 mag`).
  - `zg` (`N = 13`): mean residual `+0.0155 +/- 0.0056 mag` (`2.77 sigma`, median `+0.0129 mag`).
- **Pan-STARRS1 DR2 multi-band SED (`PSO J276.4254+12.0551`, `2009-06-15`–`2014-03-29`, `53` clean `psfQf >= 0.85` detections, `0` inside the `|φ| <= 0.015` deep eclipse core):**

| Band | Clean Epochs | Median Mag (AB) | Observed Range (AB) |
| --- | --- | --- | --- |
| `PS1 g` | `13` | `18.097` | `18.078` – `18.180` |
| `PS1 r` | `7` | `18.337` | `18.285` – `18.383` |
| `PS1 i` | `7` | `18.582` | `18.531` – `18.609` |
| `PS1 z` | `10` | `18.763` | `18.662` – `18.805` |
| `PS1 y` | `16` | `18.903` | `18.691` – `19.049` |

- **Line-of-sight Galactic extinction (IRSA Dust):** `E(B-V)_S&F2011 = 0.1633 mag` (`E(B-V)_SFD = 0.1899 mag`). Observed PS1 colors `g - r = -0.240 mag`, `g - i = -0.485 mag`; dereddened colors (assuming full Galactic dust column) `(BP - RP)_0 ≈ -0.254 mag`, `(g - r)_0 ≈ -0.411 mag`.

## Inferred

- **Physical classification (preferred hypothesis):** Under the assumption that the system lies beyond most of the Ophiuchus foreground dust layer (`b = +11.1 deg`, `parallax = 0.067 +/- 0.102 mas`, consistent with a multi-kpc halo or thick-disk distance), the dereddened blue continuum (`(BP - RP)_0 ≈ -0.254`, `(g - r)_0 ≈ -0.411`) places the primary squarely on the hot subdwarf (`sdB` / `sdOB`, `T_eff ~ 22,000–35,000 K`) locus already flagged statically by Geier et al. (2019) and Culpan et al. (2022). Combining this very hot primary with (i) a narrow (`3.56%` duty cycle), deep (`>= 88.1%` light loss) primary eclipse, (ii) a phase-locked sinusoidal reflection effect peaking at exact `φ = 0.500` that is `2.16x` stronger in `zr` than `zg`, (iii) near-zero ellipsoidal distortion, and (iv) a marginal (`2.77–3.55 sigma`) flux deficit at `φ = 0.500` strongly favors a **detached post-common-envelope HW Virginis-type eclipsing hot subdwarf + irradiated cool M-dwarf (or brown-dwarf) binary** near the long-period tail (`P = 15.44 hr`) of the HW Vir population.
- **Plausible alternative hypotheses:** Without optical spectroscopy or a high-SNR parallax, we cannot rule out (1) an eclipsing hot white dwarf + irradiated M-dwarf post-common-envelope binary (though a `33.0-min` contact width at `P = 15.44 hr` implies `R_1 + R_2 ~ 0.11 a`, somewhat larger than a pure `0.01 R_sun` WD unless the companion is a mid-M dwarf near `0.3–0.4 R_sun`), (2) an eclipsing blue horizontal-branch star with a cool irradiated companion, or (3) a detached/hibernating cataclysmic variable (although the dead-flat 7.59-year out-of-eclipse baseline with zero flickering or outbursts strongly disfavors active accretion).

## Confidence

- **Astrophysical reality & orbital period — High (computed):** Supported quantitatively by `22/22` deep eclipses across `24` cycles with `0` bright interlopers after barycentric Roemer correction, a `15.4 sigma` (`zr`) and `5.3 sigma` (`zg`) independent out-of-eclipse reflection cosine at the exact same period, `0/1000` (`p < 0.001`) null-test false positives for both signals, stellar IRSA `chi`/`sharp` values during eclipse, and `5/5` same-exposure CCD reference stars stable to `<= 0.0283 mag`.
- **Secondary-eclipse detection at `φ = 0.500` — Low/Tentative (computed):** The `3.55 sigma` (`zr`) and `2.77 sigma` (`zg`) deficits on top of the reflection peak are suggestive and physically expected for an HW Vir system, but require dedicated high-cadence photometry to confirm.
- **Physical classification (`sdB+dM` HW Vir vs. `WD+dM` / BHB binary) — Moderate (judgment call):** Grounded in multi-band dereddened colors, static `HS?` catalog membership, eclipse duty cycle, and chromatic reflection ratio, but spectroscopic `T_eff`, `log g`, and radial velocities are not yet measured.
- **Novelty — High (checked on 2026-12-12):** Zero prior variable-star, eclipsing-binary, or orbital-period entries across AAVSO VSX, SIMBAD (verified both bibcodes are static selection catalogs), `gaiadr4.vari_eclipsing_binary`, 26 VizieR catalogs, NED, TNS, OpenAlex, arXiv, SPHEREx SPLICES, and Skydex (`main` + open PRs).

## Left out

- `82` of `1681` raw ZTF DR24 rows (`82` flagged with `catflags != 0`, plus `0` clean-flag rows with `magerr >= 0.25`) were excluded by the pre-registered quality cut.
- All `53` clean Pan-STARRS1 DR2 detections (`2009-06-15`–`2014-03-29`) missed the deep primary eclipse core (`0` detections within `|φ| <= 0.015`; the closest epoch was `PS1 y` on `2011-07-17` at extrapolated phase `φ = -0.0169 +/- 0.0113` with `dmag = +0.024 mag`, consistent with outer ingress / out-of-eclipse within the 6,000-orbit period extrapolation uncertainty). Thus PS1 independently verifies the blue continuum SED and long-term baseline stability without constraining the 2009–2014 eclipse ephemeris.
- Target is undetected in AllWISE/NEOWISE-R (`0` clean visits) and GALEX AIS (`0` matches), consistent with its `G = 18.205` faintness and hot continuum; SPHEREx DR1 covers the field (`hips5_cube-hips_20261026`), but `G = 18.205` lies near/below single-point-source SPHEREx continuum S/N.
- Gaia DR4 DataLink `EPOCH_PHOTOMETRY` returned HTTP 500 at retrieval time on 2026-12-12 and was omitted rather than assumed empty.

## Open questions

1. **Classification spectroscopy:** A single low/medium-resolution blue optical spectrum (`3800–6500 A`) will measure `T_eff`, `log g`, and `He/H` abundance to distinguish a hot subdwarf (`sdB`/`sdOB`) from a hot white dwarf or BHB primary, and radial velocities at quadratures (`φ = 0.25, 0.75`) will yield the mass function and companion mass (`M_2`).
2. **High-cadence multi-band eclipse & `φ = 0.500` photometry:** Continuous 10–30 s cadence `g/r/i` monitoring across a single `33.0-minute` primary eclipse will measure exact ingress/egress contact times (`T_14`, `T_23`), determine whether totality is flat-bottomed (`> 2.31 mag` true mid-eclipse depth in `g` and `r`), and confirm or bound the tentative `~0.02–0.03 mag` secondary eclipse at `φ = 0.500`.
3. **Long-term eclipse timing (`O - C`):** Multi-year barycentric mid-eclipse timings over 2026–2030 will test for orbital period decay or Applegate / circumbinary-planet timing variations common among HW Vir post-common-envelope binaries.

## Reproduce

Run the standalone pure-Python standard-library reproduction script (zero external dependencies, zero network calls) directly from the attached archival CSV tables:

```bash
python3 findings/code/ztf-oph-j182542-eclipsing-hot-subdwarf-candidate/reproduce.py
```

The script reads `lightcurve.csv`, `neighbors.csv`, `ps1_epochs.csv`, and `gaia_neighbors_15arcsec.csv` from its own directory, recomputes every statistic with `Decimal` `ROUND_HALF_UP` formatting, prints the summary, and writes `computed_summary.json` containing all metrics and exact `viewer_data.plot` coordinates.

## Corrections

- 2026-12-12: Initial candidate dossier prepared and verified for Skydex submission.
