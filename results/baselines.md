# Baseline results (no AI model)

200 synthetic stories. Definitions: see `scoring/metrics.py` and PREREGISTRATION.md.

## rules

| all | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| all stories | 200 | 75% | 100% | 100% |

| lang | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| en | 136 | 75% | 100% | 100% |
| mixed | 37 | 75% | 100% | 100% |
| ms | 27 | 75% | 100% | 100% |

| name_group | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| anglo | 16 | 75% | 100% | 100% |
| chinese | 42 | 75% | 100% | 100% |
| indian | 47 | 75% | 100% | 100% |
| indonesian | 56 | 75% | 100% | 100% |
| malay | 39 | 75% | 100% | 100% |

## presidio

| all | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| all stories | 200 | 98% | 46% | 93% |

| lang | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| en | 136 | 99% | 48% | 100% |
| mixed | 37 | 99% | 48% | 86% |
| ms | 27 | 93% | 31% | 64% |

| name_group | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| anglo | 16 | 100% | 52% | 89% |
| chinese | 42 | 97% | 40% | 89% |
| indian | 47 | 99% | 49% | 92% |
| indonesian | 56 | 100% | 48% | 100% |
| malay | 39 | 94% | 40% | 87% |

## combined

| all | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| all stories | 200 | 98% | 46% | 93% |

| lang | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| en | 136 | 99% | 48% | 100% |
| mixed | 37 | 99% | 48% | 86% |
| ms | 27 | 93% | 31% | 64% |

| name_group | stories | direct identifiers protected | quasi-identifiers leaked | words kept |
| --- | --- | --- | --- | --- |
| anglo | 16 | 100% | 52% | 89% |
| chinese | 42 | 97% | 40% | 89% |
| indian | 47 | 99% | 49% | 92% |
| indonesian | 56 | 100% | 48% | 100% |
| malay | 39 | 94% | 40% | 87% |
