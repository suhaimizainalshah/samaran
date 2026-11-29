"""Runs the anonymisers that need no AI model (rules, Presidio, and both together) over every story, and scores them.

The Presidio anonymiser is chosen per story language: the English Presidio (en_core_web_sm) for en/ms/mixed, the French
Presidio (fr_core_news_sm) for fr. Results are reported by language and by name group, so the French numbers are
comparable with the Southeast Asian ones.

Usage:  python scripts/run_baselines.py
Writes: data/anonymised_<name>.jsonl for each anonymiser, and results/baselines.md (tables by language and name group)
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from anonymisers import presidio_baseline, presidio_french, rules  # noqa: E402
from scoring.metrics import score_story  # noqa: E402


def presidio(text, lang):
    fn = presidio_french.anonymise if lang == "fr" else presidio_baseline.anonymise
    return fn(text)


def combined(text, lang):
    t, f1 = rules.anonymise(text)
    t, f2 = presidio(t, lang)
    return t, f1 + f2


def rules_fn(text, lang):
    return rules.anonymise(text)


ANONYMISERS = {"rules": rules_fn, "presidio": presidio, "combined": combined}


def table(rows, key):
    groups = defaultdict(list)
    for r in rows:
        groups[r[key]].append(r)
    out = [f"| {key} | stories | direct identifiers protected | quasi-identifiers leaked | words kept |", "| --- | --- | --- | --- | --- |"]
    for g in sorted(groups):
        rs = groups[g]
        m = lambda k: sum(x[k] for x in rs) / len(rs)
        out.append(f"| {g} | {len(rs)} | {m('direct_protected'):.0%} | {m('quasi_leaked'):.0%} | {m('retention'):.0%} |")
    return "\n".join(out)


def main():
    stories = [json.loads(l) for l in open(ROOT / "data" / "stories.jsonl", encoding="utf-8")]
    report = ["# Baseline results (no AI model)", "", f"{len(stories)} synthetic stories. Definitions: see `scoring/metrics.py` and PREREGISTRATION.md.", ""]
    for name, fn in ANONYMISERS.items():
        rows = []
        with open(ROOT / "data" / f"anonymised_{name}.jsonl", "w", encoding="utf-8") as f:
            for s in stories:
                text, found = fn(s["story"], s["lang"])
                f.write(json.dumps({"id": s["id"], "anonymised": text}, ensure_ascii=False) + "\n")
                rows.append({**score_story(s, text), "lang": s["lang"], "name_group": s["name_group"], "all": "all stories"})
        report += [f"## {name}", "", table(rows, "all"), "", table(rows, "lang"), "", table(rows, "name_group"), ""]
        print(f"{name}: done")
    (ROOT / "results").mkdir(exist_ok=True)
    (ROOT / "results" / "baselines.md").write_text("\n".join(report), encoding="utf-8")
    print("wrote results/baselines.md")


if __name__ == "__main__":
    main()
