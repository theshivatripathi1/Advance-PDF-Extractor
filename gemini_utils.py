import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
BASE_URL = "https://generativelanguage.googleapis.com/v1beta/models"
MODEL = "gemini-2.5-flash"


def ask_gemini(context: str, question: str) -> str:
    if not API_KEY:
        return "Gemini API key not found."

    prompt = f"""
Answer strictly from the document text.
If not found, say: "Answer not found in the document."

Document:
{context}

Question:
{question}
"""

    payload = {
        "contents": [{"parts": [{"text": prompt}]}]
    }

    try:
        r = requests.post(
            f"{BASE_URL}/{MODEL}:generateContent?key={API_KEY}",
            json=payload,
            timeout=60
        )
        r.raise_for_status()
        return r.json()["candidates"][0]["content"]["parts"][0]["text"]
    except Exception as e:
        return f"Gemini error: {e}"
