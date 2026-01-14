from fastapi import APIRouter, Depends, File, UploadFile, Form, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Application, Document, User
import shutil
import os
import jwt

router = APIRouter()

SECRET_KEY = os.getenv("SECRET_KEY", "secret123")

# Helper to get current user from token
def get_current_user(token: str = Form(...), db: Session = Depends(get_db)):
    try:
        data = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        user = db.query(User).filter(User.id == data["user_id"]).first()
        return user
    except:
        raise HTTPException(status_code=401, detail="Invalid token")

# Create application
@router.post("/create")
def create_application(
    token: str = Form(...),
    name: str = Form(...),
    email: str = Form(...),
    passport: str = Form(...),
    passportFile: UploadFile = File(...),
    photoFile: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    user = get_current_user(token, db)
    app_data = {"name": name, "email": email, "passport": passport}
    app = Application(user_id=user.id, data_json=app_data, status="submitted")
    db.add(app)
    db.commit()
    db.refresh(app)

    # Save files
    os.makedirs("uploads", exist_ok=True)
    passport_path = f"uploads/{app.id}_passport_{passportFile.filename}"
    photo_path = f"uploads/{app.id}_photo_{photoFile.filename}"
    with open(passport_path, "wb") as f: shutil.copyfileobj(passportFile.file, f)
    with open(photo_path, "wb") as f: shutil.copyfileobj(photoFile.file, f)

    db.add(Document(application_id=app.id, type="passport", file_path=passport_path))
    db.add(Document(application_id=app.id, type="photo", file_path=photo_path))
    db.commit()

    return {"id": app.id, "status": app.status}
    
# Get my applications
@router.get("/me")
def get_my_applications(token: str = Form(...), db: Session = Depends(get_db)):
    user = get_current_user(token, db)
    apps = db.query(Application).filter(Application.user_id == user.id).all()
    return [{"id": a.id, "status": a.status, "created_at": a.created_at} for a in apps]
