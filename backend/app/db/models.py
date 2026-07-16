import enum
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, JSON, ForeignKey, Float, Enum
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

class UserRole(str, enum.Enum):
    administrator = "administrator"
    evaluator = "evaluator"
    domain_expert = "domain_expert"
    funding_authority = "funding_authority"

class ProposalStatus(str, enum.Enum):
    pending = "pending"
    processing = "processing"
    completed = "completed"
    failed = "failed"

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    role = Column(Enum(UserRole), nullable=False, default=UserRole.evaluator)

class Proposal(Base):
    __tablename__ = "proposals"

    id = Column(Integer, primary_key=True, index=True)
    tracking_id = Column(String, unique=True, index=True, nullable=False)
    title = Column(String, nullable=True)
    status = Column(Enum(ProposalStatus), default=ProposalStatus.pending, nullable=False)
    raw_text_path = Column(String, nullable=True)
    file_url = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    metadata_info = relationship("ProposalMetadata", back_populates="proposal", uselist=False)
    compliance = relationship("ComplianceResult", back_populates="proposal", uselist=False)
    evaluation = relationship("EvaluationScore", back_populates="proposal", uselist=False)

class ProposalMetadata(Base):
    __tablename__ = "proposal_metadata"

    proposal_id = Column(Integer, ForeignKey("proposals.id"), primary_key=True)
    parsed_metadata = Column(JSON, nullable=True)

    proposal = relationship("Proposal", back_populates="metadata_info")

class ComplianceResult(Base):
    __tablename__ = "compliance_results"

    proposal_id = Column(Integer, ForeignKey("proposals.id"), primary_key=True)
    status = Column(String, nullable=False)  # e.g., 'compliant' or 'violated'
    risk_score = Column(Float, nullable=False, default=0.0)
    violations = Column(JSON, nullable=True)

    proposal = relationship("Proposal", back_populates="compliance")

class EvaluationScore(Base):
    __tablename__ = "evaluation_scores"

    proposal_id = Column(Integer, ForeignKey("proposals.id"), primary_key=True)
    total_score = Column(Float, nullable=False, default=0.0)
    parameter_scores = Column(JSON, nullable=True)  # technical, innovation, impact, etc.
    confidence_score = Column(Float, nullable=False, default=0.0)

    proposal = relationship("Proposal", back_populates="evaluation")

class AuditLog(Base):
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    action = Column(String, nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow)
    metadata_info = Column(JSON, nullable=True)  # Renamed from metadata to avoid naming collisions with sqlalchemy MetaData
