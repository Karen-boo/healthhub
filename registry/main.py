from fastapi import FastAPI, HTTPException, Security, Depends
from fastapi.security.api_key import APIKeyHeader
from typing import List
import json
import os

app = FastAPI(title="Central Patient Registry Mock")

# Requirements: API Key Authentication
API_KEY = "healthhub_secret_key_2026"
api_key_header = APIKeyHeader(name="X-Registry-Key")

async def get_api_key(header: str = Security(api_key_header)):
    if header == API_KEY:
        return header
    raise HTTPException(
        status_code=403, 
        detail="Unauthorized: Invalid Registry API Key"
    )

# Load mock patients from seed file
def load_data():
    with open("patients_seed.json", "r") as f:
        return json.load(f)

patients_db = load_data()

@app.get("/api/registry/patients")
async def get_patient_by_id(national_id: str, api_key: str = Depends(get_api_key)):
    """
    Feature 1: Implement patient search by National ID
    Requirement: Return standardized patient data
    """
    patient = next((p for p in patients_db if p["national_id"] == national_id), None)
    
    if not patient:
        raise HTTPException(
            status_code=404, 
            detail=f"Patient with National ID {national_id} not found in registry."
        )
    
    return patient

@app.get("/health")
def health_check():
    return {"status": "Registry Online", "patient_count": len(patients_db)}