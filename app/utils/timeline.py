"""
timeline.py

Builds a chronological timeline of historical events by linking
DATE entities to their sentence-level context.
"""

from typing import List, Dict
import dateparser
from spacy.tokens import Doc


def build_timeline(doc: Doc) -> List[Dict]:
    """
    Constructs a traceable timeline from a spaCy Doc.

    Args:
        doc (Doc): spaCy processed document

    Returns:
        List[Dict]: Chronologically ordered timeline entries
    """

    timeline = []
    print("building timeline from document...")
    for sent in doc.sents:
        # Extract DATE entities in this sentence
        date_entities = [ent for ent in sent.ents if ent.label_ == "DATE"]

        if not date_entities:
            continue

        for date_ent in date_entities:
            parsed_date = dateparser.parse(
                date_ent.text,
                settings={"PREFER_DAY_OF_MONTH": "first"}
            )

            # Skip unparseable dates
            if not parsed_date:
                continue

            # Collect related entities for context
            related_entities = [
                {
                    "text": ent.text,
                    "label": ent.label_
                }
                for ent in sent.ents
                if ent.label_ in {"PERSON", "ORG", "EVENT", "GPE"}
            ]

            timeline.append({
                "date_raw": date_ent.text,
                "date_iso": parsed_date.date().isoformat(),
                "sentence": sent.text.strip(),
                "entities": related_entities
            })

    # Sort chronologically
    timeline.sort(key=lambda x: x["date_iso"])

    return timeline
