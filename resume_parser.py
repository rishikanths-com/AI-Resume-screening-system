
import re
from pypdf import PdfReader


def extract_text_from_pdf(pdf_file):
    reader = PdfReader(pdf_file)

    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    return text


def extract_email(text):
    email = re.search(
        r'[\w\.-]+@[\w\.-]+\.\w+',
        text
    )

    return email.group(0) if email else "Not Found"


def extract_phone(text):
    phone = re.search(
        r'\b[6-9]\d{9}\b',
        text
    )

    return phone.group(0) if phone else "Not Found"

def extract_name(text):

    lines = [
        line.strip()
        for line in text.split("\n")
        if line.strip()
    ]

    for line in lines[:5]:

        if "@" not in line and not any(
            char.isdigit() for char in line
        ):
            if len(line.split()) <= 4:
                return line

    return "Not Found"

