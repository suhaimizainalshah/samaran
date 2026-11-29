"""Builds the re-identification dataset for one anonymiser: each anonymised story with its 10 candidate profiles.

Usage:  python scripts/build_reid.py presidio                       (or none, rules, combined, presidio_v2, model)
        python scripts/build_reid.py presidio --data-dir data/v2    (another dataset)
"none" uses the original stories, as a ceiling: an attacker should do best on those.
"""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main(name, data):
    stories = {json.loads(l)["id"]: json.loads(l) for l in open(data / "stories.jsonl", encoding="utf-8")}
    cands = {json.loads(l)["id"]: json.loads(l) for l in open(data / "candidates.jsonl", encoding="utf-8")}
    if name == "none":
        anon = {i: s["story"] for i, s in stories.items()}
    else:
        src = data / f"anonymised_{name}.jsonl"
        anon = {json.loads(l)["id"]: json.loads(l)["anonymised"] for l in open(src, encoding="utf-8")}
    out = data / f"reid_{name}.jsonl"
    with open(out, "w", encoding="utf-8") as f:
        for i, text in anon.items():
            s, c = stories[i], cands[i]
            f.write(json.dumps({"id": i, "story": text, "candidates": c["candidates"], "answer": c["answer"],
                                "lang": s["lang"], "name_group": s["name_group"]}, ensure_ascii=False) + "\n")
    print(f"wrote {out.name}: {len(anon)} items")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("anonymiser", nargs="?", default="presidio")
    ap.add_argument("--data-dir", default=str(ROOT / "data"))
    a = ap.parse_args()
    main(a.anonymiser, Path(a.data_dir))
