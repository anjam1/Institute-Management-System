from pydantic import BaseModel
from datetime import date, datetime
from typing import Optional

class EnrollmentBase(BaseModel):
    student_id: int
    course_id: int
    grade: Optional[str] = None

class EnrollmentCreate(EnrollmentBase):
     pass

class EnrollmentUpdate(BaseModel):
     grade: Optional[str] = None

class Enrollment(EnrollmentBase):
    id: int
    enrollment_date: date
    created_at: datetime
    updated_at: datetime

    class Config:
          from_attributes = True