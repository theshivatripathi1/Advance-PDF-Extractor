from fastapi import FastAPI, UploadFile, File, BackgroundTasks, HTTPException
import os
import json

# ✅ CORRECT
from backend.pdf_utils import process_pdf_and_store
from backend.gemini_utils import ask_gemini


app = FastAPI()

BASE_DIR = os.path.dirname(__file__)
TEXT_JSON = os.path.join(BASE_DIR, "storage", "extracted_text.json")


@app.post("/upload-pdf")
async def upload_pdf(
    file: UploadFile = File(...),
    background_tasks: BackgroundTasks = None
):
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files allowed")

    background_tasks.add_task(process_pdf_and_store, file)

    return {
        "status": "processing",
        "message": "PDF uploaded. OCR running in background."
    }


@app.post("/ask-question")
async def ask_question(payload: dict):
    question = payload.get("question")
    if not question:
        raise HTTPException(status_code=400, detail="Question missing")

    if not os.path.exists(TEXT_JSON):
        return {"answer": "Document is still being processed. Please wait."}

    with open(TEXT_JSON, "r", encoding="utf-8") as f:
        data = json.load(f)

    text = data.get("text", "").strip()
    if not text:
        return {"answer": "OCR finished but no readable text found."}

    return {"answer": ask_gemini(text, question)}
