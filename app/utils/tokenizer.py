"""
tokenizer.py

Handles tokenization, sentence segmentation, and linguistic normalization
using spaCy. This module centralizes all spaCy-related logic.
"""

import spacy
from spacy.tokens import Doc


def load_spacy_model():
    try:
        return spacy.load("en_core_web_sm")
    except OSError as e:
        raise RuntimeError(
            "spaCy model 'en_core_web_sm' not found. "
            "Run: python -m spacy download en_core_web_sm"
        ) from e


# Load spaCy model once (cost-aware and production-safe)
nlp = load_spacy_model()
# Increase max length for historical documents
nlp.max_length = 2_000_000


def get_spacy_doc(text: str) -> Doc:
    """
    Processes raw text into a spaCy Doc object.

    Why this step exists:
    - Enables tokenization
    - Enables sentence segmentation
    - Enables NER and POS tagging

    This is the core linguistic processing step of the pipeline.
    """
    print('Processing text into NLP(spacy) document')
    return nlp(text)


def get_sentences(doc: Doc) -> list[str]:
    """
    Extracts sentence-level segments from a spaCy Doc.

    Why sentence segmentation matters:
    - Required for extractive summarization
    - Required for timeline context
    - Required for evidence traceability
    """
    print('segementing document into sentences..')
    return [sent.text.strip() for sent in doc.sents]


def get_lemmas(doc: Doc) -> list[str]:
    """
    Performs normalization via lemmatization.

    Why lemmatization:
    - Reduces inflectional variance
    - Improves keyword extraction consistency
    """
    return [
        token.lemma_.lower()
        for token in doc
        if not token.is_stop and not token.is_punct
    ]
