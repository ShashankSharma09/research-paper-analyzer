import os
import logging
from typing import Dict, Any
from app.services.ocr import perform_ocr

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def extract_pdf_data(file_path: str) -> Dict[str, Any]:
    """Extract text and metadata using PyMuPDF."""
    import fitz  # PyMuPDF
    
    text = ""
    metadata = {}
    try:
        doc = fitz.open(file_path)
        metadata = doc.metadata
        metadata['page_count'] = len(doc)
        
        for page in doc:
            text += page.get_text()
            
        doc.close()
    except Exception as e:
        logger.error(f"Error reading PDF {file_path}: {e}")
        
    return {"text": text, "metadata": metadata}

def extract_docx_data(file_path: str) -> Dict[str, Any]:
    """Extract text from DOCX."""
    import docx2txt
    
    try:
        text = docx2txt.process(file_path)
        return {"text": text, "metadata": {}}
    except Exception as e:
        logger.error(f"Error reading DOCX {file_path}: {e}")
        return {"text": "", "metadata": {}}

def extract_tables(file_path: str) -> list:
    """Extract tables using docling (mock integration for structured elements)."""
    try:
        # Placeholder for docling/camelot table extraction logic
        # Actual implementation would depend on the specific table extractor structure
        return []
    except Exception as e:
        logger.error(f"Error extracting tables from {file_path}: {e}")
        return []

def parse_document(file_path: str) -> dict:
    """
    Main parser service logic.
    """
    result = {
        "raw_text": "",
        "metadata": {},
        "tables": []
    }
    
    _, ext = os.path.splitext(file_path.lower())
    
    # Extract text & metadata
    if ext == ".pdf":
        data = extract_pdf_data(file_path)
        result["raw_text"] = data["text"]
        result["metadata"] = data["metadata"]
    elif ext in [".docx", ".doc"]:
        data = extract_docx_data(file_path)
        result["raw_text"] = data["text"]
        result["metadata"] = data["metadata"]
        
    # Check if text length is near-zero (indicating scanned document)
    if len(result["raw_text"].strip()) < 50 and ext == ".pdf":
        logger.info(f"Extracted text too short. Triggering OCR for {file_path}")
        ocr_text = perform_ocr(file_path)
        if ocr_text:
            result["raw_text"] = ocr_text

    # Extract tables
    result["tables"] = extract_tables(file_path)
    
    return result
