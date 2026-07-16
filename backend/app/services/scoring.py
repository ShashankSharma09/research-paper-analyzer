import logging

logger = logging.getLogger(__name__)

# Weighted parameters mapping
SCORING_WEIGHTS = {
    "Innovation level": 0.25,
    "Methodology": 0.20,
    "Technical feasibility": 0.15,
    "Research impact": 0.15,
    "Scalability": 0.10,
    "Budget appropriateness": 0.15
}

def evaluate_scoring(parsed_data: dict, similarity_metrics: dict = None) -> dict:
    """
    Evaluate proposal against weighted criteria.
    Returns score breakdown, confidence score, and reasons.
    """
    logger.info("Starting automated proposal scoring engine.")
    
    # In a fully fleshed out system, we would parse sections and match with guidelines
    # Here we mock the individual scores based on the structural presence and basic heuristics
    
    raw_text = parsed_data.get("raw_text", "").lower()
    
    # Simple heuristics for section scores (0 to 100)
    section_scores = {
        "Innovation level": 80.0 if "innovation" in raw_text or "novel" in raw_text else 60.0,
        "Methodology": 85.0 if "methodology" in raw_text or "approach" in raw_text else 55.0,
        "Technical feasibility": 75.0 if "feasibility" in raw_text or "technical" in raw_text else 50.0,
        "Research impact": 90.0 if "impact" in raw_text or "outcome" in raw_text else 60.0,
        "Scalability": 70.0 if "scale" in raw_text or "expand" in raw_text else 40.0,
        "Budget appropriateness": 85.0 if "budget" in raw_text or "cost" in raw_text else 50.0
    }
    
    # If it's a high duplicate risk, slash innovation score
    if similarity_metrics and similarity_metrics.get("high_duplicate_risk", False):
        section_scores["Innovation level"] = max(0.0, section_scores["Innovation level"] - 40.0)

    # Calculate weighted total score
    total_score = 0.0
    for key, weight in SCORING_WEIGHTS.items():
        total_score += section_scores[key] * weight
        
    # Confidence score based on text length parsing quality
    confidence_score = min(100.0, len(raw_text) / 50.0) if raw_text else 0.0
    
    evaluation_reasons = {
        "Innovation level": "Adequate novelty detected." if section_scores["Innovation level"] > 70 else "Lacks distinct innovative phrasing or high duplicate risk.",
        "Methodology": "Strong structural methodology found." if section_scores["Methodology"] > 70 else "Methodology section weak or missing.",
    }
    
    return {
        "total_score": round(total_score, 2),
        "parameter_scores": section_scores,
        "confidence_score": round(confidence_score, 2),
        "evaluation_reasons": evaluation_reasons
    }
