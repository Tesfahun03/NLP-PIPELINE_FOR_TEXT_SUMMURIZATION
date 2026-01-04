from fastapi import APIRouter, UploadFile, File, HTTPException
from pathlib import Path
import shutil
import uuid

from app.utils.pipeline import process_document

router = APIRouter(prefix="/api", tags=["NLP Pipeline"])

BASE_OUTPUT_DIR = Path("data/output")
BASE_UPLOAD_DIR = Path("data/raw_data")

BASE_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
BASE_UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


@router.post("/process/pdf")
def process_single_pdf(file: UploadFile = File(...)):
    if not file.filename or not file.filename.endswith(".pdf"):
        raise HTTPException(
            status_code=400, detail="Invalid or missing PDF file")

    try:
        request_id = uuid.uuid4().hex
        pdf_path = BASE_UPLOAD_DIR / f"{request_id}_{file.filename}"

        with pdf_path.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        output_dir = BASE_OUTPUT_DIR / pdf_path.stem

        result = process_document(str(pdf_path), str(output_dir))

        if result.get("status") != "processed":
            raise HTTPException(status_code=500, detail=result)

        return result

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Unexpected server error: {str(e)}"
        )


@router.post("/process/pdfs")
def process_multiple_pdfs(files: list[UploadFile] = File(...)):
    if not files:
        raise HTTPException(status_code=400, detail="No files uploaded")

    results = []

    for file in files:
        if not file.filename or not file.filename.endswith(".pdf"):
            results.append({
                "document": file.filename,
                "status": "skipped",
                "error": "Invalid PDF file"
            })
            continue

        try:
            request_id = uuid.uuid4().hex
            pdf_path = BASE_UPLOAD_DIR / f"{request_id}_{file.filename}"

            with pdf_path.open("wb") as buffer:
                shutil.copyfileobj(file.file, buffer)

            output_dir = BASE_OUTPUT_DIR / pdf_path.stem
            result = process_document(str(pdf_path), str(output_dir))
            results.append(result)

        except Exception as e:
            results.append({
                "document": file.filename,
                "status": "failed",
                "error": str(e)
            })

    return {
        "processed_documents": len(results),
        "results": results
    }
