from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class CourseBase(BaseModel):
    title: str
    code: str
    description: Optional[str] = None
    credits: Optional[int] = 3
    instructor: Optional[str] = None

class CourseCreate(CourseBase):
     pass

class CourseUpdate(BaseModel):
    title: Optional[str] = None
    code: Optional[str] = None
    description: Optional[str] = None
    credits: Optional[int] = None
    instructor: Optional[str] = None

class Course(CourseBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class CourseResponse(BaseModel):
    id: int
    title: str
    code: str
    credits: Optional[int] = None
    instructor: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True