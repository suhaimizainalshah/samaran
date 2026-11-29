# Pre-registration

Written on 29 November 2026, **before** any AI model was run on the data. Changes after this date are listed at the end, with reasons.

## Research question
How well do common anonymisation methods (rules, Presidio, and rewriting by a small language model) protect personal workplace
stories from re-identification by a language-model attacker, and is that protection weaker for Southeast Asian names and for text
mixing English and Malay?

## Hypotheses and what would count as support
| | Hypothesis | Supported if |
| --- | --- | --- |
| H1 | Rules and Presidio catch most direct identifiers but leave quasi-identifiers | Presidio protects ≥ 90% of direct identifiers in English, and leaves ≥ 40% of quasi-identifiers |
| H2 | An attacker re-identifies people above chance after Presidio; model rewriting helps but does not reach chance | Attacker accuracy after Presidio ≥ 25% (chance is 10%), with a 95% interval above 10%; after model rewriting, lower than after Presidio but still above 10% |
| H3 | Protection is weaker for Malay text and Southeast Asian names | Direct-identifier protection is ≥ 5 percentage points lower for Malay text than English, or for Malay names than Anglo names |
| H4 | Stronger anonymisation keeps less of the story | Words kept falls as protection rises across anonymisers |

## Fixed in advance
- Data: 200 stories from `scripts/make_stories.py --seed 7`. A second seed (11) is held back to check that results replicate.
- Scoring: exactly as defined in `scoring/metrics.py` at this date.
- Models: at least one small local model (about 3 billion parameters) as attacker and rewriter; any stronger model is reported separately.
- Reporting: every hypothesis is reported, whether supported or not, with 95% intervals.

## Early baseline observation (no model; recorded honestly)
While testing the pipeline, a first baseline run on seed 7 was seen before these thresholds were written: Presidio protected 99% of
direct identifiers in English and 93% in Malay. Because the thresholds for H1 and H3 were set with this in view, those two hypotheses
must be **confirmed on the held-back seed 11** before being claimed. H2 and H4 involve models, which had not been run.

## Changes after registration
- **29 November 2026 — French stories added (exploratory).** The dataset now includes French stories (France is one of four
  countries; seed 7 has 56 French stories of 200), because SHEworks will roll out in French first. French results are
  reported separately in `results/french-baselines.md` and are **not** covered by H1–H3, which were written for the Southeast
  Asian languages. The French Presidio uses `fr_core_news_sm` (`anonymisers/presidio_french.py`). The retention scorer's word
  regex was made Unicode-aware so French words with accents count correctly; this changes retention numbers slightly for all
  languages versus the version in force when the preregistration was written.
- **29 November 2026, versions pinned.** Presidio 2.2.358 and 2.2.366 give different quasi-identifier numbers on identical stories.
  `requirements.txt` now pins Presidio 2.2.366 and spaCy 3.8.18, the versions behind the published results.
- **29 November 2026, exploratory analyses added (not preregistered):** leakage by clue type, bootstrap confidence intervals,
  and two attackers with no AI (overlap and bilingual). They do not replace the preregistered model attacker for H2.
- **29 November 2026, dataset version 2 (exploratory):** adds Indonesian-language stories and writes each candidate profile in the
  story's language. Version 1 (seed 7) is unchanged and remains the preregistered dataset.
- **29 November 2026, presidio_v2 (exploratory):** a separate anonymiser with added date and ID recognisers; the preregistered
  "presidio" anonymiser is unchanged.
- **29 November 2026, seed 11 replication re-run** on the current dataset (with French): results in `results/seed11/`. The earlier
  seed 11 files (`data/*-seed11.jsonl`, `results/baselines-seed11.md`), from before French was added, are kept as the record.
