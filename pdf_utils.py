import os
import json
# ✅ CORRECT
from backend.ocr_engine import extract_text_from_pdf_bytes


BASE_DIR = os.path.dirname(__file__)
STORAGE_DIR = os.path.join(BASE_DIR, "storage")
TEMP_DIR = os.path.join(STORAGE_DIR, "temp_pages")
OUTPUT_JSON = os.path.join(STORAGE_DIR, "extracted_text.json")

os.makedirs(STORAGE_DIR, exist_ok=True)


def process_pdf_and_store(upload_file):
    pdf_bytes = upload_file.file.read()

    text = extract_text_from_pdf_bytes(pdf_bytes, TEMP_DIR)

    data = {
        "filename": upload_file.filename,
        "text": text,
        "error": "" if text.strip() else "OCR ran but no text extracted"
    }

    with open(OUTPUT_JSON, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    return data
