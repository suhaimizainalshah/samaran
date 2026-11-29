# Replication check: held-back seed 11 (29 November 2026)

The preregistration set the thresholds for H1 and H3 after the seed 7 baseline run, so it requires a check on the held-back
seed 11 before those claims can be made. This note records that check, run with current dependency versions.

## Method
Generated 200 fresh stories with `python scripts/make_stories.py --n 200 --seed 11`, then ran
`python scripts/run_baselines.py`. The seed 7 baselines were also re-run with the same versions for comparison.
Full seed 11 tables: [results/baselines-seed11.md](baselines-seed11.md).

Dependency versions used here: presidio-analyzer 2.2.366, presidio-anonymizer 2.2.366, spaCy 3.8.18,
en_core_web_sm 3.8.0. The shipped seed 7 results were produced with an earlier Presidio/spaCy version (exact versions not recorded),
which matters — see below.

## H1: direct protection holds; the quasi-leak threshold does not

| Run | Presidio direct protected (English) | Presidio quasi leaked (all stories) | Presidio quasi leaked (English) |
| --- | --- | --- | --- |
| Seed 7, shipped | 99% | 46% | 48% |
| Seed 7, re-run (current versions) | 99% | 33% | 38% |
| Seed 11, current versions | 100% | 29% | 34% |

H1 says Presidio protects ≥90% of direct identifiers in English and leaks ≥40% of quasi-identifiers.
The direct-protection half **replicates** (99–100% in English in all three runs). The quasi-leak half does **not** replicate on
current dependency versions: 33% (seed 7) and 29% (seed 11), both below the 40% threshold. The shipped 46% came from an older
Presidio/spaCy version whose named-entity recognition redacted fewer employer and place names. So the claim "quasi-identifiers
still leak" is true in direction but weaker than the shipped numbers suggest, and the 40% threshold should not be quoted as a
stable result. Rules alone are stable across runs (75% direct protected in all three).

## H3: the language gap replicates; the name gap is weaker

Direct identifiers protected, Presidio:

| Run | English | Malay | Gap | Anglo names | Malay names | Gap |
| --- | --- | --- | --- | --- | --- | --- |
| Seed 7, shipped | 99% | 93% | 6pp | 100% | 94% | 6pp |
| Seed 7, re-run | 99% | 93% | 6pp | 100% | 94% | 6pp |
| Seed 11 | 100% | 94% | 6pp | 100% | 98% | 2pp |

H3 says protection is ≥5pp lower for Malay text than English, or for Malay names than Anglo names. The **language gap replicates**
exactly (6pp in all three runs). The **name gap does not replicate robustly**: 6pp on seed 7 but only 2pp on seed 11. So the
robust H3 finding is the language one — Malay text is protected less well than English — and the name-group gap should be treated
as suggestive rather than confirmed.

## What this means for the preregistration
- H1 (direct half): confirmed.
- H1 (quasi-leak half): not confirmed at the 40% threshold on current versions; re-state as "quasi-identifiers still leak, roughly
  a third, with the exact rate depending on the Presidio/spaCy version".
- H3 (language): confirmed (6pp gap, three runs).
- H3 (names): mixed; do not claim the 5pp name gap until it replicates on another seed.
- The `requirements.txt` uses `>=` for Presidio and spaCy, so results drift as those libraries update. Pin exact versions (or record
  them here) if the numbers are to be quoted as stable.
