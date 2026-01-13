from sqlalchemy.orm import Session
from passlib.context import CryptContext
import models
from datetime import datetime

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def seed_database(db: Session):
    # 1. Seed Users (Auth)
    users = [
        {"email": "samuel@patient.com", "hashed_password": pwd_context.hash("password123"), "role": "patient", "full_name": "Samuel Mwangi"},
        {"email": "doctor@hospital.com", "hashed_password": pwd_context.hash("password123"), "role": "doctor", "full_name": "Dr. James Hassan"},
        {"email": "karen@admin.com", "hashed_password": pwd_context.hash("password123"), "role": "admin", "full_name": "Admin Karen"}
    ]

    for u in users:
        if not db.query(models.User).filter(models.User.email == u["email"]).first():
            db.add(models.User(**u))

    # 2. Seed Patient Clinical Records
    # We use a National ID that Dr. Hassan can search for (e.g., 12345601)
    patients = [
        {
            "patient_id": "12345601",
            "first_name": "Samuel",
            "last_name": "Mwangi",
            "phone": "+254712345678",
            "clinical_records": "History of Type 2 Diabetes. Last checkup: Normal. BP: 120/80."
        }
    ]

    for p in patients:
        if not db.query(models.Patient).filter(models.Patient.patient_id == p["patient_id"]).first():
            db.add(models.Patient(**p))

    # 3. Seed an Initial Consent (Optional)
    # This allows Dr. Hassan to see Samuel's data immediately for testing
    existing_consent = db.query(models.Consent).first()
    if not existing_consent:
        new_consent = models.Consent(
            patient_id="12345601",
            healthcare_worker_email="doctor@hospital.com",
            consent_type="view",
            status="active"
        )
        db.add(new_consent)

    db.commit()
    print("Database Fully Seeded with Users, Patients, and Consent!")