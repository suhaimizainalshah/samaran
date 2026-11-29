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
(None yet.)
