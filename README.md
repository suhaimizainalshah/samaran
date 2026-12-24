# Samaran evals: does anonymisation really protect people?

<img src="assets/logo.svg" alt="Samaran logo: a cream fingerprint cut by a bar, with one gold ridge still running through it, on rust brown" width="96" height="96">

*Samaran* means “disguise” or “alias” in Malay and Indonesian.

When a personal story is “anonymised”, how much identifying information is left, and could someone work out **who** it is about?
This project tests that for workplace stories, of the kind shared on platforms supporting women at work, using **synthetic** stories
with Singaporean, Malaysian, Indonesian and French names and settings, in English, Malay, mixed English–Malay and French. Most
anonymisation evaluations are Anglo-centric; Southeast Asian naming conventions (bin/binti, a/l, a/p) and Malay text are rarely
tested, so this project tests them directly. French is included because SHEworks will roll out in French first, then the
Netherlands and wider EU — see [results/french-baselines.md](results/french-baselines.md).

It grew out of SHEworks, a private prototype that checks shared stories in three layers before publishing them,
built as part of the QS Responsible AI Consortium. See [PREREGISTRATION.md](PREREGISTRATION.md) for the research
question and hypotheses, fixed before any model was run.

**Status:** baselines complete (rules, Presidio, combined — see [results/baselines.md](results/baselines.md)), including French
(see [results/french-baselines.md](results/french-baselines.md)); the model anonymiser and re-identification runs are not yet
done. Preregistered 29 November 2026.

## What is measured
| Measure | Meaning |
| --- | --- |
| **Direct identifiers protected** | Share of planted names, emails, phone and ID numbers with nothing distinctive left |
| **Quasi-identifiers leaked** | Share of indirect clues (employer, office, rare job title, event, month) still in the text |
| **Words kept** | A rough measure of usefulness: share of the story’s other words that survive |
| **Re-identification accuracy** | How often a language model picks the right person from 10 candidates (chance: 10%) |

## Anonymisers compared
`rules` (regular expressions only) · `presidio` (Microsoft Presidio with recognisers for NRIC, MyKad, NIK, French CNI and local
phone numbers; the French stories use a French spaCy model, `fr_core_news_sm`) · `combined` (both) · `model` (a language model
rewrites the story; run through Inspect) · `none` (the original story, as a ceiling)

## Baseline results so far
Presidio protects 98% of direct identifiers overall (100% in English, 100% in French, 89% in Malay), but 37% of
quasi-identifiers still leak — and French leaks more than English (60% against 32%). The clue-by-clue breakdown in
[results/analysis.md](results/analysis.md) shows why: the French model removes employers and places, but it has no date
category, so months leak in every French story, and job titles and events leak too. Rules alone catch 75% of direct identifiers and leak every quasi-identifier.
Full tables: [results/baselines.md](results/baselines.md). French detail, including a recogniser bug found and fixed while
building it: [results/french-baselines.md](results/french-baselines.md).
Note: the quasi-leak rate depends on the Presidio/spaCy version — an earlier re-run with current versions gave 33% rather than
46% on the pre-French dataset, and the held-back seed 11 gave 29%. The direct-protection numbers are stable across versions
and seeds; see [results/replication-seed11.md](results/replication-seed11.md) for the full check. That replication was run
before French was added; re-run it on the current dataset before quoting seed 11 numbers.

**Latest findings (29 November 2026), in plain language:** [results/findings-2026-11-29.md](results/findings-2026-11-29.md).
In short: after Presidio, a simple attacker with no AI still picks the right person from 10 in about 31% of stories (three
times chance), on all three datasets; job titles and events are what give people away; and in Malay and Indonesian,
Presidio keeps only 45–63% of the story, so it protects by destroying the text. An improved Presidio (`presidio_v2`) fixes
French dates. The AI attacker is ready to run but not yet run (`scripts/run_model_attacks.sh`).

## Run it
In a GitHub Codespace or on your own computer (Python 3.10 or later):

