from sqlalchemy import Column, Integer, String, JSON, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from .database import Base
from datetime import datetime

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    password_hash = Column(String)
    is_admin = Column(Integer, default=0)  # 0 = regular user, 1 = admin
    applications = relationship("Application", back_populates="user")

class Application(Base):
    __tablename__ = "applications"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    status = Column(String, default="draft")
    data_json = Column(JSON)
    ocr_json = Column(JSON)
    created_at = Column(DateTime, default=datetime.utcnow)
    documents = relationship("Document", back_populates="application")
    user = relationship("User", back_populates="applications")

class Document(Base):
    __tablename__ = "documents"
    id = Column(Integer, primary_key=True, index=True)
    application_id = Column(Integer, ForeignKey("applications.id"))
    type = Column(String)  # passport or photo
    file_path = Column(String)
    application = relationship("Application", back_populates="documents")
