import os
import pandas as pd
import logging
from uuid import uuid4
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from app.db.models import Proposal, ProposalMetadata, ProposalStatus
from app.services.embeddings import EmbeddingService
from app.core.vector_store import get_qdrant_client, COLLECTION_NAME
from qdrant_client.http import models

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

DATABASE_URL = os.environ.get("DATABASE_URL", "postgresql://admin:admin@localhost:5432/research_analyzer")
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def ingest_nsf_data(csv_path: str, chunk_size: int = 50):
    """
    Parse nsf_cleaned_dataset.csv in chunks.
    Save metadata to Postgres and compute embeddings for Qdrant.
    """
    if not os.path.exists(csv_path):
        logger.error(f"Dataset not found at {csv_path}")
        return

    logger.info("Initializing Embedding Service...")
    embedding_service = EmbeddingService()
    
    logger.info("Initializing Qdrant Client...")
    qdrant_client = get_qdrant_client()

    db = SessionLocal()
    
    try:
        logger.info(f"Starting ingestion from {csv_path} with chunk_size {chunk_size}")
        for chunk in pd.read_csv(csv_path, chunksize=chunk_size):
            vectors = []
            payloads = []
            
            for index, row in chunk.iterrows():
                # Extract fields with safe fallbacks
                abstract = str(row.get('abstract', ''))
                title = str(row.get('title', 'Untitled'))
                investigator = str(row.get('primary_investigator', 'Unknown'))
                amount = float(row.get('funding_amount', 0.0)) if pd.notna(row.get('funding_amount')) else 0.0
                institution = str(row.get('institution', 'Unknown'))
                domain = str(row.get('domain', 'Unknown'))
                
                tracking_id = f"NSF-{uuid4().hex[:8].upper()}"

                # 1. Save to PostgreSQL
                proposal = Proposal(
                    tracking_id=tracking_id,
                    title=title,
                    status=ProposalStatus.completed,
                    raw_text_path="HISTORICAL_NSF_DATA"
                )
                db.add(proposal)
                db.flush() # flush to get proposal.id

                metadata_record = ProposalMetadata(
                    proposal_id=proposal.id,
                    parsed_metadata={
                        "investigator": investigator,
                        "funding_amount": amount,
                        "institution": institution,
                        "domain": domain,
                        "abstract": abstract
                    }
                )
                db.add(metadata_record)
                
                # 2. Generate Embeddings
                text_to_embed = f"{title}. {abstract}"
                embedding_vector = embedding_service.generate_embeddings(text_to_embed)
                
                # 3. Prepare for Qdrant batch insert
                vectors.append(models.PointStruct(
                    id=proposal.id, # Using postgres proposal id as Qdrant ID for easy linkage
                    vector=embedding_vector,
                    payload={
                        "proposal_id": proposal.id,
                        "title": title,
                        "domain": domain,
                        "institution": institution
                    }
                ))
            
            # Commit Database chunk
            db.commit()
            
            # Upsert into Qdrant
            if vectors:
                qdrant_client.upsert(
                    collection_name=COLLECTION_NAME,
                    points=vectors
                )
            
            logger.info(f"Processed chunk of {len(vectors)} records.")
            
        logger.info("Data ingestion completed successfully.")

    except Exception as e:
        logger.error(f"Error during ingestion: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    dataset_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(__file__)))), "docs", "nsf_cleaned_dataset.csv")
    ingest_nsf_data(dataset_path)
