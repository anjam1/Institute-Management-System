from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from services.course_services import CourseService
from schemas.course_schema import CourseCreate, CourseUpdate, CourseResponse
from typing import List
from oauth2 import require_role
from models.user_model import UserRole

router = APIRouter(
    prefix="/courses",
    tags=["Courses"]
)

service = CourseService()

@router.get("/", response_model=List[CourseResponse])
def get_all_courses(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return service.get_all(db, skip=skip, limit=limit)


@router.get("/{course_id}", response_model=CourseResponse)
def get_course(course_id: int, db: Session = Depends(get_db)):
    course = service.get_by_id(db, course_id)
    return course


@router.post("/", response_model=CourseResponse, status_code=status.HTTP_201_CREATED)
def create_course(course: CourseCreate, db: Session = Depends(get_db), current_user= Depends(require_role(UserRole.ADMIN))):
    return service.create(db, course)


@router.put("/{course_id}", response_model=CourseResponse)
def update_course(course_id: int, course: CourseUpdate, db: Session = Depends(get_db), current_user= Depends(require_role(UserRole.ADMIN))):
    
    updated = service.update(db, course_id, course)
    if not updated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Course with id {course_id} not found"
        )
    return updated


@router.delete("/{course_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_course(course_id: int, db: Session = Depends(get_db), current_user= Depends(require_role(UserRole.ADMIN))):
    deleted = service.delete(db, course_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Course with id {course_id} not found"
        )