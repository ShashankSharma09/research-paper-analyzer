import os
import shutil
from typing import Any
from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from sqlalchemy.orm import Session
from uuid import uuid4

from app.api.deps import get_db, get_current_user, get_current_active_reviewer
from app.db.models import Proposal, ProposalStatus, ProposalMetadata, User
from app.tasks.proposal_tasks import process_proposal_task

router = APIRouter()

UPLOAD_DIR = "/tmp/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload", response_model=dict)
def upload_proposal(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> Any:
    """
    Accepts file upload, creates a DB entry, and dispatches the Celery task.
    """
    if not file.filename.lower().endswith(('.pdf', '.docx', '.doc')):
        raise HTTPException(status_code=400, detail="Only PDF and DOCX files are supported.")
        
    tracking_id = f"PROP-{uuid4().hex[:8].upper()}"
    file_path = os.path.join(UPLOAD_DIR, f"{tracking_id}_{file.filename}")
    
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    proposal = Proposal(
        tracking_id=tracking_id,
        title=file.filename,
        status=ProposalStatus.pending,
        file_url=file_path
    )
    db.add(proposal)
    db.commit()
    db.refresh(proposal)
    
    # Dispatch Celery background task
    process_proposal_task.delay(proposal.id)
    
    return {
        "message": "Upload successful. Processing started.",
        "proposal_id": proposal.id,
        "tracking_id": proposal.tracking_id
    }

@router.get("/{id}/status", response_model=dict)
def get_proposal_status(
    id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> Any:
    proposal = db.query(Proposal).filter(Proposal.id == id).first()
    if not proposal:
        raise HTTPException(status_code=404, detail="Proposal not found")
        
    metadata = db.query(ProposalMetadata).filter(ProposalMetadata.proposal_id == id).first()
    
    return {
        "id": proposal.id,
        "tracking_id": proposal.tracking_id,
        "status": proposal.status.value,
        "metadata": metadata.parsed_metadata if metadata else None
    }

@router.get("/{id}/evaluation", response_model=dict)
def get_proposal_evaluation(
    id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_reviewer)
) -> Any:
    """
    Returns AI summaries, novelty scores, and financial risks for reviewers.
    """
    # For a full implementation, we'd fetch the EvaluationScore and ComplianceResult records here.
    # Currently returning placeholders matching DB schema requirements.
    proposal = db.query(Proposal).filter(Proposal.id == id).first()
    if not proposal:
        raise HTTPException(status_code=404, detail="Proposal not found")
        
    return {
        "id": proposal.id,
        "tracking_id": proposal.tracking_id,
        "evaluation_score": 85.0, # Mock evaluation
        "compliance_status": "Compliant",
        "financial_risk_score": 10.0,
        "ai_summary": "This proposal is highly innovative and adheres to all guidelines."
    }
