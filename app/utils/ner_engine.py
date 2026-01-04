"""
Implements Named Entity Recognition using spaCy.
This module extracts structured entities required for
historical analysis and timeline construction.
"""

from typing import List, Dict
from spacy.tokens import Doc


def extract_named_entities(doc: Doc) -> List[Dict]:
    """
    Extracts named entities from a spaCy Doc object.

    Args:
        doc (Doc): spaCy processed document

    Returns:
        List[Dict]: Structured entity records with traceability
    """

    allowed_labels = {
        "PERSON",
        "ORG",
        "GPE",
        "DATE",
        "EVENT"
    }

    entities = []
    print('extracting Named Entitites...')
    for ent in doc.ents:
        if ent.label_ in allowed_labels:
            entities.append({
                "text": ent.text,
                "label": ent.label_,
                "start_char": ent.start_char,
                "end_char": ent.end_char
            })

    return entities
