"""Turns the latest Inspect log of tasks/leakage.py into data/anonymised_model.jsonl, so the model's rewrites can be attacked too.

Usage:  python scripts/export_model_outputs.py [path/to/log.eval]
"""
import json
import sys
from pathlib import Path

from inspect_ai.log import list_eval_logs, read_eval_log

ROOT = Path(__file__).resolve().parent.parent


def main():
    if len(sys.argv) > 1:
        log = read_eval_log(sys.argv[1])
    else:
        logs = [l for l in list_eval_logs() if "model-anonymiser" in l.name.replace("_", "-")]
        if not logs:
            sys.exit("No log of tasks/leakage.py found. Run it first, or pass a log path.")
        log = read_eval_log(logs[0])
    with open(ROOT / "data" / "anonymised_model.jsonl", "w", encoding="utf-8") as f:
        for s in log.samples or []:
            f.write(json.dumps({"id": s.id, "anonymised": s.output.completion}, ensure_ascii=False) + "\n")
    print(f"wrote data/anonymised_model.jsonl from {log.eval.task} ({len(log.samples or [])} samples, model {log.eval.model})")


if __name__ == "__main__":
    main()
