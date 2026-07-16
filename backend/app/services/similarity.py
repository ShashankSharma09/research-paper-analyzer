import logging
from app.core.vector_store import get_qdrant_client, COLLECTION_NAME

logger = logging.getLogger(__name__)

def check_proposal_similarity(new_proposal_vector: list[float], limit: int = 5) -> dict:
    """
    Perform Cosine similarity search using new_proposal_vector.
    Formulate novelty assessment.
    """
    try:
        client = get_qdrant_client()
        search_result = client.search(
            collection_name=COLLECTION_NAME,
            query_vector=new_proposal_vector,
            limit=limit
        )

        similar_proposals = []
        max_similarity_score = 0.0

        for hit in search_result:
            score = hit.score
            if score > max_similarity_score:
                max_similarity_score = score
                
            similar_proposals.append({
                "id": hit.id,
                "score": score,
                "payload": hit.payload
            })

        is_high_duplicate_risk = max_similarity_score > 0.90
        
        # Novelty Score logic:
        # Novelty Score = (1.0 - max_similarity_score) * 100
        # Wait, if similarity goes negative (cosine theoretically can, but BGE embeddings generally are positive, bounded), clamp it
        max_score_clamped = max(0.0, min(1.0, max_similarity_score))
        novelty_score = (1.0 - max_score_clamped) * 100

        return {
            "similar_proposals": similar_proposals,
            "max_similarity_score": max_similarity_score,
            "novelty_score": round(novelty_score, 2),
            "high_duplicate_risk": is_high_duplicate_risk
        }
        
    except Exception as e:
        logger.error(f"Error checking proposal similarity: {e}")
        return {
            "similar_proposals": [],
            "max_similarity_score": 0.0,
            "novelty_score": 100.0,
            "high_duplicate_risk": False
        }
