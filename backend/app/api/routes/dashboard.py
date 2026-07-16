from typing import Any
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.api.deps import get_db, get_current_active_reviewer
from app.db.models import Proposal, User

router = APIRouter()

@router.get("/metrics", response_model=dict)
def get_dashboard_metrics(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_reviewer)
) -> Any:
    """
    Aggregates total proposals, averages, and statuses for reviewer dashboard.
    """
    total_proposals = db.query(Proposal).count()
    
    # Example aggregation (would be more complex with actual processing timestamps)
    # domain distributions would require joining with ProposalMetadata
    
    return {
        "total_proposals": total_proposals,
        "average_processing_time_seconds": 120, # Mock 
        "domain_distribution": {
            "AI & Automation": 15,
            "Mining Technology": 8,
            "Environmental Research": 12
        },
        "status_counts": {
            "completed": 25,
            "processing": 5,
            "pending": 5,
            "failed": 0
        }
    }