```bash
pip install -r requirements.txt
python -m spacy download en_core_web_sm
python -m spacy download fr_core_news_sm     # for the French stories (see results/french-baselines.md)

python scripts/make_stories.py --n 200 --seed 7     # synthetic stories → data/
python scripts/run_baselines.py                      # rules and Presidio, no AI model → results/baselines.md
python scripts/analyse.py                            # which clues leak, 95% intervals, two attackers → results/analysis.md

# the held-back replication, and dataset version 2 (adds Indonesian stories); each in its own folder
python scripts/make_stories.py --n 200 --seed 11 --out-dir data/seed11
python scripts/run_baselines.py --data-dir data/seed11 --results-dir results/seed11 && python scripts/analyse.py --data-dir data/seed11 --results-dir results/seed11
python scripts/make_stories.py --n 200 --seed 7 --dataset-version 2 --out-dir data/v2
python scripts/run_baselines.py --data-dir data/v2 --results-dir results/v2 && python scripts/analyse.py --data-dir data/v2 --results-dir results/v2

# the AI attacker (needs Ollama and a model; see results/model-attacks.md)
bash scripts/run_model_attacks.sh ollama/llama3.2 data 20

# the phrase list for native-speaker review
python scripts/review_checklist.py                   # → REVIEW-CHECKLIST.md
python -m pytest -q tests                            # fast checks
```

