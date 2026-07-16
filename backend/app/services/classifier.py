import logging
from transformers import pipeline

logger = logging.getLogger(__name__)

TARGET_DOMAINS = [
    "Mining Technology",
    "Safety & Sustainability",
    "AI & Automation",
    "Environmental Research",
    "Energy Optimization",
    "Resource Management"
]

class DomainClassifierService:
    def __init__(self):
        logger.info("Initializing zero-shot classification model for domain classification")
        try:
            # Using a smaller fast model like facebook/bart-large-mnli for zero-shot
            # Could also use a specific modernBERT model if provided
            self.classifier = pipeline("zero-shot-classification", model="facebook/bart-large-mnli")
        except Exception as e:
            logger.error(f"Failed to load classifier model: {e}")
            self.classifier = None

    def classify_proposal(self, text: str) -> dict:
        """
        Classifies proposal text into the six target domains.
        Returns confidence scores.
        """
        if not self.classifier or not text.strip():
            return {domain: 0.0 for domain in TARGET_DOMAINS}

        # Truncate text to avoid model length limit errors
        text_truncated = text[:2000]

        try:
            result = self.classifier(text_truncated, TARGET_DOMAINS)
            labels = result['labels']
            scores = result['scores']
            
            # Map back to dict
            classification_result = {label: score for label, score in zip(labels, scores)}
            return classification_result
        except Exception as e:
            logger.error(f"Error classifying proposal: {e}")
            return {domain: 0.0 for domain in TARGET_DOMAINS}

classifier_service = DomainClassifierService()

def classify_proposal(text: str) -> dict:
    return classifier_service.classify_proposal(text)
