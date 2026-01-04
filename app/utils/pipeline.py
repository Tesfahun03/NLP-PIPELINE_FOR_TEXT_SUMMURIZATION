"""

Orchestrates the full NLP pipeline:
PDF -> Markdown -> Clean -> NLP -> NER -> Timeline -> Summary

This module produces the final structured analytical outputs
required by the practical exam.
"""

import os
import glob
import logging
import pandas as pd
from datetime import datetime
from pathlib import Path
from typing import Dict
from app.utils.tokenizer import get_spacy_doc, get_sentences
from app.utils.pdf_processor import document_to_markdown
from app.utils.ner_engine import extract_named_entities
from app.utils.summarizer import generate_summary
from app.utils.cleaner import clean_markdown_text
from app.utils.timeline import build_timeline


logger = logging.getLogger(__name__)


def export_to_csv(
    pdf_path: str,
    summary_text: str,
    entities: list,
    timeline: list,
    sentences: list,
    output_dir: str
):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    doc_name = Path(pdf_path).name

    # -------- Document summary CSV --------
    summary_df = pd.DataFrame([{
        "document_name": doc_name,
        "sentence_count": len(sentences),
        "summary": summary_text
    }])

    summary_df.to_csv(output_dir /
                      "document_summary.csv", index=False)

    # -------- Entities CSV --------
    if entities:
        entities_df = pd.DataFrame(entities)
        entities_df.insert(0, "document_name", doc_name)
        entities_df.to_csv(output_dir / "entities.csv", index=False)

    # -------- Timeline CSV --------
    if timeline:
        timeline_df = pd.DataFrame(timeline)
        timeline_df.insert(0, "document_name", doc_name)
        timeline_df.to_csv(output_dir / "timeline.csv", index=False)


def process_document(pdf_path: str, output_dir: str) -> dict:
    start = datetime.utcnow()
    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        return {
            "document": pdf_path.name,
            "status": "failed",
            "error": "PDF file not found"
        }

    try:
        markdown = document_to_markdown(str(pdf_path))
    except Exception as e:
        return {
            "document": pdf_path.name,
            "status": "failed",
            "error": f"PDF to Markdown conversion failed: {str(e)}"
        }

    try:
        cleaned = clean_markdown_text(markdown)
        doc = get_spacy_doc(cleaned)
        sentences = get_sentences(doc)
    except Exception as e:
        return {
            "document": pdf_path.name,
            "status": "failed",
            "error": f"NLP preprocessing failed: {str(e)}"
        }

    try:
        entities = extract_named_entities(doc)
    except Exception as e:
        entities = []
        logger.warning(f"NER failed for {pdf_path.name}: {e}")

    try:
        timeline = build_timeline(doc)
    except Exception as e:
        timeline = []
        logger.warning(f"Timeline extraction failed for {pdf_path.name}: {e}")

    try:
        summary = generate_summary(sentences, top_n=5)
    except Exception as e:
        return {
            "document": pdf_path.name,
            "status": "failed",
            "error": f"Summarization failed: {str(e)}"
        }

    try:
        export_to_csv(
            pdf_path=str(pdf_path),
            summary_text=summary,
            entities=entities,
            timeline=timeline,
            sentences=sentences,
            output_dir=output_dir
        )
    except Exception as e:
        return {
            "document": pdf_path.name,
            "status": "failed",
            "error": f"CSV export failed: {str(e)}"
        }

    return {
        "document": pdf_path.name,
        "status": "processed",
        "duration_seconds": (datetime.utcnow() - start).total_seconds(),
        "out_put_dir": output_dir
    }
