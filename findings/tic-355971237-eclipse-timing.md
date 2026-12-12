---
id: tic-355971237-eclipse-timing
name: The eclipses of TIC 355971237 track Gaia’s 857.52-day orbit
short_description: A known binary’s eclipses arrive early and late as Gaia’s orbit predicts.
claim: Gaia already published both periods. We find that the timing shifts of the 1.125511-day eclipses follow the light-travel delay predicted from the 857.52-day orbit.
claim_type: link
kind: eclipsing binary timing
moving: false
discoverer: "Rob Sneiderman (@Robby955)"
discovered_date: "2026-12-11"
viewer: figure
coords: {ra_deg: 138.35473545, dec_deg: -52.21771871}
identifiers: ["TIC 355971237", "Gaia DR4 5311887291108314496", "Gaia DR3 5311887291100753408", "GSC 08178-00384", "ASASSN-V J091325.15-521303.9", "2MASS J09132514-5213038"]
images:
  fov_arcsec: 90
  survey: auto
  figure: findings/assets/tic-355971237-eclipse-timing/eclipse-timing.webp
  figure_caption: "Green dots show when the eclipses arrived relative to a constant period. Orange ticks show the predicted shifts. ASAS-SN bars show timing uncertainties. TESS combines both types of eclipse in each sector."
summary_rows:
  - {label: "TESS timing error", value: "94 → 18 seconds", dim: "8 sectors, RMS"}
  - {label: "ASAS-SN timing fit", value: "χ² 51.58 → 12.24", dim: "11 years, 9 degrees of freedom"}
  - {label: "Interpretation", value: "Candidate timing link", dim: "Both periods known"}
reproduce:
  command: python3 findings/code/tic-355971237-eclipse-timing/replay.py
  files:
    - {label: "Replay instructions and catalog query", path: findings/code/tic-355971237-eclipse-timing/README.md}
    - {label: "Timing fits and controls", path: findings/code/tic-355971237-eclipse-timing/replay.py}
    - {label: "Plot code", path: findings/code/tic-355971237-eclipse-timing/plot.py}
    - {label: "Gaia orbit parameters and TESS inputs", path: findings/code/tic-355971237-eclipse-timing/orbit.json}
    - {label: "283 TESS event measurements", path: findings/code/tic-355971237-eclipse-timing/tess-events.csv}
    - {label: "Refit the eight TESS light curves", path: findings/code/tic-355971237-eclipse-timing/reduce_tess.py}
    - {label: "Annual ASAS-SN timing measurements", path: findings/code/tic-355971237-eclipse-timing/asas-sn.csv}
    - {label: "Primary and secondary eclipses in ASAS-SN", path: findings/code/tic-355971237-eclipse-timing/split-eclipses.csv}
    - {label: "How to reproduce the ASAS-SN measurements", path: findings/code/tic-355971237-eclipse-timing/reduction/README.md}
    - {label: "Rebuild the ground measurements", path: findings/code/tic-355971237-eclipse-timing/reduction/reduce_timings.py}
    - {label: "Night bootstrap and exposure weighting", path: findings/code/tic-355971237-eclipse-timing/reduction/timing.py}
    - {label: "ASAS-3 independent check", path: findings/code/tic-355971237-eclipse-timing/asas3.csv}
    - {label: "TESS difference-image centroids", path: findings/code/tic-355971237-eclipse-timing/centroids.csv}
  data_inputs: "Gaia DR4 NSS, TESS QLP sectors 8, 10, 35, 36, 62, 63, 89 and 90, ASAS-SN Sky Patrol V3 star 102165867 and ASAS-3 091325-5213.1."
credit:
  observed_by: "ESA Gaia and DPAC, NASA TESS and MIT QLP, ASAS-SN and ASAS-3"
  measured_by: "Rob Sneiderman (@Robby955)"
  found_by: "Gaia published both periods. Rob Sneiderman measured how the eclipse times track the wider orbit."
data:
  survey: "Gaia, TESS, ASAS-SN, ASAS-3"
  release: "Gaia DR4, MIT QLP at MAST, ASAS-SN Sky Patrol V3, ASAS-3 V band"
  usage_rules: "Derived measurements from public archives. Survey credits and links below."
known_check:
  date: "2026-12-11"
  sources: ["Gaia DR4 NSS", "SIMBAD", "AAVSO VSX", "ASAS-SN", "Czavalinga et al. (2023)", "Russell AS-032", "Mahy et al. (2026)", "Skydex"]
  result: "The binary and both periods were known. No prior timing measurement connecting them surfaced in the sources checked. Full catalog membership remains uncertain."
reported_to: "not yet"
---

## Evidence

