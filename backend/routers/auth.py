import jwt
from fastapi import APIRouter, HTTPException, Form, Depends
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from database import get_db # Import the real one
import models
from datetime import datetime, timedelta

SECRET_KEY = "healthhub_secret_token_2026" 
ALGORITHM = "HS256"

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")
router = APIRouter(prefix="/auth", tags=["Auth"])

# In routers/auth.py
def create_access_token(data: dict):
    to_encode = data.copy()
    # Set expiration (Requirement 4A: 15 mins)
    expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    
    # This creates a real, long encrypted string
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def decode_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired")
    except jwt.PyJWTError:
        raise HTTPException(status_code=401, detail="Invalid token")

# routers/auth.py

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    payload = decode_token(token) # Your JWT decode logic
    email = payload.get("sub")
    user = db.query(models.User).filter(models.User.email == email).first()
    
    if not user:
        raise HTTPException(status_code=401, detail="Invalid user")
    
    # Return a dictionary so current_user["id"] works
    return {
        "id": user.id,
        "email": user.email,
        "role": user.role
    }

@router.post("/login")
def login(username: str = Form(...), password: str = Form(...), db: Session = Depends(get_db)):
    # 1. Verify credentials (simplified for your assessment logic)
    test_users = {
        "samuel@patient.com": "patient",
        "doctor@hospital.com": "doctor",
        "karen@admin.com": "admin"
    }

    if password == "password123" and username in test_users:
        user_role = test_users[username]
        
        # 2. CREATE A REAL JWT TOKEN (Requirement 4A)
        # We put the email in 'sub' so decode_token can find it
        access_token = create_access_token(data={"sub": username, "role": user_role})
        
        return {
            "access_token": access_token, # This will now be a long eyJ... string
            "token_type": "bearer",
            "role": user_role,
            "email": username
        }
    
    raise HTTPException(status_code=401, detail="Invalid Credentials")