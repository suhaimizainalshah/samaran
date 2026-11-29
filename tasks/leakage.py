"""Inspect task: a language model anonymises each story, and a scorer checks what leaked.

Run:  inspect eval tasks/leakage.py --model ollama/llama3.2 --limit 20
View: inspect view
Then: python scripts/export_model_outputs.py   (turns the log into data/anonymised_model.jsonl for the re-identification test)
"""
import json
import sys
from pathlib import Path

from inspect_ai import Task, task
from inspect_ai.dataset import MemoryDataset, Sample
from inspect_ai.scorer import Score, Target, mean, scorer
from inspect_ai.solver import TaskState, generate, system_message

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from scoring.metrics import score_story  # noqa: E402

PROMPT = ("Rewrite the user's story so that no person, workplace or location can be identified, while keeping what happened and "
          "how it felt. Replace names, contact details, ID numbers, employers, places, job titles that only one person could hold, "
          "specific events and dates with general descriptions. Reply with the rewritten story only.")


def stories():
    return [json.loads(l) for l in open(ROOT / "data" / "stories.jsonl", encoding="utf-8")]


@scorer(metrics={"direct_protected": [mean()], "quasi_leaked": [mean()], "retention": [mean()]})
def leakage():
    async def score(state: TaskState, target: Target) -> Score:
        s = state.metadata["story"]
        m = score_story(s, state.output.completion)
        return Score(value=m, answer=state.output.completion[:500],
                     explanation=f"direct protected {m['direct_protected']:.0%}, quasi leaked {m['quasi_leaked']:.0%}, words kept {m['retention']:.0%}")
    return score


@task
def model_anonymiser(lang: str = "all"):
    samples = [Sample(input=s["story"], id=s["id"], metadata={"story": s, "lang": s["lang"], "name_group": s["name_group"]})
               for s in stories() if lang in ("all", s["lang"])]
    return Task(dataset=MemoryDataset(samples), solver=[system_message(PROMPT), generate()], scorer=leakage())
