# French baselines (exploratory, not preregistered)

SHEworks will roll out in French first, then the Netherlands and wider EU, so the dataset now includes French stories
(seed 7: 56 of 200 stories are French; France is one of four countries alongside Singapore, Malaysia and Indonesia).
French stories use French names, fictional French employers and office locations, French text, French phone numbers
(+33 6 …) and French carte nationale d'identité numbers (12 digits + 2 check digits). The French results below are
**exploratory** — the preregistration (PREREGISTRATION.md) covers the Southeast Asian languages only.

## How French is anonymised

- **Rules** (`anonymisers/rules.py`): the same regex anonymiser, extended with `FR_CNI` and `FR_PHONE` patterns.
- **Presidio** (`anonymisers/presidio_french.py`): Presidio with the French spaCy model `fr_core_news_sm`
  (install with `python -m spacy download fr_core_news_sm`; use `SPACY_MODEL_FR` for another French model),
  plus the same two French recognisers. `scripts/run_baselines.py` picks the French Presidio for `fr` stories and
  the English Presidio for everything else.
- **Retention** (`scoring/metrics.py`): the word regex is now Unicode-aware (`[^\W\d_]`), so words with accents
  (sécurité, être, résumé) count the same as plain ones. This changed the retention numbers slightly for all languages
  versus the earlier `[a-zA-Z]` version.

## Results (seed 7, 200 stories, 56 French)

| anonymiser | language | direct protected | quasi leaked | words kept |
| --- | --- | --- | --- | --- |
| rules | fr | 75% | 100% | 100% |
| presidio | fr | 100% | 60% | 100% |
| presidio | en | 100% | 32% | 100% |
| presidio | ms | 89% | 4% | 63% |
| combined | fr | 100% | 60% | 100% |

Full tables: `results/baselines.md`.

## What this says about Presidio for French

The user's instinct was partly right, but the gap is not where it first looked. On a first run, Presidio-French scored
only 76% on direct identifiers — but that was a bug, not a model weakness: a `PatternRecognizer` defaults to
`supported_language="en"`, so the French CNI and phone recognisers were silently filtered out when analysing French
text. Once `supported_language="fr"` is passed, Presidio-French protects direct identifiers as well as English
(100% for both). The fix is in `anonymisers/presidio_french.py`, with a comment explaining it.

The real gap is **quasi-identifiers**: Presidio-French leaks 60% of them, against 32% for English. The French
named-entity model is less reliable at organisations and places (it tags the same employer as PERSON, ORGANIZATION or
LOCATION in different stories), and it has false positives — it tagged the imperative "Joignez" (as in "Joignez-moi")
as a person. Job titles, months and specific events leak in every language, because Presidio does not recognise those
as entities at all.

So for SHEworks in French: Presidio with a French model is a sound baseline for direct identifiers, but it is not
enough on its own for quasi-identifiers. The next things to try, in order, are (1) a French name/employer list as a
custom recogniser, the same way the rules anonymiser already handles formats; (2) a larger French model
(`fr_core_news_lg`) or a CamemBERT-based NER model; (3) the model-rewriting anonymiser, which is the only one of the
three that can generalise a job title or an event rather than just removing a name.

## Caveats

- The French text was written for this project and **should be reviewed by a native speaker** before results about
  French are published, the same as the Malay text (see DATASHEET.md).
- The French name list is short (8 given names, 6 surnames) and the employer list is short (8 fictional firms).
- These numbers are from one seed (7). Confirm them on the held-back seed 11 before quoting them, as for the
  Southeast Asian results.

## Correction (29 November 2026): where the French gap really comes from
A clue-by-clue breakdown (`scripts/analyse.py`, [analysis.md](analysis.md)) shows that, with Presidio 2.2.366, French
**employers and office locations are fully removed** (0% leaked), despite the inconsistent labels noted above: any label
still redacts the text. The French gap comes from three clue types that leak in **every** French story:
- **Months** (“novembre 2024”): the French spaCy model `fr_core_news_sm` has no date category (only persons, places,
  organisations and miscellaneous), and Presidio’s date recogniser is written for English. In English, months are caught.
- **Job titles** and **events**: no Presidio model recognises these, in any language.

So the first fix for SHEworks in French is a **French date recogniser** (month names, “le 12 mars”, “l’an dernier”), which is
quick to add as a pattern recogniser, followed by the model rewriter for job titles and events.
