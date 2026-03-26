import fitz

def parse_pdf_from_bytes(pdf_bytes: bytes) -> str:
    """Extracts text from a raw PDF byte stream using PyMuPDF."""
    doc = fitz.open(stream=pdf_bytes, filetype="pdf")
    text = ""
    for page in doc:
        text += page.get_text() + "\n"
    return text.strip()
