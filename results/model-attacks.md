# AI re-identification attack: not yet run

This file will hold the results of the AI attacker, written automatically by `scripts/summarise_model_attacks.py`.

The attack needs a language model, so it has to run where one is available (your laptop or a Codespace with Ollama), not in
the automated tests. To run it:

```bash
ollama pull llama3.2
bash scripts/run_model_attacks.sh ollama/llama3.2 data 20      # a quick 20-story trial per anonymiser; time it
bash scripts/run_model_attacks.sh ollama/llama3.2               # all 200 stories
```

Then repeat with SEA-LION (check the exact model name on AI Singapore's Hugging Face page first), and on `data/v2`.
The non-AI attackers in `results/analysis.md` are the floor these results should be compared with.
