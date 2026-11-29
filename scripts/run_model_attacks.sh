#!/usr/bin/env bash
# Runs the AI re-identification attack against every anonymiser, then summarises the results.
#
# Usage:   bash scripts/run_model_attacks.sh <model> [data-dir] [limit]
# Examples:
#   bash scripts/run_model_attacks.sh ollama/llama3.2                     # all 200 stories of the preregistered dataset
#   bash scripts/run_model_attacks.sh ollama/llama3.2 data 20             # a quick trial: 20 stories per anonymiser
#   bash scripts/run_model_attacks.sh ollama/aisingapore/Llama-SEA-LION-v3-8B-IT data/v2   (check the exact model name first)
#
# Before running: install Ollama (https://ollama.com), pull the model (e.g. "ollama pull llama3.2"), and run
# scripts/run_baselines.py for the same data-dir, so the anonymised files exist. Time a 20-story run first:
# a small model on a laptop takes very roughly 5 to 15 seconds per story.
set -euo pipefail
MODEL="${1:?give a model, e.g. ollama/llama3.2}"
DATA="${2:-data}"
LIMIT="${3:-}"
LIMIT_ARG=""; [ -n "$LIMIT" ] && LIMIT_ARG="--limit $LIMIT"
LOGS="logs/model-attacks"
for A in none rules presidio presidio_v2; do                 # "none" is the ceiling: the original, unanonymised stories
  python scripts/build_reid.py "$A" --data-dir "$DATA"
  inspect eval tasks/reid.py -T anonymiser="$A" -T data_dir="$DATA" --model "$MODEL" $LIMIT_ARG --log-dir "$LOGS"
done
python scripts/summarise_model_attacks.py --log-dir "$LOGS"
