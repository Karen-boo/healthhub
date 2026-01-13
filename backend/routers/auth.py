import jwt
from fastapi import APIRouter, HTTPException, Form, Depends
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from database import get_db
import models
from datetime import datetime, timedelta
from security import verify_password

SECRET_KEY = "healthhub_secret_token_2026" 
ALGORITHM = "HS256"

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")
router = APIRouter(prefix="/auth", tags=["Auth"])

def create_access_token(data: dict):
    to_encode = data.copy()
    # Requirement 4A: Token expiration set to 15 mins
    expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    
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

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    payload = decode_token(token)
    
    # Extract identity from 'sub'
    email = payload.get("sub")
    
    if not email:
        raise HTTPException(status_code=401, detail="Token missing identity")

    user = db.query(models.User).filter(models.User.email == email).first()
    if not user:
        raise HTTPException(status_code=401, detail="User not found in database")
    
    # Return user details for role-based access control (RBAC)
    return {"id": user.id, "email": user.email, "role": user.role}

@router.post("/login")
def login(username: str = Form(...), password: str = Form(...), db: Session = Depends(get_db)):
    # 1. Fetch user from the database
    user = db.query(models.User).filter(models.User.email == username).first()

    # 2. Verify hashed password against plain text input
    if user and verify_password(password, user.hashed_password):
        # 3. Create real JWT including role for the frontend
        access_token = create_access_token(data={"sub": user.email, "role": user.role})
        return {
            "access_token": access_token,
            "token_type": "bearer",
            "role": user.role,
            "email": user.email
        }
    
    raise HTTPException(status_code=401, detail="Invalid Credentials")