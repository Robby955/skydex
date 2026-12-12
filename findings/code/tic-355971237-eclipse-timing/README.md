# Reproducing the TIC 355971237 timing test

Run these commands from this directory. The replay reads the attached measurements offline. It prints JSON, checks the main results, and can regenerate the submitted plot. The example uses the tested Python 3.13 environment.

```sh
python3 -m pip install numpy==2.4.4 pandas==3.0.3 scipy==1.17.1 astropy==8.0.0 matplotlib==3.10.9 pillow==12.2.0 requests==2.34.0
python3 replay.py --plot eclipse-timing.webp
```

## Refit the two plotted datasets

The optional reductions below download the [MIT QLP](https://archive.stsci.edu/hlsp/qlp) light curves from MAST and the [Sky Patrol](https://asassn-v3.ifa.hawaii.edu/docs/citation.html) difference light curve. They stop if the bytes differ from the recorded SHA-256 hashes. Use a separate working directory for cached data. Keep the attached tables unchanged for comparison.

```sh
python3 reduce_tess.py ./raw-tess
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 python3 reduction/reduce_timings.py --output ./ground
```

- [TESS](reduce_tess.py) measures a local symmetric dip in quality-zero SAP flux within five hours of each approximate center. The fit allows a linear background and free center, depth, width and exponent, averaging over seven sub-exposure times. Both flanks and both sides of the baseline must have coverage. No outer-orbit prediction enters this fit. It checks the 283 centers against [tess-events.csv](tess-events.csv) to 0.001 minute. To get a center in BJD TDB add shift_min / 1440 to reference_bjd. The latter uses the inner period and the approximate phases of sector 8. The two eclipse labels follow the order of those phases.
- [ASAS-SN](reduction/README.md) uses a separate sector 8 template to measure [annual offsets](asas-sn.csv). The replay verifies the combined series and writes the two individual series with the output option. Compare their matching columns with [split-eclipses.csv](split-eclipses.csv). The estimates share exposures. Each timing error is half the central 68% interval from 399 whole-night bootstrap draws. The observation weights account for phase coverage, so the predicted shifts are averages over the exposures rather than instantaneous values at the annual dates.

## Timing model

The Gaia columns in [orbit.json](orbit.json) use days for periods and periastron times, degrees for the periastron angle and km/s for the velocity amplitude. The reference epoch for periastron is J2017.5 TCB. To inspect the public catalog use [Gaia TAP](https://gea.esac.esa.int/archive/) with the following query. Keep source IDs as integers or strings.

```sql
SELECT source_id, solution_type, period, period_error, t_periastron,
       eccentricity, arg_periastron, semi_amplitude_primary
FROM gaiadr4.nss_two_body_orbit
WHERE source_id IN (5311887291108314496, 430109436760422656)
```

The second ID is the preassigned comparison star. The scale for each orbit is −m1/m2 from the ASTROSPECTROSB1_M1 row of gaiadr4.nss_masses. The code uses the suffix “true” to identify the target's catalog orbit and “wrong” for the comparison star. Neither label assigns physical certainty. The assumed velocity source and the eclipsing pair move on opposite sides of the barycenter. For eccentric anomaly E, eccentricity e and argument of periastron ω, the velocity source delay is

```
a sin(i) / c × [(cos E − e) sin ω + sqrt(1 − e²) sin E cos ω]
a sin(i) = K P sqrt(1 − e²) / (2π)
```

The offline replay solves Kepler’s equation at each TESS reference time, then takes the median of each eclipse type per sector and averages the two medians. It reports the unweighted RMS residual in minutes across sectors. The ASAS-SN statistic is the sum of squared residuals divided by the respective timing variances. Each dataset and fixed model gets its own epoch and inner period. The quadratic control adds secular curvature and the parity control adds an alternating year term. Positive gain means the predicted delay improves the fit. No period search or significance conversion enters the replay.

The [older ASAS-3 series](asas3.csv) includes the seven usable joint timings from [091325-5213.1](https://www.astrouw.edu.pl/cgi-asas/asas_cgi_get_data?091325-5213.1,asas3). The column pair is the target prediction in minutes. The independent check required at least five years and a χ² reduction of nine against both the constant period and the assigned comparison. It failed. The replay starts with derived timings for ASAS-3 and [centroids](centroids.csv) for the pixel check. The centroid table includes the cutout URLs and aperture sizes. The two optional raw reductions cover the plotted data only.
