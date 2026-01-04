# Usage Guide – Historical NLP Pipeline API

This document explains how to run and interact with the Historical Text Analysis NLP Pipeline using FastAPI.

---

## 1. Environment Setup

### Prerequisites

- Python 3.10+
- Virtual environment (recommended)

### Install Dependencies

```bash
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

---

## 2. Project Structure (Relevant Parts)

```
app/
├── main.py              # FastAPI entry point
├── api/
│   ├── __init__.py
│   └── routes.py        # API endpoints
├── utils/
│   ├── pdf_processor.py
│   ├── cleaner.py
│   ├── tokenizer.py
│   ├── ner_engine.py
│   ├── summarizer.py
│   ├── timeline.py
│   └── pipeline.py      # Orchestrates the NLP pipeline
```

---

## 3. Running the API Server

From the project root:

```bash
uvicorn app.main:app --reload
```

Server will be available at:

```
http://127.0.0.1:8000
```

Interactive API documentation:

```
http://127.0.0.1:8000/docs
```

---

## 4. API Endpoints

### POST `/analyze`

Analyze **one or multiple PDF documents**.

#### Request

- Multipart form-data
- Field name: `files`
- Accepts one or many `.pdf` files

#### Example using curl

```bash
curl -X POST "http://127.0.0.1:8000/analyze" \
  -F "files=@document1.pdf" \
  -F "files=@document2.pdf"
```

#### Processing Steps Per File

1. PDF → Markdown conversion
2. Text cleaning
3. NLP processing (spaCy)
4. Sentence segmentation
5. Named Entity Recognition
6. Timeline construction
7. Extractive summarization
8. CSV export

---

## 5. Output Location

For each uploaded PDF, outputs are written to:

```
data/output/<document_name>/
```

Generated files:

- `document_summary.csv`
- `entities.csv`
- `timeline.csv`

Each CSV includes the source document name for traceability.

---

## 6. Error Handling Behavior

The API includes basic error handling:

- Invalid file type → request rejected
- PDF parsing failure → file skipped with error message
- NLP processing failure → logged and reported

Errors for one document do **not** stop batch processing of others.

---

## 7. Notes for Evaluation or Extension

- No LLMs are used at any stage
- All processing steps are deterministic
- The API layer is optional; the pipeline can be run programmatically

The system is designed to be extended with additional analysis modules without modifying core NLP logic.

---

## 8. Stopping the Server

Press `CTRL + C` in the terminal running Uvicorn.

---

This usage guide is intended to allow evaluators to easily run and verify the pipeline behavior without inspecting internal implementation details.
