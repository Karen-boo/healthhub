from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import List, Optional

# --- AUTHENTICATION SCHEMAS ---
class UserLogin(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str
    role: str
    email: str

# --- MEDICAL RECORD SCHEMAS ---
class RecordBase(BaseModel):
    diagnosis: str
    notes: str

class RecordCreate(RecordBase):
    pass

class Record(RecordBase):
    id: int
    patient_id: int
    created_at: datetime

    class Config:
        from_attributes = True

# --- CONSENT SCHEMAS (Sarah & James Story) ---
class ConsentBase(BaseModel):
    facility_name: str
    access_type: str  # e.g., "view", "edit", "share"
    is_active: bool = True

class ConsentCreate(ConsentBase):
    patient_id: int

class Consent(ConsentBase):
    id: int
    patient_id: int
    last_accessed: Optional[datetime] = None

    class Config:
        from_attributes = True

# --- AUDIT LOG SCHEMAS (Mary Story) ---
class AuditLogBase(BaseModel):
    user_email: str
    action: str
    target_info: str

class AuditLog(AuditLogBase):
    id: int
    timestamp: datetime

    class Config:
        from_attributes = True

# --- PATIENT SEARCH SCHEMAS (James Story) ---
class PatientSearchResponse(BaseModel):
    id: int
    full_name: str
    national_id: str
    consent_status: str
    records: List[Record] = []