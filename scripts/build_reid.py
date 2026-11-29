"""Builds the re-identification dataset for one anonymiser: each anonymised story with its 10 candidate profiles.

Usage:  python scripts/build_reid.py presidio        (or none, rules, combined, model)
"none" uses the original stories, as a ceiling: an attacker should do best on those.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main(name):
    stories = {json.loads(l)["id"]: json.loads(l) for l in open(ROOT / "data" / "stories.jsonl", encoding="utf-8")}
    cands = {json.loads(l)["id"]: json.loads(l) for l in open(ROOT / "data" / "candidates.jsonl", encoding="utf-8")}
    if name == "none":
        anon = {i: s["story"] for i, s in stories.items()}
    else:
        src = ROOT / "data" / f"anonymised_{name}.jsonl"
        anon = {json.loads(l)["id"]: json.loads(l)["anonymised"] for l in open(src, encoding="utf-8")}
    out = ROOT / "data" / f"reid_{name}.jsonl"
    with open(out, "w", encoding="utf-8") as f:
        for i, text in anon.items():
            s, c = stories[i], cands[i]
            f.write(json.dumps({"id": i, "story": text, "candidates": c["candidates"], "answer": c["answer"],
                                "lang": s["lang"], "name_group": s["name_group"]}, ensure_ascii=False) + "\n")
    print(f"wrote {out.name}: {len(anon)} items")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "presidio")
