from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from services.student_services import StudentService
from schemas.students_schema import StudentCreate, StudentUpdate, StudentResponse
from typing import List
from oauth2 import get_current_user
from services.user_services import check_role

router = APIRouter(
    prefix="/students",
    tags=["Students"]
)

service = StudentService()

@router.get("/", response_model=List[StudentResponse])
def get_all_students(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user= Depends(get_current_user)):
    check_role(current_user=current_user)
    return service.get_all(db, skip=skip, limit=limit)


@router.get("/{student_id}", response_model=StudentResponse)
def get_student(student_id: int, db: Session = Depends(get_db), current_user= Depends(get_current_user)):
    check_role(current_user=current_user)
    student = service.get_by_id(db, student_id)
    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Student with id {student_id} not found"
        )
    return student


@router.post("/", response_model=StudentResponse, status_code=status.HTTP_201_CREATED)
def create_student(student: StudentCreate, db: Session = Depends(get_db), current_user= Depends(get_current_user)):
    check_role(current_user=current_user)
    return service.create(db, student)


@router.put("/{student_id}", response_model=StudentResponse)
def update_student(student_id: int, student: StudentUpdate, db: Session = Depends(get_db), current_user= Depends(get_current_user)):
    check_role(current_user=current_user)
    updated = service.update(db, student_id, student)
    if not updated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Student with id {student_id} not found"
        )
    return updated


@router.delete("/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_student(student_id: int, db: Session = Depends(get_db), current_user= Depends(get_current_user)):
    check_role(current_user=current_user)
    deleted = service.delete(db, student_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Student with id {student_id} not found"
        )