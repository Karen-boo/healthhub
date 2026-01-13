from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from .auth import get_current_user # Note the dot if it's in the same folder
import models

router = APIRouter(prefix="/consent", tags=["Consent"])

@router.post("/grant")
def grant_consent(staff_email: str, type: str, current_user = Depends(get_current_user), db: Session = Depends(get_db)):
    staff = db.query(models.User).filter(models.User.email == staff_email).first()
    patient = db.query(models.PatientProfile).filter(models.PatientProfile.user_id == current_user["id"]).first()
    
    new_consent = models.Consent(
        patient_id=patient.id,
        staff_id=staff.id,
        access_type=type
    )
    db.add(new_consent)
    db.commit()
    return {"message": f"Access '{type}' granted to {staff_email}"}

@router.post("/revoke/{consent_id}")
def revoke_consent(consent_id: int, db: Session = Depends(get_db)):
    consent = db.query(models.Consent).filter(models.Consent.id == consent_id).first()
    consent.is_active = False
    db.commit()
    return {"message": "Access revoked successfully"}