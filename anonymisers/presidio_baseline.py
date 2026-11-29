"""Presidio, Microsoft's open-source PII detector, with recognisers added for Singapore, Malaysia and Indonesia.

Out of the box, Presidio finds names, places and dates with a spaCy model, and common formats such as emails. It does not know NRIC,
MyKad or NIK numbers, or local phone formats, so these are added as pattern recognisers.

Note: spaCy has no dedicated Malay model, so names in Malay text are found by the English model (or the multilingual one, if you
set SPACY_MODEL=xx_ent_wiki_sm). Comparing the two is part of the study.
"""
import os
from functools import lru_cache

from presidio_analyzer import AnalyzerEngine, Pattern, PatternRecognizer
from presidio_analyzer.nlp_engine import NlpEngineProvider
from presidio_anonymizer import AnonymizerEngine

LOCAL = [
    ("SG_NRIC", r"\b[STFGM]\d{7}[A-Z]\b", 0.85),
    ("MY_MYKAD", r"\b\d{6}-\d{2}-\d{4}\b", 0.85),
    ("ID_NIK", r"\b\d{16}\b", 0.6),
    ("SEA_PHONE", r"\+6[025][\s-]?\d{1,3}[\s-]?\d{3,4}[\s-]?\d{3,4}", 0.75),
]


@lru_cache(maxsize=1)
def engines():
    model = os.environ.get("SPACY_MODEL", "en_core_web_sm")
    provider = NlpEngineProvider(nlp_configuration={"nlp_engine_name": "spacy", "models": [{"lang_code": "en", "model_name": model}]})
    analyzer = AnalyzerEngine(nlp_engine=provider.create_engine(), supported_languages=["en"])
    for name, rx, score in LOCAL:
        analyzer.registry.add_recognizer(PatternRecognizer(supported_entity=name, patterns=[Pattern(name.lower(), rx, score)]))
    # the web-address recogniser can try to look things up online; it is not needed here
    try:
        analyzer.registry.remove_recognizer("UrlRecognizer")
    except Exception:
        pass
    return analyzer, AnonymizerEngine()


def anonymise(text: str, threshold: float = 0.4):
    analyzer, anonymizer = engines()
    results = [r for r in analyzer.analyze(text=text, language="en") if r.score >= threshold]
    out = anonymizer.anonymize(text=text, analyzer_results=results).text
    return out, [{"type": r.entity_type, "text": text[r.start:r.end], "score": round(r.score, 2)} for r in results]
