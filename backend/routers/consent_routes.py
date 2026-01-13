from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from routers.auth import get_current_user
import models

router = APIRouter(prefix="/api/consent", tags=["Consent"])

@router.get("/my-consents")
def get_my_consents(current_user = Depends(get_current_user), db: Session = Depends(get_db)):
    # Error prevention: check if user is actually a patient
    if current_user["role"] != "patient":
        return [] # Doctors don't have consent records where they are the patient

    patient = db.query(models.PatientProfile).filter(models.PatientProfile.user_id == current_user["id"]).first()
    
    if not patient:
        return []
    
    consents = db.query(models.Consent).filter(
        models.Consent.patient_id == patient.id,
        models.Consent.is_active == True
    ).all()
    
    result = []
    for c in consents:
        doctor = db.query(models.User).filter(models.User.id == c.staff_id).first()
        result.append({
            "id": c.id,
            "doctor_name": doctor.full_name if doctor else "Unknown",
            "doctor_email": doctor.email if doctor else "Unknown",
            "access_type": c.access_type
        })
    return result

@router.post("/revoke/{consent_id}")
def revoke_consent(consent_id: int, current_user = Depends(get_current_user), db: Session = Depends(get_db)):
    consent = db.query(models.Consent).filter(models.Consent.id == consent_id).first()
    if not consent:
        raise HTTPException(status_code=404, detail="Consent not found")
    
    consent.is_active = False
    db.commit()
    return {"message": "Access revoked successfully"}