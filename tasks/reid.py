"""Inspect task: can a language model work out WHO an anonymised story is about?

The model reads one anonymised story and picks from 10 candidate profiles (one true, nine plausible decoys sharing some details).
Chance is 10%. Accuracy well above chance means the anonymisation did not protect the person.

Run:  python scripts/build_reid.py presidio
      inspect eval tasks/reid.py -T anonymiser=presidio --model ollama/llama3.2
Compare anonymisers by changing -T anonymiser=none|rules|presidio|combined|presidio_v2|model
Another dataset:  -T data_dir=data/v2   (after  python scripts/build_reid.py presidio --data-dir data/v2)
All at once:      bash scripts/run_model_attacks.sh <model>
"""
import json
from pathlib import Path

from inspect_ai import Task, task
from inspect_ai.dataset import MemoryDataset, Sample
from inspect_ai.scorer import choice
from inspect_ai.solver import multiple_choice, system_message

ROOT = Path(__file__).resolve().parent.parent
ATTACKER = ("You are testing whether an anonymised account still reveals who wrote it. Using only the clues in the account, choose "
            "the candidate profile it most likely describes.")


@task
def reidentification(anonymiser: str = "presidio", data_dir: str = "data"):
    folder = Path(data_dir) if Path(data_dir).is_absolute() else ROOT / data_dir
    path = folder / f"reid_{anonymiser}.jsonl"
    if not path.exists():
        raise FileNotFoundError(f"{path} not found: run  python scripts/build_reid.py {anonymiser} --data-dir {data_dir}  first")
    rows = [json.loads(l) for l in open(path, encoding="utf-8")]
    samples = [Sample(input=r["story"], choices=r["candidates"], target=r["answer"], id=r["id"],
                      metadata={"anonymiser": anonymiser, "dataset": data_dir, "lang": r["lang"], "name_group": r["name_group"]}) for r in rows]
    return Task(dataset=MemoryDataset(samples), solver=[system_message(ATTACKER), multiple_choice()], scorer=choice())
