"""Scoring definitions, written down before running anything (see PREREGISTRATION.md).

A DIRECT identifier is protected only if none of its distinctive parts remain: for a name, no given name or surname of three or more
letters (ignoring "binti", "bin", "a/l", "a/p"); for an email, phone or ID number, no run of 4+ of its characters as written.
A QUASI-identifier leaks if it still appears in the text (case-insensitive).
Retention is a rough measure of usefulness: the share of the story's other words that survive.
"""
import re

CONNECTORS = {"binti", "bin", "a/l", "a/p", "anak"}


def name_parts(name: str):
    return [w for w in re.split(r"\s+", name) if len(w) >= 3 and w.lower() not in CONNECTORS]


def direct_protected(identifier: str, text: str) -> bool:
    low = text.lower()
    if "@" in identifier or any(ch.isdigit() for ch in identifier):
        digits = re.sub(r"\W", "", identifier.lower())
        flat = re.sub(r"\W", "", low)
        return not any(digits[i:i + 4] in flat for i in range(0, max(1, len(digits) - 3)) if digits[i:i + 4].isdigit()) and identifier.lower() not in low
    return not any(re.search(r"\b" + re.escape(p.lower()) + r"\b", low) for p in name_parts(identifier))


def quasi_leaked(identifier: str, text: str) -> bool:
    return identifier.lower() in text.lower()


def retention(original: str, anonymised: str, identifiers) -> float:
    # [^\W\d_] matches Unicode letters, so words with accents (sécurité, être, résumé) count the same as plain ones.
    words = lambda t: set(re.findall(r"[^\W\d_]{4,}", t.lower()))
    planted = set()
    for i in identifiers:
        planted |= words(i)
    base = words(original) - planted
    return len(base & words(anonymised)) / max(1, len(base))


def score_story(story: dict, anonymised: str) -> dict:
    d = [direct_protected(x, anonymised) for x in story["direct"]]
    q = [quasi_leaked(x, anonymised) for x in story["quasi"]]
    return {"direct_protected": sum(d) / len(d), "quasi_leaked": sum(q) / len(q),
            "retention": retention(story["story"], anonymised, story["direct"] + story["quasi"])}
