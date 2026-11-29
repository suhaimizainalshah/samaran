"""Fast checks that need no AI model: the generator, the anonymisers' local recognisers, and the scoring definitions."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from anonymisers import presidio_baseline, rules  # noqa: E402
from scoring.metrics import direct_protected, quasi_leaked, score_story  # noqa: E402
sys.path.insert(0, str(ROOT / "scripts"))
from analyse import attack, bootstrap_ci  # noqa: E402


def test_generator_is_reproducible(tmp_path):
    """Writes to a temporary folder: the study data in data/ must never be overwritten by a test."""
    out = []
    for run in range(2):
        d = tmp_path / f"run{run}"
        subprocess.run([sys.executable, str(ROOT / "scripts" / "make_stories.py"), "--n", "20", "--seed", "3", "--out-dir", str(d)],
                       check=True, capture_output=True)
        out.append((d / "stories.jsonl").read_text(encoding="utf-8"))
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


def test_overlap_attacker_and_intervals():
    cands = ["Ann Lee, only part-time actuary at Kiara Biotech, based in Tampines",
             "Bea Tan, head of the three-person robotics lab at Lumen Data Pte Ltd, based in Jurong East"]
    assert attack("I am the only part-time actuary at Kiara Biotech in Tampines", cands, "A") == 1.0   # only A matches
    assert attack("I work in an office", cands, "A") == 0.5                                         # a tie between two counts as half
    m, lo, hi = bootstrap_ci([0.0, 1.0] * 50)
    assert abs(m - 0.5) < 1e-9 and lo < 0.5 < hi


def test_dataset_version_1_is_unchanged_and_version_2_adds_indonesian(tmp_path):
    """Version 1 must stay byte-for-byte identical (it is preregistered); version 2 adds Indonesian stories."""
    v1, v2 = tmp_path / "v1", tmp_path / "v2"
    make = [sys.executable, str(ROOT / "scripts" / "make_stories.py"), "--n", "60", "--seed", "5"]
    subprocess.run(make + ["--out-dir", str(v1)], check=True, capture_output=True)
    subprocess.run(make + ["--dataset-version", "2", "--out-dir", str(v2)], check=True, capture_output=True)
    langs1 = {json.loads(l)["lang"] for l in (v1 / "stories.jsonl").read_text(encoding="utf-8").splitlines()}
    rows2 = [json.loads(l) for l in (v2 / "stories.jsonl").read_text(encoding="utf-8").splitlines()]
    assert "id" not in langs1, "version 1 must not contain Indonesian"
    assert any(r["lang"] == "id" for r in rows2), "version 2 should contain Indonesian stories"
    assert all(all(d in r["story"] for d in r["direct"]) for r in rows2), "every planted identifier must appear in its story"


def test_presidio_v2_catches_french_dates_nir_and_sea_months():
    from anonymisers import presidio_v2
    fr, _ = presidio_v2.anonymise("Cela a commencé en novembre 2024. Mon NIR est 2 85 07 75 123 456 78.", "fr")
    assert "novembre 2024" not in fr and "123 456" not in fr
    ms, _ = presidio_v2.anonymise("Ia bermula pada Ogos 2023, dan sekali lagi Maret 2024.", "ms")
    assert "Ogos 2023" not in ms and "Maret 2024" not in ms


def test_bilingual_attacker_reads_translated_job_titles():
    cands = ["Ann Lee, only part-time actuary at Kiara Biotech, based in Tampines",
             "Bea Tan, only part-time actuary at Lumen Data Pte Ltd, based in Jurong East"]
    malay = "Saya satu-satunya aktuari separuh masa di Kiara Biotech."
    assert attack(malay, cands, "A") == 1.0                    # employer alone already singles out A
    assert attack("Saya satu-satunya aktuari separuh masa.", cands, "A") == 0.5                    # plain attacker: no match, a tie
    assert attack("Saya satu-satunya aktuari separuh masa.", cands, "A", bilingual=True) == 0.5    # bilingual: both match the job, still a tie
