📄 PDF Document Question Answering System
🚀 Project Overview

This project is a PDF Document Question Answering (QA) system that allows users to upload PDF files, automatically extract their textual content using OCR, store the processed text, and ask questions based on the document content. The entire processing pipeline is fully automated—no manual “process” button is required after upload.

The backend is built using FastAPI, and OCR is handled using PaddleOCR / PaddleX, chosen for their accuracy and stability on scanned and image-based PDFs.

🧠 Key Features

📤 Upload PDF files via API

🔄 Automatic PDF-to-image conversion

🔍 High-accuracy OCR using PaddleOCR

🧾 Text extraction and storage

🤖 Question answering using LLM (Gemini / OpenAI-ready)

🧩 Modular and scalable backend architecture

🖥️ Windows-compatible setup

pdf_document_qa/
│
├── backend/
│   ├── __init__.py
│   ├── main.py            # FastAPI entry point
│   ├── pdf_utils.py       # PDF processing logic
│   ├── ocr_engine.py      # OCR implementation (PaddleOCR)
│   ├── gemini_utils.py    # LLM-based QA logic
│   ├── storage/           # Extracted text & temp files
│   └── __pycache__/
│
├── venv/                  # Virtual environment
├── requirements.txt       # Project dependencies
├── README.md              # Project documentation
└── .env                   # Environment variables (API keys)


⚙️ Technology Stack

Backend: FastAPI

OCR Engine: PaddleOCR + PaddleX

PDF Processing: pdf2image

Image Handling: OpenCV, Pillow

LLM Integration: Gemini / OpenAI-compatible

Language: Python 3.10

Server: Uvicorn

🔍 Why PaddleOCR (Not Tesseract)?

Tesseract OCR was initially tested but later abandoned due to:

Poor accuracy on scanned PDFs

Complex Windows setup

Image preprocessing instability

Inconsistent results

PaddleOCR was selected because it provides:

Higher OCR accuracy

Better handling of scanned documents

Active maintenance and modern architecture

Seamless integration with PaddleX


🛠️ Installation & Setup
1️⃣ Create Virtual Environment
python -m venv venv
venv\Scripts\activate

2️⃣ Install Dependencies
pip install --upgrade pip
pip install -r requirements.txt


⚠️ Important:
numpy==1.24.4 is required to avoid PaddleX dependency conflicts.

Always run the server from the project root directory:

python -m uvicorn backend.main:app --reload


Server will start at:

http://127.0.0.1:8000

📡 API Workflow
Upload PDF

Endpoint automatically processes PDF

Converts pages to images

Runs OCR

Stores extracted text

Ask Questions

Questions are answered using extracted document content

Powered by LLM (Gemini/OpenAI)



⚠️ Common Issues & Solutions
❌ ModuleNotFoundError

✅ Always:

Run Uvicorn from project root

Keep backend/__init__.py

Use relative imports inside backend (from .ocr_engine import ...)

❌ Dependency Conflicts

✅ Fix:

Use fresh virtual environment

Use numpy==1.24.4

Avoid mixing global Python packages



✅ Final Outcome

After resolving:

Import path issues

Virtual environment conflicts

Dependency mismatches

OCR engine selection

The system now:

Successfully processes PDFs

Extracts text reliably

Supports question answering

Runs stably on Windows






📌 Future Enhancements

Frontend UI (Streamlit / React)

Vector database integration

Multi-document QA

Cloud deployment

Authentication & rate limiting





🏁 Conclusion

This project demonstrates a robust, production-ready PDF OCR + QA backend, emphasizing correct Python packaging, clean architecture, and reliable OCR processing. It serves as a strong foundation for document intelligence applications.