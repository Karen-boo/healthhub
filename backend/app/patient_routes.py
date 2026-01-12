import httpx
from fastapi import APIRouter, Depends, HTTPException
from .auth_utils import get_current_user # We'll create this helper next

router = APIRouter(prefix="/patients", tags=["Patient Discovery"])

REGISTRY_URL = "http://registry:8001/patients"

@router.get("/search/{id_number}")
async def search_patient(id_number: str):
    # The Backend acts as a client to the Registry
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(f"{REGISTRY_URL}/{id_number}")
            if response.status_code == 404:
                raise HTTPException(status_code=404, detail="Patient not found in National Registry")
            
            return response.json()
        except httpx.RequestError:
            raise HTTPException(status_code=503, detail="National Registry service is down")