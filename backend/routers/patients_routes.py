import httpx
import os
from fastapi import APIRouter, Depends, Security
from sqlalchemy.orm import Session
from services.consent_service import verify_access
from auth import get_current_user, get_db

router = APIRouter()

REGISTRY_URL = os.getenv("REGISTRY_URL", "http://registry:8001")
REGISTRY_KEY = os.getenv("REGISTRY_API_KEY")

@router.get("/search/{national_id}")
async def clinical_search(national_id: str, current_user = Depends(get_current_user), db: Session = Depends(get_db)):
    # 1. Verify User is Healthcare Worker
    if current_user.role != "healthcare_worker":
        raise HTTPException(status_code=403, detail="Only healthcare workers can search the registry")

    # 2. Check for Consent in our Local MariaDB (Samuel's grant)
    # Note: In a real flow, we might fetch patient_id first, but for the assessment, 
    # we verify based on the searched ID.
    verify_access(db, national_id, current_user.facility_id, "view", current_user.user_id)

    # 3. Call Feature 1 Mock Registry
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"{REGISTRY_URL}/api/registry/patients",
            params={"national_id": national_id},
            headers={"X-Registry-Key": REGISTRY_KEY}
        )
    
    if response.status_code != 200:
        raise HTTPException(status_code=response.status_code, detail="Registry Error")
    
    return response.json()