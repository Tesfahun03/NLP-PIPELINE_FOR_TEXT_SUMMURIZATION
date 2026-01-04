"""
pipeline.py

Orchestrates the full NLP pipeline:
PDF -> Markdown -> Clean -> NLP -> NER -> Timeline -> Summary

This module produces the final structured analytical outputs
required by the practical exam.
"""

from pathlib import Path
from typing import Dict
import os
from pdf_processor import document_to_markdown
from cleaner import clean_markdown_text
from tokenizer import get_spacy_doc, get_sentences
from ner_engine import extract_named_entities
from timeline import build_timeline
from summarizer import generate_summary
import pandas as pd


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


def process_document(pdf_path: str, output: str) -> Dict:
    """
    Runs the complete NLP pipeline on a single PDF document.

    Args:
        pdf_path (str): Path to the PDF file
        output (str): Directory to store  output of processed documents

    Returns:
        CSV: Structured analysis results
    """

    # ---------- Step 1: PDF -> Markdown ----------
    markdown_text = document_to_markdown(pdf_path)

    # ---------- Step 2: Text Cleaning ----------
    cleaned_text = clean_markdown_text(markdown_text)

    # ---------- Step 3: NLP Processing ----------
    doc = get_spacy_doc(cleaned_text)

    # ---------- Step 4: Sentence Segmentation ----------
    sentences = get_sentences(doc)

    # ---------- Step 5: Named Entity Recognition ----------
    entities = extract_named_entities(doc)

    # ---------- Step 6: Timeline Construction ----------
    timeline = build_timeline(doc)

    # ---------- Step 7: Extractive Summarization ----------
    summary_text = generate_summary(sentences, top_n=5)

    export_to_csv(
        pdf_path=pdf_path,
        summary_text=summary_text,
        entities=entities,
        timeline=timeline,
        sentences=sentences,
        output_dir=output
    )
    return {"status": "csv exported", "document": Path(pdf_path).name}


current = os.getcwd()
pdf = '../../data/raw_data/ancient_classical_period.pdf'
output = '../../data/output/'

out_dir = os.path.join(current, output)
pp = os.path.join(current, pdf)

result = process_document(pp, out_dir)
print(result)
