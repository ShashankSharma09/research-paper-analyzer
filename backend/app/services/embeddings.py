import logging
import torch
import numpy as np
from sentence_transformers import SentenceTransformer

logger = logging.getLogger(__name__)

class EmbeddingService:
    def __init__(self, model_name: str = "BAAI/bge-large-en-v1.5"):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        logger.info(f"Loading Embedding Model {model_name} on {self.device}")
        try:
            self.model = SentenceTransformer(model_name, device=self.device)
        except Exception as e:
            logger.error(f"Failed to load embedding model: {e}")
            raise e
            
    def generate_embeddings(self, text: str) -> list[float]:
        """
        Splits text into chunks, generates vector embeddings, and aggregates/averages 
        them to represent the entire proposal context.
        """
        if not text.strip():
            # Return zero vector of size 1024 (size of bge-large-en-v1.5)
            return [0.0] * 1024
            
        # Basic chunking: chunk by approximately 500 words to respect token limits
        words = text.split()
        chunk_size = 500
        chunks = [" ".join(words[i:i + chunk_size]) for i in range(0, len(words), chunk_size)]
        
        try:
            # Generate embeddings for all chunks
            chunk_embeddings = self.model.encode(chunks, normalize_embeddings=True)
            
            # Average the embeddings across chunks
            if len(chunks) > 1:
                averaged_embedding = np.mean(chunk_embeddings, axis=0)
                # Normalize the averaged embedding
                averaged_embedding = averaged_embedding / np.linalg.norm(averaged_embedding)
            else:
                averaged_embedding = chunk_embeddings[0]
                
            return averaged_embedding.tolist()
        except Exception as e:
            logger.error(f"Error generating embeddings: {e}")
            return [0.0] * 1024