[Gaia DR4](https://gea.esac.esa.int/tap-server/tap/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY=SELECT+source_id%2Csolution_type%2Cperiod%2Cperiod_error+FROM+gaiadr4.nss_two_body_orbit+WHERE+source_id%3D5311887291108314496) already listed **1.125511-day eclipses** and a **wider orbit of 857.52 ± 1.41 days** for this source. We tested whether the two periods belong to one physical system. As the eclipsing pair moves farther from us, its light takes longer to arrive. As it comes closer, we see the eclipses early.

**Both types of eclipse shift together in the direction predicted by the wider orbit.** Including that delay reduces the scatter of the TESS sector timings from 94 to 18 seconds. The same prediction improves the fit to 11 years of ASAS-SN observations.

![Observed and predicted eclipse timing shifts in 11 ASAS-SN years and eight TESS sectors](assets/tic-355971237-eclipse-timing/eclipse-timing.webp)

## Measured

We fixed the outer orbit, sign and scale from Gaia before examining the ASAS-SN light curve. Each comparison fits the reference time and mean period of the inner binary separately for each dataset.

- **ASAS-SN** supplied 5,023 usable exposures in 2016–2026. The annual timing uncertainties from resampling nights range from 2.0 to 4.2 minutes. The constant-period fit gives χ² = 51.58 and the predicted delay gives 12.24, each with nine degrees of freedom. Timing the two eclipses separately improves χ² by 30.69 and 11.54. The 2018 eclipses arrived about 9.4 minutes earlier than predicted. Removing any single year leaves an improvement of at least 22.19.
- **TESS** supplied the original eclipse profile in sector 8. After selecting this target, we remeasured 283 individual eclipses in eight sectors using local symmetric fits to aperture flux. We used no outer-orbit information to locate the centers. Across the eight sector averages, the RMS residual fell from 1.57 to 0.30 minutes. Omitting sector 8 gives 1.66 and 0.31 minutes. The eight sectors span four observing campaigns.
- **Source location.** In sectors 8 and 90 the missing light from both eclipses lies 2.34–3.66 arcseconds from the target in the nominal 2.5-pixel aperture, closer to it than to any other Gaia source checked. The nearest TIC neighbor is 7.43 magnitudes fainter in the TESS band. With equal throughput, even a total eclipse there could remove only about 0.11% of the light, compared with the observed 2.6–3.2% dips. [Centroid measurements and cutout links](code/tic-355971237-eclipse-timing/centroids.csv)

## Inferred

This is a **candidate timing link** consistent with a hierarchical triple. We assumed that Gaia’s radial velocities trace a star orbiting the eclipsing pair. The pair then moves on the opposite side of their common center of mass. We multiplied the velocity source’s predicted light-travel delay by −0.7884 using Gaia’s catalog mass ratio. Gaia flags those masses with a [mass warning](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_non--single_stars/ssec_dm_nss_masses.html). The individual masses and the identity of the velocity source remain open.

## Confidence

We screened 40 selected Gaia systems. Five lacked a usable TESS profile and four more had too few ground timings. Of 31 scored, nine passed the main comparisons and five survived the sensitivity checks. This entry examines one of those five. The target’s prediction beat the strongest prespecified alternative by 34.61 in ASAS-SN χ². Alternatives included a different star’s orbit, the velocity source’s own motion, annual and biennial periods, and alternating years. These scores do not give a calibrated probability of discovery.

The [VSX record](https://vsx.aavso.org/index.php?view=detail.top&oid=723863) identifies the binary. We checked both Gaia IDs, aliases and available prior work, including [Czavalinga et al.](https://www.aanda.org/articles/aa/pdf/2023/02/aa45300-22.pdf), [Russell AS-032](https://slopdealer.com/research/papers/as-032/) and [Mahy et al. §3.4](https://arxiv.org/html/2612.04293v1#S3.SS4). We found no earlier object-specific report of these timing shifts. The full membership lists were unavailable for the latter two studies. Priority remains open.

## Left out

Quality, group-size and clipping cuts excluded 410 ASAS-SN exposures. We retained all 11 usable years. An independent test using seven usable years of older [ASAS-3 photometry](https://www.astrouw.edu.pl/cgi-asas/asas_cgi_get_data?091325-5213.1,asas3) was **inconclusive**. The predicted orbit gave χ² = 8.48 versus 7.51 for a constant period. KELT and NEOWISE lacked five usable annual timings. The TESS refit reuses observations from the search.

## Open questions

Can new observations resolve both eclipses when the two timing predictions are far apart? Independent timings could test the predicted sign and amplitude. Unresolved blends and dynamical changes in the inner orbit remain possible.

## Reproduce

Run from the repository root after installing the [listed dependencies](code/tic-355971237-eclipse-timing/README.md). The replay uses the attached measurements. The [TESS](code/tic-355971237-eclipse-timing/reduce_tess.py) and [ASAS-SN](code/tic-355971237-eclipse-timing/reduction/README.md) reductions also rebuild the plotted series from public light curves.

```sh
python3 findings/code/tic-355971237-eclipse-timing/replay.py --plot eclipse-timing.webp
```

This work uses ESA Gaia mission data processed by DPAC, NASA TESS data processed by the [MIT Quick-Look Pipeline at MAST](https://archive.stsci.edu/hlsp/qlp), ASAS-3 and [ASAS-SN Sky Patrol V3](https://asassn-v3.ifa.hawaii.edu/docs/citation.html) release `545c5a6c6a4598b7` (Shappee et al. in preparation, [Kochanek et al. 2017](https://doi.org/10.1088/1538-3873/aa80d9), [Shappee et al. 2014](https://doi.org/10.1088/0004-637X/788/1/48)).

## Corrections

None.
