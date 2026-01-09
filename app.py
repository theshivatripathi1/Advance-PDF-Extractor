import streamlit as st
import requests

BACKEND_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="PDF Document Q&A", layout="centered")
st.title("📄 PDF Document Q&A")

if "pdf_uploaded" not in st.session_state:
    st.session_state.pdf_uploaded = False

if "filename" not in st.session_state:
    st.session_state.filename = None


st.header("Upload PDF")

uploaded_file = st.file_uploader("Choose a PDF file", type=["pdf"])

if uploaded_file and not st.session_state.pdf_uploaded:
    with st.spinner("Uploading PDF… OCR running in background"):
        response = requests.post(
            f"{BACKEND_URL}/upload-pdf",
            files={"file": uploaded_file},
            timeout=30
        )

        if response.status_code == 200:
            st.session_state.pdf_uploaded = True
            st.session_state.filename = uploaded_file.name
            st.success("PDF uploaded. OCR is processing.")
        else:
            st.error("Upload failed")

if st.session_state.pdf_uploaded:
    st.info(f"Active document: {st.session_state.filename}")

st.divider()

st.header("Ask Question")

question = st.text_input("Enter your question")

if st.button("Ask"):
    if not question.strip():
        st.warning("Enter a question")
    else:
        response = requests.post(
            f"{BACKEND_URL}/ask-question",
            json={"question": question},
            timeout=120
        )
        st.write(response.json()["answer"])
