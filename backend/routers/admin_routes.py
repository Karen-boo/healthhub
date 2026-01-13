from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from .auth import get_current_user
import models

router = APIRouter(prefix="/admin", tags=["Admin"])

@router.get("/logs")
def get_audit_logs(current_user = Depends(get_current_user), db: Session = Depends(get_db)):
    if current_user["role"] != "admin":
        raise HTTPException(status_code=403, detail="Admin access only")
    
    return db.query(models.AuditLog).all()