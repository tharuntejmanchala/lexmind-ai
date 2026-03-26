from fastapi import APIRouter, UploadFile, File
from app.workers.celery_worker import process_case_pdf
from app.storage.mongodb import db
from app.document.parser import parse_pdf_from_bytes
import uuid
from datetime import datetime

router = APIRouter()

@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    """Uploads a PDF judgment and triggers the background agentic pipeline."""
    case_id = f"case-{uuid.uuid4().hex[:8]}"
    pdf_bytes = await file.read()
    
    raw_text = parse_pdf_from_bytes(pdf_bytes)
    
    doc = {
        "case_id": case_id,
        "source_url": file.filename,
        "status": "pending",
        "created_at": datetime.utcnow()
    }
    await db.cases.insert_one(doc)
    
    # Dispatch string text to Celery to avoid JSON serialization error
    task = process_case_pdf.delay(case_id, raw_text[:30000])
    
    return {"case_id": case_id, "task_id": task.id, "message": "Document ingestion started."}
