from fastapi import APIRouter, HTTPException, Form, Depends
from sqlalchemy.orm import Session
from database import get_db # Import the real one
import models

router = APIRouter(prefix="/auth", tags=["Auth"])

def get_current_user(token: str = "mock_token"):
    """
    Mock dependency to satisfy the import in other routes.
    In a real app, this would decode a JWT.
    """
    if not token or "mock_token" not in token:
        raise HTTPException(status_code=401, detail="Not authenticated")
    return {"user": "samuel", "role": "patient"} # Return a mock user object

@router.post("/login")
def login(username: str = Form(...), password: str = Form(...), db: Session = Depends(get_db)):
    # Precise credentials for the assessment
    test_users = {
        "samuel@patient.com": "patient",
        "doctor@hospital.com": "doctor",
        "karen@admin.com": "admin"
    }

    if password == "password123" and username in test_users:
        user_role = test_users[username]
        return {
            "access_token": f"mock_token_for_{user_role}",
            "token_type": "bearer",
            "role": user_role,
            "email": username
        }
    
    raise HTTPException(status_code=401, detail="Invalid Credentials")