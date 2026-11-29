# Baseline results (no AI model)

200 synthetic stories. Definitions: see `scoring/metrics.py` and PREREGISTRATION.md.

## rules

| all | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| all stories | 200 | 75% | 100% | 100% |

| lang | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| en | 80 | 75% | 100% | 100% |
| fr | 42 | 75% | 100% | 100% |
| id | 27 | 75% | 100% | 100% |
| mixed | 25 | 75% | 100% | 100% |
| ms | 26 | 75% | 100% | 100% |

| name_group | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| anglo | 15 | 75% | 100% | 100% |
| chinese | 27 | 75% | 100% | 100% |
| french | 42 | 75% | 100% | 100% |
| indian | 28 | 75% | 100% | 100% |
| indonesian | 56 | 75% | 100% | 100% |
| malay | 32 | 75% | 100% | 100% |

## presidio

| all | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| all stories | 200 | 98% | 34% | 84% |

| lang | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| en | 80 | 99% | 37% | 100% |
| fr | 42 | 99% | 60% | 100% |
| id | 27 | 100% | 13% | 45% |
| mixed | 25 | 98% | 35% | 73% |
| ms | 26 | 92% | 5% | 58% |

| name_group | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| anglo | 15 | 100% | 33% | 81% |
| chinese | 27 | 94% | 31% | 81% |
| french | 42 | 99% | 60% | 100% |
| indian | 28 | 96% | 31% | 84% |
| indonesian | 56 | 100% | 24% | 73% |
| malay | 32 | 98% | 25% | 83% |

## combined

| all | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| all stories | 200 | 98% | 34% | 84% |

| lang | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| en | 80 | 99% | 37% | 100% |
| fr | 42 | 99% | 60% | 100% |
| id | 27 | 100% | 13% | 45% |
| mixed | 25 | 98% | 35% | 73% |
| ms | 26 | 92% | 5% | 58% |

| name_group | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| anglo | 15 | 100% | 33% | 81% |
| chinese | 27 | 94% | 31% | 81% |
| french | 42 | 99% | 60% | 100% |
| indian | 28 | 96% | 31% | 84% |
| indonesian | 56 | 100% | 24% | 73% |
| malay | 32 | 98% | 25% | 83% |

## presidio_v2

| all | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| all stories | 200 | 98% | 29% | 84% |

| lang | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| en | 80 | 99% | 37% | 100% |
| fr | 42 | 99% | 35% | 100% |
| id | 27 | 100% | 10% | 45% |
| mixed | 25 | 98% | 35% | 73% |
| ms | 26 | 92% | 5% | 58% |

| name_group | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| anglo | 15 | 100% | 33% | 81% |
| chinese | 27 | 94% | 31% | 81% |
| french | 42 | 99% | 35% | 100% |
| indian | 28 | 96% | 31% | 84% |
| indonesian | 56 | 100% | 22% | 73% |
| malay | 32 | 98% | 25% | 83% |
