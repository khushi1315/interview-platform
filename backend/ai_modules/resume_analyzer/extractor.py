import pdfplumber
import PyPDF2
import re
from typing import Dict, Any
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def extract_text_from_pdf(pdf_content: bytes) -> str:
    """Extract text from PDF using pdfplumber"""
    try:
        # Try with pdfplumber first
        with pdfplumber.open(BytesIO(pdf_content)) as pdf:
            text = ""
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n\n"

            # Clean up text
            text = re.sub(r'\s+', ' ', text)
            text = text.strip()

            logger.info(f"Extracted {len(text)} characters from PDF")
            return text
    except Exception as e:
        logger.warning(f"pdfplumber failed, trying PyPDF2: {e}")

        # Fallback to PyPDF2
        try:
            pdf_reader = PyPDF2.PdfReader(BytesIO(pdf_content))
            text = ""
            for page in pdf_reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n\n"

            # Clean up text
            text = re.sub(r'\s+', ' ', text)
            text = text.strip()

            logger.info(f"Extracted {len(text)} characters from PDF using PyPDF2")
            return text
        except Exception as e2:
            logger.error(f"Failed to extract text from PDF with both methods: {e2}")
            raise Exception("Could not extract text from PDF")