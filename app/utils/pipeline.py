from pathlib import Path
from datetime import datetime
import logging

from tokenizer import get_spacy_doc, get_sentences
from pdf_processor import document_to_markdown
from ner_engine import extract_named_entities
from summarizer import generate_summary
from cleaner import clean_markdown_text
from timeline import build_timeline
from pipeline import export_to_csv

logger = logging.getLogger(__name__)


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
        "duration_seconds": (datetime.utcnow() - start).total_seconds()
    }
