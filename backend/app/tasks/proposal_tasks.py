import logging
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv

from app.core.celery_app import celery_app
from app.db.models import Proposal, ProposalStatus, ProposalMetadata
from app.services.parser import parse_document

load_dotenv()
logger = logging.getLogger(__name__)

DATABASE_URL = os.environ.get("DATABASE_URL", "postgresql://admin:admin@localhost:5432/research_analyzer")
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@celery_app.task(bind=True, name="app.tasks.proposal_tasks.process_proposal_task")
def process_proposal_task(self, proposal_id: int):
    """
    Background task to process an uploaded proposal.
    1. Update status to 'processing'
    2. Execute parser/OCR
    3. Save text path and metadata
    4. Update status to 'completed'
    """
    db = SessionLocal()
    try:
        proposal = db.query(Proposal).filter(Proposal.id == proposal_id).first()
        if not proposal:
            logger.error(f"Proposal {proposal_id} not found in DB.")
            return False

        # 1. Update status to processing
        proposal.status = ProposalStatus.processing
        db.commit()

        # Check if file exists
        file_path = proposal.file_url # assuming file_url stores local path for now
        if not file_path or not os.path.exists(file_path):
            logger.error(f"File path for proposal {proposal_id} is invalid: {file_path}")
            proposal.status = ProposalStatus.failed
            db.commit()
            return False

        # 2. Execute parser/OCR
        logger.info(f"Starting parsing for proposal {proposal_id} at {file_path}")
        parsed_data = parse_document(file_path)

        # 3. Save parsed text path and metadata
        # We simulate saving raw text to a file system and storing the path
        raw_text_path = f"/tmp/parsed_proposal_{proposal_id}.txt"
        with open(raw_text_path, "w", encoding="utf-8") as f:
            f.write(parsed_data["raw_text"])
            
        proposal.raw_text_path = raw_text_path
        
        metadata_record = ProposalMetadata(
            proposal_id=proposal.id,
            parsed_metadata={
                "pdf_metadata": parsed_data["metadata"],
                "tables_count": len(parsed_data["tables"])
            }
        )
        db.merge(metadata_record)

        # 4. Update status to completed
        proposal.status = ProposalStatus.completed
        db.commit()
        
        logger.info(f"Proposal {proposal_id} processing completed successfully.")
        return True

    except Exception as e:
        logger.error(f"Error processing proposal {proposal_id}: {e}")
        # Re-fetch or rollback to set failed status safely
        db.rollback()
        proposal = db.query(Proposal).filter(Proposal.id == proposal_id).first()
        if proposal:
            proposal.status = ProposalStatus.failed
            db.commit()
        raise e
    finally:
        db.close()
