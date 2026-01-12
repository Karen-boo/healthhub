from sqlalchemy.orm import Session
from models import Consent, AccessLog
from fastapi import HTTPException

def verify_access(db: Session, patient_id: str, facility_id: str, action_type: str, worker_id: str):
    # Requirement: System checks consent before fetching from central registry
    consent = db.query(Consent).filter(
        Consent.patient_id == patient_id,
        Consent.facility_id == facility_id,
        Consent.status == "active",
        Consent.revoked_at == None
    ).first()

    # Log Attempt (Feature 3 Requirement)
    log_entry = AccessLog(
        patient_id=patient_id,
        accessed_by=worker_id,
        facility_id=facility_id,
        action=action_type,
        result="allowed" if consent else "denied",
        reason=None if consent else "No active consent found"
    )
    
    if not consent:
        db.add(log_entry)
        db.commit()
        raise HTTPException(status_code=403, detail="CONSENT_REQUIRED: Facility does not have active consent.")

    # Check if consent type matches action (Feature 3 Requirement)
    # Logic: 'edit' implies 'view', 'share' implies 'view'
    allowed_actions = [consent.consent_type]
    if consent.consent_type in ["edit", "share"]:
        allowed_actions.append("view")

    if action_type not in allowed_actions:
        log_entry.result = "denied"
        log_entry.reason = f"Insufficient permissions. Required: {action_type}, Granted: {consent.consent_type}"
        db.add(log_entry)
        db.commit()
        raise HTTPException(status_code=403, detail="PERMISSION_DENIED: Action not covered by current consent.")

    db.add(log_entry)
    db.commit()
    return True