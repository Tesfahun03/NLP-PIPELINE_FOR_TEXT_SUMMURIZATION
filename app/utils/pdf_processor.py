import pymupdf.layout
import pymupdf4llm
import os
from pathlib import Path


def document_to_markdown(pdf_path):
    """
    Reads a PDF file and converts it into a Markdown formatted text string.

    Args:
        pdf_path (str): Path to the PDF file.
        output_folder (str): Folder path to save the Markdown output file.

    Returns:
        str: The Markdown text extracted from the PDF.
    """
    print('coverting pdf ot markdown..')
    md_text = pymupdf4llm.to_markdown(
        str(pdf_path),
        table_strategy="lines",
        use_ocr=True,
        write_images=True,
        # image_path=pdf_image_path,
        show_progress=True,
        header=False,
        footer=False
    )
    pdf_path = Path(pdf_path)
    current = os.getcwd()
    output = f'data/md_data/{pdf_path.name.replace(".pdf", ".md")}'
    
    destination = os.path.join(current, output)
    destination = Path(destination)
   
    with open(destination, 'wb') as file:
        file.write(md_text.encode())

    return md_text
