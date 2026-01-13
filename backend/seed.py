from sqlalchemy.orm import Session
from passlib.context import CryptContext
import models

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def seed_database(db: Session):
    # 1. Check if seed already exists to avoid duplicates
    if db.query(models.User).filter(models.User.email == "samuel@patient.com").first():
        print("Database already seeded. Skipping...")
        return

    # --- CREATE USERS WITH DISTINCT ROLES ---
    
    # Patient User
    samuel_user = models.User(
        email="samuel@patient.com",
        hashed_password=pwd_context.hash("password123"),
        role="patient", # Strictly for viewing their own dashboard
        full_name="Samuel Mwangi"
    )

    # Doctor User
    doctor_user = models.User(
        email="doctor@hospital.com",
        hashed_password=pwd_context.hash("password123"),
        role="doctor", # Authorized to search patients IF consent exists
        full_name="Dr. James Hassan"
    )

    # Admin User
    admin_user = models.User(
        email="admin@healthhub.com",
        hashed_password=pwd_context.hash("password123"),
        role="admin", # Authorized to view logs and manage system
        full_name="System Administrator"
    )

    db.add(samuel_user)
    db.add(doctor_user)
    db.add(admin_user)
    db.commit()

    # --- LINK PROFILES AND CONSENTS ---

    # Fetch users back to get their IDs
    sam_user = db.query(models.User).filter(models.User.email == "samuel@patient.com").first()
    doc_user = db.query(models.User).filter(models.User.email == "doctor@hospital.com").first()

    # 2. Create Patient Profile linked to Samuel
    sam_profile = models.PatientProfile(
        user_id=sam_user.id,
        national_id="12345601",
        full_name="Samuel Mwangi",
        phone="+254712345678",
        clinical_records="History of Type 2 Diabetes. BP: 120/80."
    )
    db.add(sam_profile)
    db.commit()

    # 3. Create Active Consent specifically for the Doctor
    # This allows Dr. James Hassan to access Samuel Mwangi's records
    new_consent = models.Consent(
        patient_id=sam_profile.id,
        staff_id=doc_user.id,
        access_type="view",
        is_active=True
    )
    db.add(new_consent)
    db.commit()

    print("Database Seeded Successfully with distinct roles: Patient, Doctor, and Admin!")