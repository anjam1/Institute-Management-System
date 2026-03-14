from sqlalchemy import Column, Integer, ForeignKey, Date, String
from sqlalchemy.orm import relationship
from .base_model import BaseModel
from datetime import datetime

class Enrollment(BaseModel):
    __tablename__ = "enrollments"

    student_id = Column(Integer, ForeignKey("students.id"))
    course_id = Column(Integer, ForeignKey("courses.id"))
    enrollment_date = Column(Date, default=datetime.utcnow().date())
    grade = Column(String, nullable=True)  # Optional grade field

    student = relationship("Student", back_populates="enrollments")
    course = relationship("Course", back_populates="enrollments")