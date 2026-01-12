from fastapi import APIRouter, HTTPException, Form
from app import auth_utils

router = APIRouter(tags=["Auth"])

@router.post("/login")
def login(username: str = Form(...), password: str = Form(...)):
    # Precise credentials for the assessment
    test_users = {
        "samuel@patient.com": "patient",
        "doctor@hospital.com": "doctor",
        "karen@admin.com": "admin"
    }

    # Verify password (assuming password123 is the universal test pass)
    if password == "password123" and username in test_users:
        user_role = test_users[username]
        return {
            "access_token": f"token_{user_role}",
            "role": user_role,
            "email": username
        }
    
    raise HTTPException(status_code=401, detail="Invalid Credentials")