# Baseline results (no AI model)

200 synthetic stories. Definitions: see `scoring/metrics.py` and PREREGISTRATION.md.

## rules

| all | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| all stories | 200 | 75% | 100% | 100% |

| lang | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| en | 105 | 75% | 100% | 100% |
| fr | 50 | 75% | 100% | 100% |
| mixed | 25 | 75% | 100% | 100% |
| ms | 20 | 75% | 100% | 100% |

| name_group | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| anglo | 14 | 75% | 100% | 100% |
| chinese | 30 | 75% | 100% | 100% |
| french | 50 | 75% | 100% | 100% |
| indian | 31 | 75% | 100% | 100% |
| indonesian | 42 | 74% | 100% | 100% |
| malay | 33 | 75% | 100% | 100% |

## presidio

| all | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| all stories | 200 | 98% | 38% | 93% |

| lang | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| en | 105 | 98% | 34% | 100% |
| fr | 50 | 98% | 60% | 100% |
| mixed | 25 | 97% | 36% | 74% |
| ms | 20 | 96% | 9% | 61% |

| name_group | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| anglo | 14 | 100% | 29% | 85% |
| chinese | 30 | 95% | 34% | 85% |
| french | 50 | 98% | 60% | 100% |
| indian | 31 | 98% | 27% | 89% |
| indonesian | 42 | 100% | 33% | 100% |
| malay | 33 | 96% | 31% | 86% |

## combined

| all | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| all stories | 200 | 98% | 38% | 93% |

| lang | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| en | 105 | 98% | 34% | 100% |
| fr | 50 | 98% | 60% | 100% |
| mixed | 25 | 97% | 36% | 74% |
| ms | 20 | 96% | 9% | 61% |

| name_group | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| anglo | 14 | 100% | 29% | 85% |
| chinese | 30 | 95% | 34% | 85% |
| french | 50 | 98% | 60% | 100% |
| indian | 31 | 98% | 27% | 89% |
| indonesian | 42 | 100% | 33% | 100% |
| malay | 33 | 96% | 31% | 86% |

## presidio_v2

| all | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| all stories | 200 | 98% | 33% | 93% |

| lang | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| en | 105 | 98% | 34% | 100% |
| fr | 50 | 98% | 38% | 100% |
| mixed | 25 | 97% | 36% | 74% |
| ms | 20 | 96% | 9% | 61% |

| name_group | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| anglo | 14 | 100% | 29% | 85% |
| chinese | 30 | 95% | 34% | 85% |
| french | 50 | 98% | 38% | 100% |
| indian | 31 | 98% | 27% | 89% |
| indonesian | 42 | 100% | 33% | 100% |
| malay | 33 | 96% | 31% | 86% |
