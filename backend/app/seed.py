from app.database import SessionLocal, engine
from app import models, auth_utils

def seed():
    db = SessionLocal()
    try:
        # Create Samuel (Patient)
        if not db.query(models.User).filter(models.User.email == "samuel@patient.com").first():
            db.add(models.User(
                email="samuel@patient.com",
                hashed_password=auth_utils.hash_password("password123"),
                role="patient",
                national_id="12345"
            ))
        
        # Create Karen (Admin)
        if not db.query(models.User).filter(models.User.email == "karen@admin.com").first():
            db.add(models.User(
                email="karen@admin.com",
                hashed_password=auth_utils.hash_password("password123"),
                role="admin"
            ))

        db.commit()
        print("✅ Seeding Successful")
    except Exception as e:
        print(f"❌ Seed Error: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed()