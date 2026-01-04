"""
pipeline.py

Orchestrates the full NLP pipeline:
PDF -> Markdown -> Clean -> NLP -> NER -> Timeline -> Summary

This module produces the final structured analytical outputs
required by the practical exam.
"""

from pathlib import Path
from typing import Dict

from utils.pdf_processor import convert_pdf_to_markdown
from utils.cleaner import clean_text
from utils.tokenizer import get_spacy_doc, get_sentences
from utils.ner_engine import extract_named_entities
from utils.timeline import build_timeline
from utils.summarizer import generate_extractive_summary


def process_document(pdf_path: str, md_output_dir: str) -> Dict:
    """
    Runs the complete NLP pipeline on a single PDF document.

    Args:
        pdf_path (str): Path to the PDF file
        md_output_dir (str): Directory to store Markdown output

    Returns:
        Dict: Structured analysis results
    """

    # ---------- Step 1: PDF -> Markdown ----------
    markdown_text = convert_pdf_to_markdown(pdf_path, md_output_dir)

    # ---------- Step 2: Text Cleaning ----------
    cleaned_text = clean_text(markdown_text)

    # ---------- Step 3: NLP Processing ----------
    doc = get_spacy_doc(cleaned_text)

    # ---------- Step 4: Sentence Segmentation ----------
    sentences = get_sentences(doc)

    # ---------- Step 5: Named Entity Recognition ----------
    entities = extract_named_entities(doc)

    # ---------- Step 6: Timeline Construction ----------
    timeline = build_timeline(doc)

    # ---------- Step 7: Extractive Summarization ----------
    summary_text = generate_extractive_summary(sentences, top_n=5)

    return {
        "document_name": Path(pdf_path).name,
        "summary": summary_text,
        "entities": entities,
        "timeline": timeline,
        "sentence_count": len(sentences)
    }
