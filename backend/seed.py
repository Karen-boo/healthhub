from database import SessionLocal, engine
import models, auth_utils
from datetime import datetime, timedelta

def seed_data():
    db = SessionLocal()
    # 1. Create Facilities (Requirement: 3 minimum)
    facilities = [
        models.HealthcareFacility(facility_id="FAC-001", name="Nairobi National Hospital", facility_type="hospital", location="Nairobi"),
        models.HealthcareFacility(facility_id="FAC-002", name="Westlands Community Clinic", facility_type="clinic", location="Westlands"),
        models.HealthcareFacility(facility_id="FAC-003", name="Parklands Pharmacy", facility_type="pharmacy", location="Parklands")
    ]
    for f in facilities:
        if not db.query(models.HealthcareFacility).filter_by(facility_id=f.facility_id).first():
            db.add(f)

    # 2. Create Users (Requirement: 15 minimum)
    # 5 Patients, 8 Workers, 2 Admins
    roles = [("patient", 5), ("healthcare_worker", 8), ("admin", 2)]
    for role, count in roles:
        for i in range(count):
            email = f"{role}{i}@healthhub.com"
            if not db.query(models.User).filter_by(email=email).first():
                user = models.User(
                    email=email,
                    password_hash=auth_utils.hash_password("password123"),
                    role=role,
                    is_verified=True
                )
                db.add(user)
    db.commit()

    # 3. Create Consents (Requirement: 10 minimum)
    # Linking the first 5 patients to facilities with different types
    patients = db.query(models.User).filter_by(role="patient").all()
    for i, p in enumerate(patients):
        consent = models.Consent(
            patient_id=f"PAT-10{i+1}", # Matches Registry IDs
            facility_id="FAC-001",
            consent_type="view" if i % 2 == 0 else "edit",
            granted_by=p.user_id,
            status="active",
            expires_at=datetime.utcnow() + timedelta(days=30)
        )
        db.add(consent)
    
    db.commit()
    print("Database Seeded Successfully!")

if __name__ == "__main__":
    models.Base.metadata.create_all(bind=engine)
    seed_data()