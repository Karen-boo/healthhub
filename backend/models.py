from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Boolean, Text
from sqlalchemy.orm import relationship
from database import Base
import datetime

# 1. USER TABLE FIRST (Parent)
class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(100), unique=True, index=True)
    role = Column(String(20)) 
    password_hash = Column(String(255))
    
    patient_profile = relationship("PatientProfile", back_populates="user", uselist=False)
    audit_logs = relationship("AuditLog", back_populates="user")

# 2. PATIENT PROFILE (References User)
class PatientProfile(Base):
    __tablename__ = "patients"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id")) # Ensure this is 'users.id'
    national_id = Column(String(20), unique=True, index=True)
    full_name = Column(String(100))
    clinical_records = Column(Text) 
    
    user = relationship("User", back_populates="patient_profile")
    consents = relationship("Consent", back_populates="patient")

# 3. CONSENT (References Patient and User)
class Consent(Base):
    __tablename__ = "consents"
    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id"))
    staff_id = Column(Integer, ForeignKey("users.id"))
    access_type = Column(String(20)) 
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    patient = relationship("PatientProfile", back_populates="consents")

# 4. AUDIT LOG (References User)
class AuditLog(Base):
    __tablename__ = "audit_logs"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    action = Column(String(255))
    resource_accessed = Column(String(100))
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

    user = relationship("User", back_populates="audit_logs")