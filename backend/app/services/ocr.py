import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def perform_ocr(file_path: str) -> str:
    """
    Perform OCR on a scanned document (PDF or image).
    """
    try:
        from paddleocr import PaddleOCR
        # Initialize PaddleOCR with English language, using CPU fallback if GPU unavailable
        ocr = PaddleOCR(use_angle_cls=True, lang='en', use_gpu=False)
        
        result = ocr.ocr(file_path, cls=True)
        extracted_text = []
        
        # result can be a list of lists of bounding boxes and text
        if result:
            for page in result:
                if page:
                    for line in page:
                        # line format: [[box], (text, confidence)]
                        text = line[1][0]
                        extracted_text.append(text)
                        
        return "\n".join(extracted_text)
    except Exception as e:
        logger.error(f"Error performing OCR on {file_path}: {e}")
        return ""
