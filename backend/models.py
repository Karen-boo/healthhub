from sqlalchemy import Column, String, DateTime, Enum, ForeignKey, Boolean, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func
import uuid

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    user_id = Column(String(50), primary_key=True, default=lambda: str(uuid.uuid4()))
    email = Column(String(100), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    role = Column(Enum("patient", "healthcare_worker", "admin"), nullable=False)
    is_verified = Column(Boolean, default=False)
    created_at = Column(DateTime, server_default=func.now())
    last_login = Column(DateTime, onupdate=func.now())

class Consent(Base):
    __tablename__ = "consents"
    consent_id = Column(String(50), primary_key=True, default=lambda: str(uuid.uuid4()))
    patient_id = Column(String(50), nullable=False) # PAT-XXXX from Registry
    facility_id = Column(String(50), nullable=False)
    consent_type = Column(Enum("view", "edit", "share"), nullable=False)
    granted_at = Column(DateTime, server_default=func.now())
    expires_at = Column(DateTime, nullable=True)
    revoked_at = Column(DateTime, nullable=True)
    granted_by = Column(String(50), ForeignKey("users.user_id"))
    purpose = Column(String(255))
    status = Column(String(20), default="active") # active, expired, revoked

class AccessLog(Base):
    __tablename__ = "access_logs"
    log_id = Column(String(50), primary_key=True, default=lambda: str(uuid.uuid4()))
    patient_id = Column(String(50))
    accessed_by = Column(String(50)) # worker_id
    facility_id = Column(String(50))
    action = Column(String(20)) # view, edit, share
    result = Column(Enum("allowed", "denied"))
    reason = Column(String(255), nullable=True)
    timestamp = Column(DateTime, server_default=func.now())
    ip_address = Column(String(45))

class HealthcareFacility(Base):
    __tablename__ = "facilities"
    facility_id = Column(String(50), primary_key=True) # e.g., FAC-001
    name = Column(String(100), nullable=False)
    facility_type = Column(String(50)) # hospital, clinic, pharmacy
    location = Column(String(100))