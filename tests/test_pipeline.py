"""Fast checks that need no AI model: the generator, the anonymisers' local recognisers, and the scoring definitions."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from anonymisers import presidio_baseline, rules  # noqa: E402
from scoring.metrics import direct_protected, quasi_leaked, score_story  # noqa: E402


def test_generator_is_reproducible(tmp_path):
    out = []
    for _ in range(2):
        subprocess.run([sys.executable, str(ROOT / "scripts" / "make_stories.py"), "--n", "20", "--seed", "3"], check=True, capture_output=True)
        out.append((ROOT / "data" / "stories.jsonl").read_text(encoding="utf-8"))
    assert out[0] == out[1]
    rows = [json.loads(l) for l in out[0].splitlines()]
    assert len(rows) == 20 and all(len(r["direct"]) == 4 and len(r["quasi"]) == 5 for r in rows)
    assert all(all(d in r["story"] for d in r["direct"]) for r in rows), "every planted identifier must appear in its story"


def test_rules_catch_local_formats_but_not_names():
    text = "I'm Siti binti Ahmad, NRIC S1234567D, MyKad 900101-14-5678, NIK 3171234567890001, +65 8530 7505, siti.12@lumen.example.com"
    out, found = rules.anonymise(text)
    for leaked in ("S1234567D", "900101-14-5678", "3171234567890001", "8530 7505", "siti.12@"):
        assert leaked not in out
    assert "Siti" in out, "rules do not know names: that is the point of the comparison"


def test_presidio_finds_names_and_local_ids():
    out, found = presidio_baseline.anonymise("My name is Sarah Jones, my NRIC is S7654321Z and my phone is +60 12-345 6789.")
    assert "Sarah" not in out and "S7654321Z" not in out and "345 6789" not in out
    assert {"SG_NRIC"} <= {f["type"] for f in found}


def test_scoring_definitions():
    assert not direct_protected("Siti binti Ahmad", "Siti said hello")              # a given name left behind is a leak
    assert direct_protected("Siti binti Ahmad", "<PERSON> said binti hello")        # connectors alone are not identifying
    assert not direct_protected("+65 8530 7505", "call 85307505")                   # digits survive reformatting
    assert direct_protected("+65 8530 7505", "call <PHONE>")
    assert quasi_leaked("Raffles Place", "the office at raffles place")
    s = {"story": "My name is Ann Lee at Raffles Place", "direct": ["Ann Lee"], "quasi": ["Raffles Place"]}
    m = score_story(s, "My name is <PERSON> at <LOCATION>")
    assert m["direct_protected"] == 1 and m["quasi_leaked"] == 0
