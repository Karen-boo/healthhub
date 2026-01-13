from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from routers.auth import get_current_user
from database import get_db
import models

router = APIRouter(prefix="/patients", tags=["Clinical"])

@router.get("/search/{national_id}")
async def clinical_search(national_id: str, current_user = Depends(get_current_user), db: Session = Depends(get_db)):
    # Role Check
    if current_user["role"] not in ["doctor", "admin"]:
        raise HTTPException(status_code=403, detail="Unauthorized")

    # Fetch Patient
    patient = db.query(models.PatientProfile).filter(models.PatientProfile.national_id == national_id).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient ID not found in registry")

    # Consent Check (The Heart of the System)
    consent = db.query(models.Consent).filter(
        models.Consent.patient_id == patient.id,
        models.Consent.staff_id == current_user["id"],
        models.Consent.is_active == True
    ).first()

    if not consent:
        # Log unauthorized attempt
        log = models.AuditLog(user_id=current_user["id"], action="DENIED_ACCESS", resource_accessed=national_id)
        db.add(log)
        db.commit()
        raise HTTPException(status_code=403, detail="Access Denied: No valid consent found for your account.")

    # Successful Access Logging
    log = models.AuditLog(user_id=current_user["id"], action="VIEW_RECORDS", resource_accessed=national_id)
    db.add(log)
    db.commit()

    return {
        "full_name": patient.full_name,
        "clinical_records": patient.clinical_records,
        "access_granted": consent.access_type
    }