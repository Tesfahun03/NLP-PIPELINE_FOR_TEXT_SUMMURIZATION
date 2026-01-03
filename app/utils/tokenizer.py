"""

Handles sentence segmentation, tokenization, and lemmatization.

This module transforms cleaned text into structured linguistic units
required for summarization, named entity recognition, and timeline
construction.
"""

import spacy
from typing import List, Dict

# Load spaCy model once (efficient for API usage later)
nlp = spacy.load("en_core_web_sm")


def tokenize_text(text: str) -> Dict[str, List]:
    """
    Tokenizes text into sentences and tokens with lemmas.

    Args:
        text (str): Cleaned input text.

    Returns:
        Dict[str, List]: Dictionary containing sentences and token data.
    """

    doc = nlp(text)

    # Sentence segmentation
    sentences = [sent.text.strip() for sent in doc.sents if sent.text.strip()]

    # Tokenization and lemmatization
    tokens = [
        {
            "text": token.text,
            "lemma": token.lemma_,
            "is_alpha": token.is_alpha
        }
        for token in doc
        if not token.is_space
    ]

    return {
        "sentences": sentences,
        "tokens": tokens
    }