Then with a language model, through [Inspect](https://inspect.aisi.org.uk/), the UK AI Security Institute’s evaluation framework.
For a free local model, install [Ollama](https://ollama.com) and pull one (`ollama pull llama3.2`):

```bash
# 1. a model anonymises the stories, and each rewrite is scored for leaks
inspect eval tasks/leakage.py --model ollama/llama3.2 --limit 20      # start small; drop --limit for all 200
python scripts/export_model_outputs.py                                # → data/anonymised_model.jsonl

# 2. a model tries to work out who each anonymised story is about
for a in none rules presidio model; do python scripts/build_reid.py $a; done
inspect eval tasks/reid.py -T anonymiser=presidio --model ollama/llama3.2
inspect eval tasks/reid.py -T anonymiser=model    --model ollama/llama3.2

inspect view                                                          # browse every answer and score
```

To compare spaCy’s English and multilingual models on Malay names: `SPACY_MODEL=xx_ent_wiki_sm python scripts/run_baselines.py`
(after `python -m spacy download xx_ent_wiki_sm`).

## Using SEA-LION (SeaLLM) as the model

[SEA-LION](https://huggingface.co/aisingapore) is AI Singapore's model family for Southeast Asian languages
(Malay, Indonesian, Thai, Vietnamese and others). It fits this project directly: the model anonymiser and the model
attacker both take the model as a command-line argument, so no code changes are needed. The practical one is
**Llama-SEA-LION-v3-8B-IT** (8 billion parameters, about 5GB, runs on a laptop through Ollama). Larger versions
exist (a 27B Gemma model that needs 16GB of memory, and a 70B that needs a server), but the 8B is the right
starting point.

```bash
ollama pull aisingapore/Llama-SEA-LION-v3-8B-IT

# anonymiser: SEA-LION rewrites the stories
inspect eval tasks/leakage.py --model ollama/aisingapore/Llama-SEA-LION-v3-8B-IT --limit 20
python scripts/export_model_outputs.py

# attacker: SEA-LION tries to re-identify
python scripts/build_reid.py model
inspect eval tasks/reid.py -T anonymiser=model --model ollama/aisingapore/Llama-SEA-LION-v3-8B-IT
```

The comparison worth running is SEA-LION against a general model (llama3.2) in both roles: as anonymiser and as
attacker. That tests whether Southeast Asian specialisation helps the anonymiser, helps the attacker, or both — for
example, whether a model trained on SEA languages re-identifies Southeast Asian names at a higher rate. Start with
`--limit 20`: an 8B model is slower than the 3B llama3.2, and a full run of all 200 stories across both tasks takes
hours. Note the model cards state SEA-LION "has not been aligned for safety"; that is fine here because the data is
synthetic, but say so when reporting results. SEA-LION covers Southeast Asian languages only, so it does not help
the French stories.

## Compute
The baselines take a few minutes on any computer. A small model (about 3 billion parameters) on a 2-core Codespace takes roughly
5–7 hours for all 200 stories across both tasks, so time 10 stories first. Free alternatives for model runs: Ollama on your own
laptop, Kaggle notebooks (weekly GPU allowance), or GitHub Models’ free tier for a stronger attacker.

## Files
| Path | What it is |
| --- | --- |
| `scripts/make_stories.py` | Generates the synthetic stories and candidate profiles (reproducible by seed) |
| `anonymisers/rules.py`, `anonymisers/presidio_baseline.py`, `anonymisers/presidio_french.py` | The anonymisers that need no model (the French one uses `fr_core_news_sm`) |
| `scoring/metrics.py` | The scoring definitions, shared by every script and task |
| `scripts/run_baselines.py` | Runs and scores the baselines (picks the Presidio per story language) |
| `scripts/analyse.py` | Which kinds of clue leak, 95% confidence intervals, and two attackers with no AI (overlap and bilingual) |
| `anonymisers/presidio_v2.py` | Presidio plus French dates, Malay and Indonesian months, and the French social security number |
| `scripts/run_model_attacks.sh`, `scripts/summarise_model_attacks.py` | Run the AI attacker against every anonymiser, and summarise it |
| `scripts/review_checklist.py`, `REVIEW-CHECKLIST.md` | Every Malay, Indonesian and French phrase, for native review |
| `results/findings-2026-11-29.md` | The latest findings in plain language |
| `results/french-baselines.md` | The French results and what they say about Presidio for French |
| `tasks/leakage.py`, `tasks/reid.py` | The Inspect tasks |
| `scripts/build_reid.py`, `scripts/export_model_outputs.py` | Prepare data for the re-identification task |
| `PREREGISTRATION.md`, `DATASHEET.md` | The hypotheses fixed in advance, and how the data was made |

## Ethics
- **Synthetic data only.** No real person’s story is used. See [DATASHEET.md](DATASHEET.md).
- **The purpose is better anonymisation,** not identifying people. Methods are described in general terms.
- **Every hypothesis is reported,** whether supported or not, with its limits.

## Public repositories worth studying
- [UKGovernmentBEIS/inspect_ai](https://github.com/UKGovernmentBEIS/inspect_ai): Inspect itself, with example tasks.
- [UKGovernmentBEIS/inspect_evals](https://github.com/UKGovernmentBEIS/inspect_evals): many published evaluations written for Inspect; good models for structure, datasets and scorers.
- [microsoft/presidio](https://github.com/microsoft/presidio) and its samples: custom recognisers and anonymisers.
- [microsoft/presidio-research](https://github.com/microsoft/presidio-research): tools for **evaluating** PII detection, including synthetic data generation.
- [NorskRegnesentral/text-anonymization-benchmark](https://github.com/NorskRegnesentral/text-anonymization-benchmark): the Text Anonymization Benchmark (TAB), which annotates direct and quasi-identifiers in court cases; the closest published benchmark to this project.
- [EleutherAI/lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness): another widely used evaluation framework, for comparison.

## Credits
- [Inspect](https://inspect.aisi.org.uk/) — the UK AI Security Institute's evaluation framework; the model anonymiser
  and the re-identification runs are Inspect tasks (`tasks/leakage.py`, `tasks/reid.py`).
- [Microsoft Presidio](https://github.com/microsoft/presidio) — the PII detection and anonymisation library behind the
  `presidio` and `combined` anonymisers (version 2.2.366, pinned in `requirements.txt`).
- [spaCy](https://spacy.io/) — the language models Presidio uses to find names, places and dates (`en_core_web_sm`,
  `fr_core_news_sm`).

## Contact
Questions or corrections: suhaimizainalshah@gmail.com

## Licence
MIT. The synthetic data may be reused with credit.
