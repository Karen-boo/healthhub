from sqlalchemy import Column, Integer, String, DateTime, Boolean
from sqlalchemy.sql import func
from app.database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True)
    hashed_password = Column(String(255)) # Fixed column name
    role = Column(String(50)) # patient, doctor, admin
    national_id = Column(String(50), unique=True, nullable=True)

class AuditLog(Base):
    __tablename__ = "audit_logs"
    id = Column(Integer, primary_key=True, index=True)
    user_email = Column(String(255))
    action = Column(String(100))
    target_info = Column(String(255))
    timestamp = Column(DateTime(timezone=True), server_default=func.now())