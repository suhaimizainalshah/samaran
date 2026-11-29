"""A simple rule-based anonymiser: regular expressions for the formats people most often leak.
This is the kind of first line of defence many systems start with (SHEworks' Layer 1 is similar). It knows nothing about names.
French formats (carte nationale d'identité, +33 phone) are included for the France stories; see scripts/make_stories.py."""
import re

PATTERNS = [
    ("EMAIL", re.compile(r"\b[\w.+-]+@[\w-]+(\.[\w-]+)+\b")),
    ("SG_NRIC", re.compile(r"\b[STFGM]\d{7}[A-Z]\b")),
    ("MY_MYKAD", re.compile(r"\b\d{6}-\d{2}-\d{4}\b")),
    ("ID_NIK", re.compile(r"\b\d{16}\b")),
    ("FR_CNI", re.compile(r"\b\d{12}[\s-]?\d{2}\b")),  # French carte nationale d'identité: 12 digits + 2 check digits
    ("FR_PHONE", re.compile(r"\+33[\s-]?\d(?:[\s-]?\d{2}){4}")),  # +33 6 12 34 56 78
    ("PHONE", re.compile(r"\+\d{2,3}[\s-]?\d{1,4}(?:[\s-]?\d{3,4}){1,2}")),   # +65 8530 7505, +60 12-345 6789, +62 812-3456-7890
]


def anonymise(text: str):
    found = []
    for label, rx in PATTERNS:
        for m in rx.finditer(text):
            found.append({"type": label, "text": m.group(0)})
        text = rx.sub(f"<{label}>", text)
    return text, found
