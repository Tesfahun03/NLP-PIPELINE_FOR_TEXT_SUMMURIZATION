"""
Performs text cleaning and normalization on Markdown-extracted documents.

This step removes artifacts introduced during PDF-to-Markdown conversion
while preserving linguistic signals required for downstream NLP tasks
such as Named Entity Recognition and timeline construction.
"""

import re


def clean_markdown_text(text: str) -> str:
    """
    Cleans Markdown text by removing structural artifacts and normalizing whitespace.

    Args:
        text (str): Raw Markdown text extracted from PDF.

    Returns:
        str: Cleaned plain text suitable for NLP processing.
    """
    print('cleaning markdown text for extra spaces and unwanted characters..')
    # 1. Remove Markdown headers (##, ###, etc.)
    text = re.sub(r"#+\s*", "", text)

    # 2. Remove horizontal rules (---)
    text = re.sub(r"\n-{3,}\n", "\n", text)

    # 3. Remove excessive newlines
    text = re.sub(r"\n{3,}", "\n\n", text)

    # 4. Remove non-printable characters
    text = re.sub(r"[^\x20-\x7E\n]", "", text)

    # 5. Normalize whitespace
    text = re.sub(r"[ \t]+", " ", text)

    # 6. Strip leading/trailing whitespace
    text = text.strip()

    return text
