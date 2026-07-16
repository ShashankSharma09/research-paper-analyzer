import logging
import spacy
from collections import Counter

logger = logging.getLogger(__name__)

class TopicExtractionService:
    def __init__(self):
        try:
            self.nlp = spacy.load("en_core_web_sm")
        except OSError:
            logger.warning("Spacy model 'en_core_web_sm' not found. It should be downloaded using `python -m spacy download en_core_web_sm`")
            self.nlp = None

    def extract_topics(self, text: str) -> dict:
        """
        Extract technical keywords and primary research topics from text.
        """
        if not self.nlp or not text.strip():
            return {"keywords": [], "clusters": {}}

        # Process a truncated chunk to save time, topic keywords usually appear early
        doc = self.nlp(text[:10000])
        
        # Tokenize text and filter out stop words, punctuation, and common phrases
        words = [
            token.lemma_.lower() for token in doc 
            if not token.is_stop and not token.is_punct and token.is_alpha and len(token.lemma_) > 2
        ]
        
        # Simple term frequency for keywords (Mock for TF-IDF / KeyBERT)
        word_freq = Counter(words)
        top_10_keywords = [word for word, freq in word_freq.most_common(10)]
        
        # Group keywords into thematic clusters (Dummy clustering for structure)
        clusters = {
            "Theme A": top_10_keywords[:3],
            "Theme B": top_10_keywords[3:6],
            "Theme C": top_10_keywords[6:]
        }
        
        return {
            "keywords": top_10_keywords,
            "clusters": clusters
        }

topic_service = TopicExtractionService()

def extract_topics(text: str) -> dict:
    return topic_service.extract_topics(text)
