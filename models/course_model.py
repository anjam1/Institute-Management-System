from sqlalchemy import Column, String, Integer, Text
from .base_model import BaseModel
from sqlalchemy.orm import relationship  # Add this import

class Course(BaseModel):
    __tablename__ = "courses"

    title = Column(String, nullable=False)
    code = Column(String, unique=True, index=True, nullable=False)
    description = Column(Text)
    instructor = Column(String)
    credits = Column(Integer, default=3, nullable=True)

    # Add this relationship
    enrollments = relationship("Enrollment", back_populates="course")