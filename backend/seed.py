from sqlalchemy.orm import Session
from passlib.context import CryptContext
import models

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def seed_database(db: Session):
    # 1. Create Users
    if not db.query(models.User).filter(models.User.email == "samuel@patient.com").first():
        samuel_user = models.User(
            email="samuel@patient.com", 
            hashed_password=pwd_context.hash("password123"), 
            role="patient", 
            full_name="Samuel Mwangi"
        )
        doctor_user = models.User(
            email="doctor@hospital.com", 
            hashed_password=pwd_context.hash("password123"), 
            role="doctor", 
            full_name="Dr. James Hassan"
        )
        db.add(samuel_user)
        db.add(doctor_user)
        db.commit()

        # 2. Create Patient Profile linked to User
        sam_user = db.query(models.User).filter(models.User.email == "samuel@patient.com").first()
        doc_user = db.query(models.User).filter(models.User.email == "doctor@hospital.com").first()

        sam_profile = models.PatientProfile(
            user_id=sam_user.id,
            national_id="12345601",
            full_name="Samuel Mwangi",
            phone="+254712345678",
            clinical_records="History of Type 2 Diabetes. BP: 120/80."
        )
        db.add(sam_profile)
        db.commit()

        # 3. Create Active Consent
        new_consent = models.Consent(
            patient_id=sam_profile.id,
            staff_id=doc_user.id,
            access_type="view",
            is_active=True
        )
        db.add(new_consent)
        db.commit()
        print("Database Seeded Successfully!")