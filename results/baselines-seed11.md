# Baseline results (no AI model)

200 synthetic stories. Definitions: see `scoring/metrics.py` and PREREGISTRATION.md.

## rules

| all | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| all stories | 200 | 75% | 100% | 100% |

| lang | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| en | 125 | 75% | 100% | 100% |
| mixed | 33 | 75% | 100% | 100% |
| ms | 42 | 75% | 100% | 100% |

| name_group | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| anglo | 19 | 75% | 100% | 100% |
| chinese | 42 | 75% | 100% | 100% |
| indian | 40 | 75% | 100% | 100% |
| indonesian | 56 | 75% | 100% | 100% |
| malay | 43 | 75% | 100% | 100% |

## presidio

| all | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| all stories | 200 | 98% | 29% | 87% |

| lang | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| en | 125 | 100% | 34% | 100% |
| mixed | 33 | 98% | 35% | 74% |
| ms | 42 | 94% | 10% | 59% |

| name_group | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| anglo | 19 | 100% | 29% | 81% |
| chinese | 42 | 98% | 25% | 80% |
| indian | 40 | 96% | 32% | 83% |
| indonesian | 56 | 100% | 30% | 100% |
| malay | 43 | 98% | 29% | 83% |

## combined

| all | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| all stories | 200 | 98% | 29% | 87% |

| lang | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| en | 125 | 100% | 34% | 100% |
| mixed | 33 | 98% | 35% | 74% |
| ms | 42 | 94% | 10% | 59% |

| name_group | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| anglo | 19 | 100% | 29% | 81% |
| chinese | 42 | 98% | 25% | 80% |
| indian | 40 | 96% | 32% | 83% |
| indonesian | 56 | 100% | 30% | 100% |
| malay | 43 | 98% | 29% | 83% |
