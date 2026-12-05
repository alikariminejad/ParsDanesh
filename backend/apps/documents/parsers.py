import logging
import fitz
from docx import Document

logger = logging.getLogger(__name__)

def extract_text_from_pdf(file_path: str) -> list[dict]:
    try:
        pdf_document = fitz.open(file_path)

        pdf_list = []
        for page_num in range(pdf_document.page_count):
            page = pdf_document.load_page(page_num)
            text = page.getText()
            pdf_list.append({"page_number":page_num + 1, "text":text})
        pdf_document.close()
        return pdf_list
    except Exception as e:
        logger.error(f"Failed to parse PDF: {e}")
        return []

def extract_text_from_docx(file_path: str) -> list[dict]:
    try:
        document = Document(file_path)
        full_text = []
        for paragraph in document.paragraphs:
            full_text.append(paragraph.text)
        docx_list = [{"page_number":1, "text": '\n'.join(full_text)}]
        return docx_list
    except Exception as e:
        logger.error(f"Failed to parse DOCX: {e}")
        return []

def parse_document(file_path: str, file_type: str) -> list[dict]:
    if file_type == "pdf":
        return extract_text_from_pdf(file_path)
    elif file_type == "docx":
        return extract_text_from_docx(file_path)
    return []