from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Application, User
import jwt

router = APIRouter()
SECRET_KEY = "secret123"

# Helper to check admin
def get_admin_user(token: str, db: Session):
    data = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
    user = db.query(User).filter(User.id == data["user_id"]).first()
    if not user or user.is_admin != 1:
        raise HTTPException(status_code=403, detail="Not authorized")
    return user

# Get all applications
@router.get("/applications")
def get_all_apps(token: str, db: Session = Depends(get_db)):
    get_admin_user(token, db)
    apps = db.query(Application).all()
    result = []
    for a in apps:
        result.append({"id": a.id, "user_email": a.user.email, "status": a.status})
    return result

# Approve application
@router.post("/applications/{app_id}/approve")
def approve_app(app_id: int, token: str, db: Session = Depends(get_db)):
    get_admin_user(token, db)
    app = db.query(Application).filter(Application.id == app_id).first()
    if not app:
        raise HTTPException(status_code=404, detail="App not found")
    app.status = "approved"
    db.commit()
    return {"status": "approved"}

# Reject application
@router.post("/applications/{app_id}/reject")
def reject_app(app_id: int, token: str, db: Session = Depends(get_db)):
    get_admin_user(token, db)
    app = db.query(Application).filter(Application.id == app_id).first()
    if not app:
        raise HTTPException(status_code=404, detail="App not found")
    app.status = "rejected"
    db.commit()
    return {"status": "rejected"}
