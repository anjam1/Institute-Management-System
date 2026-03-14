from sqlalchemy import Column, String, Date, Integer, ForeignKey
from sqlalchemy.orm import relationship
from .base_model import BaseModel
from datetime import datetime


class Student(BaseModel):
    __tablename__ = "students"
    name = Column(String, nullable=False)
    father_name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    date_of_birth = Column(Date)
    enrollment_date = Column(Date, default=datetime.utcnow().date())

    # Link to User account
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True, unique=True)
    user = relationship("User", back_populates="student")

    # Enrollments relationship
    enrollments = relationship("Enrollment", back_populates="student")
