"""Presidio, version 2: the original set-up plus recognisers for the gaps found in results/analysis.md.

Why a separate file? The preregistered results come from anonymisers/presidio_baseline.py and presidio_french.py, and must
stay reproducible. This file builds its OWN Presidio engines with extra recognisers, so the improvement can be measured
side by side ("presidio" against "presidio_v2" in the results), rather than silently changing the original numbers.

What is added, and why:
  1. FR_DATE: French dates ("novembre 2024", "le 12 mars", "1er juin 2023"). The French spaCy model has no date category,
     so months leaked in every French story (analysis.md, section 1).
  2. SEA_MONTH: Malay and Indonesian month names with a year ("Ogos 2023", "Maret 2024"). English-trained models catch
     some by luck ("Jun", "September"); these patterns catch them on purpose.
  3. FR_NIR: the French social security number (numéro de sécurité sociale): 13 digits plus a 2-digit key, the identifier
     most likely to appear in a French HR context. (The test stories do not contain one yet; this protects real use.)

Usage: anonymise(text, lang) -> (anonymised_text, findings), the same shape as the other anonymisers.
"""
import os
from functools import lru_cache

from presidio_analyzer import AnalyzerEngine, Pattern, PatternRecognizer
from presidio_analyzer.nlp_engine import NlpEngineProvider
from presidio_anonymizer import AnonymizerEngine

from anonymisers.presidio_baseline import LOCAL as LOCAL_SEA          # NRIC, MyKad, NIK, local phones (unchanged)
from anonymisers.presidio_french import LOCAL_FR                       # French ID card and phone numbers (unchanged)

FR_MONTHS = r"(?:janvier|f[ée]vrier|mars|avril|mai|juin|juillet|ao[uû]t|septembre|octobre|novembre|d[ée]cembre)"
# Malay and Indonesian month names (the two languages share most of them; Malay: Mac, Ogos, Disember; Indonesian: Maret, Agustus, Desember)
SEA_MONTHS = (r"(?:Januari|Februari|Mac|Maret|April|Mei|Jun|Juni|Julai|Juli|Ogos|Agustus|September|Oktober|November|Disember|Desember)")

ADDED_FR = [
    # "le 12 mars 2024", "1er juin", "novembre 2024", "mars": an optional day, the month, an optional year
    ("FR_DATE", r"(?i)\b(?:(?:le\s+)?\d{1,2}(?:er)?\s+)?" + FR_MONTHS + r"(?:\s+(?:19|20)\d{2})?\b", 0.6),
    # numéro de sécurité sociale: sex (1 or 2), year, month, department (digits, or 2A/2B for Corsica), commune, order, then a 2-digit key
    ("FR_NIR", r"\b[12]\s?\d{2}\s?\d{2}\s?(?:\d{2}|2[AB])\s?\d{3}\s?\d{3}\s?\d{2}\b", 0.75),
]
ADDED_SEA = [
    # a Malay or Indonesian month followed by a year: "Ogos 2023", "Maret 2024"
    ("SEA_MONTH", r"\b" + SEA_MONTHS + r"\s+(?:19|20)\d{2}\b", 0.6),
]


def _engine(lang_code, model, patterns):
    provider = NlpEngineProvider(nlp_configuration={"nlp_engine_name": "spacy", "models": [{"lang_code": lang_code, "model_name": model}]})
    analyzer = AnalyzerEngine(nlp_engine=provider.create_engine(), supported_languages=[lang_code])
    for name, rx, score in patterns:
        # supported_language must match the language analysed, or Presidio silently ignores the recogniser (see presidio_french.py)
        analyzer.registry.add_recognizer(
            PatternRecognizer(supported_entity=name, patterns=[Pattern(name.lower(), rx, score)], supported_language=lang_code))
    try:
        analyzer.registry.remove_recognizer("UrlRecognizer")   # may try to look things up online; not needed
    except Exception:
        pass
    return analyzer


@lru_cache(maxsize=1)
def engines():
    en = _engine("en", os.environ.get("SPACY_MODEL", "en_core_web_sm"), LOCAL_SEA + ADDED_SEA)
    fr = _engine("fr", os.environ.get("SPACY_MODEL_FR", "fr_core_news_sm"), LOCAL_FR + ADDED_FR)
    return en, fr, AnonymizerEngine()


def anonymise(text: str, lang: str = "en", threshold: float = 0.4):
    en, fr, anonymizer = engines()
    analyzer, code = (fr, "fr") if lang == "fr" else (en, "en")      # Malay, Indonesian and mixed text use the English engine, as before
    results = [r for r in analyzer.analyze(text=text, language=code) if r.score >= threshold]
    out = anonymizer.anonymize(text=text, analyzer_results=results).text
    return out, [{"type": r.entity_type, "text": text[r.start:r.end], "score": round(r.score, 2)} for r in results]
