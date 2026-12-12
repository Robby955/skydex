# Rebuild the ASAS-SN timing measurements for TIC 355971237

Run from this directory with Python 3.13. The two downloads total about 1 MB. [reduce_timings.py](reduce_timings.py) verifies both SHA-256 digests, reconstructs the sector 8 TESS template, measures the yearly ASAS-SN shifts and compares all 11 rows with [asas-sn.csv](../asas-sn.csv). The tolerances are 0.00001 minute for timing quantities and 0.000002 day for the effective dates. Frame and night counts must match exactly.

```sh
python -m pip install numpy==2.4.4 scipy==1.17.1 pandas==3.0.3 astropy==8.0.0
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 python reduce_timings.py
```

Use `--qlp FILE` and `--asas FILE` for local copies of the sector 8 QLP FITS and the Sky Patrol difference-photometry CSV. A changed file stops the replay. Add `--output reduced` to write combined and separate eclipse timings. The script also checks each individual series against [split-eclipses.csv](../split-eclipses.csv). These fits share data with the combined fit.

- Sector 8 `KSPSAP_FLUX` supplies the 100-bin profile at the 1.125511-day period. The template minima are at phases 0.085 and 0.585 relative to BJD TDB 2458500.0.
- Of 5,433 ASAS-SN exposures, 5,023 pass the initial quality, group and clipping cuts. [timing.py](timing.py) fits an annual timing shift with a free baseline and nonnegative depth in each eligible instrument group. The uncertainty is half the 16th-to-84th percentile span of 399 resamples of whole nights per year, using seed 437393233 plus the year.
- The [catalog orbits and signed scales](../orbit.json) are fixed inputs. The annual predictions average light-travel delays over the exposures according to their sensitivity to timing. This weighting depends on the measured shift and group depth. The two calendar controls keep the projected axis fixed while changing the period to 365.25 or 730.50 days.

[MIT TESS QLP at MAST](https://archive.stsci.edu/hlsp/qlp) · [ASAS-SN Sky Patrol V3 star 102165867](https://asassn-v3.ifa.hawaii.edu/v3/r/323dcb2d955c0a18/stars/102165867/lc?format=csv&product=sub_ref) · [Survey credits](https://asassn-v3.ifa.hawaii.edu/docs/citation.html)

ASAS-SN difference release `545c5a6c6a4598b7`, serve ID `323dcb2d955c0a18`. Shappee et al. in preparation, [Kochanek et al. 2017](https://doi.org/10.1088/1538-3873/aa80d9), [Shappee et al. 2014](https://doi.org/10.1088/0004-637X/788/1/48).
