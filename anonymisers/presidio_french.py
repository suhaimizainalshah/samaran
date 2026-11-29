"""Presidio for French text, with recognisers added for France.

Mirrors anonymisers/presidio_baseline.py but uses a French spaCy model (fr_core_news_sm) and French formats:
carte nationale d'identité numbers and +33 phone numbers. Install the model with:
    python -m spacy download fr_core_news_sm
Use SPACY_MODEL_FR to try another French model (e.g. fr_core_news_lg).

Caveat (why the user is right to ask whether Presidio is the best fit): Presidio's French named-entity recognition is
trained on considerably less data than its English model, so it is expected to be weaker at French names and places.
That is itself a result worth measuring — compare this anonymiser against rules and the model rewriter on the French
stories, and if it underperforms, a French-specific recogniser (a name list, or a CamemBERT-based NER model) is the
next thing to try. See README.md.
"""
import os
from functools import lru_cache

from presidio_analyzer import AnalyzerEngine, Pattern, PatternRecognizer
from presidio_analyzer.nlp_engine import NlpEngineProvider
from presidio_anonymizer import AnonymizerEngine

LOCAL_FR = [
    ("FR_CNI", r"\b\d{12}[\s-]?\d{2}\b", 0.85),
    ("FR_PHONE", r"\+33[\s-]?\d(?:[\s-]?\d{2}){4}", 0.75),
]


@lru_cache(maxsize=1)
def engines():
    model = os.environ.get("SPACY_MODEL_FR", "fr_core_news_sm")
    provider = NlpEngineProvider(nlp_configuration={"nlp_engine_name": "spacy", "models": [{"lang_code": "fr", "model_name": model}]})
    analyzer = AnalyzerEngine(nlp_engine=provider.create_engine(), supported_languages=["fr"])
    for name, rx, score in LOCAL_FR:
        # supported_language="fr" matters: a PatternRecognizer defaults to "en" and is filtered out when analysing French.
        analyzer.registry.add_recognizer(
            PatternRecognizer(supported_entity=name, patterns=[Pattern(name.lower(), rx, score)], supported_language="fr"))
    # the web-address recogniser can try to look things up online; it is not needed here
    try:
        analyzer.registry.remove_recognizer("UrlRecognizer")
    except Exception:
        pass
    return analyzer, AnonymizerEngine()


def anonymise(text: str, threshold: float = 0.4):
    analyzer, anonymizer = engines()
    results = [r for r in analyzer.analyze(text=text, language="fr") if r.score >= threshold]
    out = anonymizer.anonymize(text=text, analyzer_results=results).text
    return out, [{"type": r.entity_type, "text": text[r.start:r.end], "score": round(r.score, 2)} for r in results]
