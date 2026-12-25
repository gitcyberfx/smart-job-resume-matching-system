from io import BytesIO
from pypdf import PdfReader
from docx import Document

def extract_resume_text(filename: str, content: bytes) -> str:
    name=filename.lower()
    if name.endswith(".pdf"):
        reader=PdfReader(BytesIO(content))
        return "\n".join(page.extract_text() or "" for page in reader.pages).strip()
    if name.endswith(".docx"):
        doc=Document(BytesIO(content))
        return "\n".join(p.text for p in doc.paragraphs).strip()
    raise ValueError("Upload a PDF or DOCX file.")
