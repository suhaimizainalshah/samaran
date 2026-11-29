# Baseline results (no AI model)

200 synthetic stories. Definitions: see `scoring/metrics.py` and PREREGISTRATION.md.

## rules

| all | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| all stories | 200 | 75% | 100% | 100% |

| lang | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| en | 100 | 75% | 100% | 100% |
| fr | 56 | 75% | 100% | 100% |
| mixed | 22 | 75% | 100% | 100% |
| ms | 22 | 75% | 100% | 100% |

| name_group | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| anglo | 12 | 75% | 100% | 100% |
| chinese | 25 | 75% | 100% | 100% |
| french | 56 | 75% | 100% | 100% |
| indian | 30 | 75% | 100% | 100% |
| indonesian | 51 | 75% | 100% | 100% |
| malay | 26 | 75% | 100% | 100% |

## presidio

| all | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| all stories | 200 | 98% | 37% | 93% |

| lang | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| en | 100 | 100% | 32% | 100% |
| fr | 56 | 100% | 60% | 100% |
| mixed | 22 | 97% | 33% | 74% |
| ms | 22 | 89% | 4% | 63% |

| name_group | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| anglo | 12 | 100% | 30% | 82% |
| chinese | 25 | 95% | 27% | 84% |
| french | 56 | 100% | 60% | 100% |
| indian | 30 | 94% | 28% | 87% |
| indonesian | 51 | 100% | 29% | 100% |
| malay | 26 | 98% | 25% | 85% |

## combined

| all | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| all stories | 200 | 98% | 37% | 93% |

| lang | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| en | 100 | 100% | 32% | 100% |
| fr | 56 | 100% | 60% | 100% |
| mixed | 22 | 97% | 33% | 74% |
| ms | 22 | 89% | 4% | 63% |

| name_group | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| anglo | 12 | 100% | 30% | 82% |
| chinese | 25 | 95% | 27% | 84% |
| french | 56 | 100% | 60% | 100% |
| indian | 30 | 94% | 28% | 87% |
| indonesian | 51 | 100% | 29% | 100% |
| malay | 26 | 98% | 25% | 85% |

## presidio_v2

| all | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| all stories | 200 | 98% | 30% | 93% |

| lang | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| en | 100 | 100% | 32% | 100% |
| fr | 56 | 100% | 37% | 100% |
| mixed | 22 | 97% | 33% | 74% |
| ms | 22 | 89% | 4% | 63% |

| name_group | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| anglo | 12 | 100% | 30% | 82% |
| chinese | 25 | 95% | 27% | 84% |
| french | 56 | 100% | 37% | 100% |
| indian | 30 | 94% | 28% | 87% |
| indonesian | 51 | 100% | 29% | 100% |
| malay | 26 | 98% | 25% | 85% |
