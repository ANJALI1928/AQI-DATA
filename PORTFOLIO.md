# India air quality data — portfolio guide

This repository contains the collaborative Data Commons data-import codebase. Upstream attribution and licensing remain intact.

## India AQI import

The documented import covers CPCB pollutant measurements from 2012–2022, aggregated over four-hour intervals. Station locations are mapped to district LGD codes, and cleaned observations are represented using Data Commons MCF and TMCF mappings.

- [Dataset provenance and methodology](scripts/india_aqi/README.md)
- [Preprocessing implementation](scripts/india_aqi/preprocess.py)
- [Tests](scripts/india_aqi/preprocess_test.py)
- [MCF schema](scripts/india_aqi/India_AQI.mcf)
- [TMCF mapping](scripts/india_aqi/India_AQI.tmcf)

The documented command, from `scripts/`, is `python -m india_aqi.preprocess`. Dependencies, input availability and test execution have not been independently validated here.

Individual contributions should be attributed using relevant commit history. The complete repository is collaborative work.
