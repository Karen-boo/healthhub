from fastapi import FastAPI, HTTPException, Header

app = FastAPI()

# Seed Data (20 Patients as required for Feature 1)
patients = {
    "12345678": {"patient_id": "PAT-001", "national_id": "12345678", "first_name": "Samuel", "last_name": "Mwangi", "county": "Nairobi", "email": "samuel@patient.com"},
    "87654321": {"patient_id": "PAT-002", "national_id": "87654321", "first_name": "Amina", "last_name": "Mohamed", "county": "Mombasa", "email": "amina@test.com"},
    "11223344": {"patient_id": "PAT-003", "national_id": "11223344", "first_name": "John", "last_name": "Ochieng", "county": "Kisumu", "email": "john@test.com"},
    "55667788": {"patient_id": "PAT-004", "national_id": "55667788", "first_name": "Sarah", "last_name": "Wanjiku", "county": "Kiambu", "email": "sarah@test.com"},
    "99001122": {"patient_id": "PAT-005", "national_id": "99001122", "first_name": "David", "last_name": "Mutua", "county": "Machakos", "email": "david@test.com"},
    "33445566": {"patient_id": "PAT-006", "national_id": "33445566", "first_name": "Fatuma", "last_name": "Ali", "county": "Garissa", "email": "fatuma@test.com"},
    "77889900": {"patient_id": "PAT-007", "national_id": "77889900", "first_name": "Kevin", "last_name": "Otieno", "county": "Siaya", "email": "kevin@test.com"},
    "22334455": {"patient_id": "PAT-008", "national_id": "22334455", "first_name": "Grace", "last_name": "Naliaka", "county": "Bungoma", "email": "grace@test.com"},
    "66778899": {"patient_id": "PAT-009", "national_id": "66778899", "first_name": "Peter", "last_name": "Kipkorir", "county": "Uasin Gishu", "email": "peter@test.com"},
    "10101010": {"patient_id": "PAT-010", "national_id": "10101010", "first_name": "Mary", "last_name": "Atieno", "county": "Homa Bay", "email": "mary@test.com"},
    "20202020": {"patient_id": "PAT-011", "national_id": "20202020", "first_name": "James", "last_name": "Kamau", "county": "Murang'a", "email": "james@test.com"},
    "30303030": {"patient_id": "PAT-012", "national_id": "30303030", "first_name": "Zainab", "last_name": "Hassan", "county": "Lamu", "email": "zainab@test.com"},
    "40404040": {"patient_id": "PAT-013", "national_id": "40404040", "first_name": "Brian", "last_name": "Chege", "county": "Nakuru", "email": "brian@test.com"},
    "50505050": {"patient_id": "PAT-014", "national_id": "50505050", "first_name": "Lucy", "last_name": "Mumbua", "county": "Kitui", "email": "lucy@test.com"},
    "60606060": {"patient_id": "PAT-015", "national_id": "60606060", "first_name": "Omar", "last_name": "Bakari", "county": "Kwale", "email": "omar@test.com"},
    "70707070": {"patient_id": "PAT-016", "national_id": "70707070", "first_name": "Faith", "last_name": "Wambui", "county": "Nyeri", "email": "faith@test.com"},
    "80808080": {"patient_id": "PAT-017", "national_id": "80808080", "first_name": "Samuel", "last_name": "Lagat", "county": "Nandi", "email": "sam_l@test.com"},
    "90909090": {"patient_id": "PAT-018", "national_id": "90909090", "first_name": "Rose", "last_name": "Nyaboke", "county": "Kisii", "email": "rose@test.com"},
    "12121212": {"patient_id": "PAT-019", "national_id": "12121212", "first_name": "Jackson", "last_name": "Mulei", "county": "Makueni", "email": "jackson@test.com"},
    "13131313": {"patient_id": "PAT-020", "national_id": "13131313", "first_name": "Abdi", "last_name": "Farah", "county": "Wajir", "email": "abdi@test.com"}
}

@app.get("/api/registry/patients")
async def get_patient(national_id: str, access_token: str = Header(None)):
    if access_token != "healthhub_secret_token_2026":
        raise HTTPException(status_code=403, detail="Invalid API Key")
    
    patient = patients.get(national_id)
    if not patient:
        raise HTTPException(status_code=404, detail="Patient Not Found")
    return patient