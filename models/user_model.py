from sqlalchemy import Column, String, Boolean, Enum
from .base_model import BaseModel
from sqlalchemy.orm import relationship

import enum


class UserRole(str, enum.Enum):
    """User roles in the institute management system"""
    STUDENT = "student"
    TEACHER = "teacher"
    STAFF = "staff"
    ADMIN = "admin"


class User(BaseModel):
    __tablename__ = "users"
    username = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
    role = Column(Enum(UserRole), nullable=False)


    # One user can have one student profile
    student = relationship("Student", back_populates="user", uselist=False)