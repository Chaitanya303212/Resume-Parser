import pdfplumber
from docx import Document
import os
from PIL import Image
import pytesseract


def extract_pdf_text(pdf_path):

    text = ""

    with pdfplumber.open(pdf_path) as pdf:

        for page in pdf.pages:

            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    return text


def extract_docx_text(docx_path):

    doc = Document(docx_path)

    text = "\n".join(
        para.text
        for para in doc.paragraphs
    )

    return text


def extract_text(file_path):

    ext = os.path.splitext(
        file_path
    )[1].lower()

    if ext == ".pdf":
        return extract_pdf_text(file_path)

    elif ext == ".docx":
        return extract_docx_text(file_path)

    elif ext in [
        ".png",
        ".jpg",
        ".jpeg"
    ]:
        return extract_image_text(file_path)

    else:
        raise ValueError(
            f"Unsupported file type: {ext}"
        )
    
    
def extract_image_text(image_path):

    image = Image.open(image_path)

    text = pytesseract.image_to_string(
        image
    )

    return text