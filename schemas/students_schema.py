from pydantic import BaseModel, EmailStr
from datetime import date, datetime
from typing import Optional

class StudentBase(BaseModel):
    name: str
    father_name: str
    email: EmailStr
    date_of_birth: Optional[date] = None

class StudentCreate(StudentBase):
     pass

class StudentUpdate(BaseModel):
    name: Optional[str] = None
    father_name: Optional[str] = None
    email: Optional[EmailStr] = None
    date_of_birth: Optional[date] = None

class Student(StudentBase):
    id: int
    enrollment_date: date
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

        
class StudentResponse(BaseModel):
    id: int
    name: str
    email: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True  