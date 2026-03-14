from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from services.enrollment_services import EnrollmentService
from schemas.enrollment_schema import EnrollmentCreate, EnrollmentUpdate, Enrollment
from services.user_services import check_role
from typing import List
from oauth2 import get_current_user
from services.user_services import check_role



router = APIRouter(
    prefix="/enrollments",
    tags=["Enrollments"]
)

service = EnrollmentService()


@router.get("/", response_model=List[Enrollment])
def get_all_enrollments(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user= Depends(get_current_user)):
    check_role(current_user=current_user)
    return service.get_all(db, skip=skip, limit=limit)


@router.get("/{enrollment_id}", response_model=Enrollment)
def get_enrollment(enrollment_id: int, db: Session = Depends(get_db), current_user= Depends(get_current_user)):
    check_role(current_user=current_user)
    enrollment = service.get_by_id(db, enrollment_id)
    if not enrollment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Enrollment with id {enrollment_id} not found"
        )
    return enrollment


@router.post("/", response_model=Enrollment, status_code=status.HTTP_201_CREATED)
def create_enrollment(enrollment: EnrollmentCreate, db: Session = Depends(get_db), current_user= Depends(get_current_user)):
    check_role(current_user=current_user)
    created = service.create(db, enrollment)
    if not created:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Student or course not found, or student already enrolled in this course"
        )
    return created


@router.put("/{enrollment_id}", response_model=Enrollment)
def update_enrollment(enrollment_id: int, enrollment: EnrollmentUpdate, db: Session = Depends(get_db), current_user= Depends(get_current_user)):
    check_role(current_user=current_user)
    updated = service.update(db, enrollment_id, enrollment)
    if not updated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Enrollment with id {enrollment_id} not found"
        )
    return updated


@router.delete("/{enrollment_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_enrollment(enrollment_id: int, db: Session = Depends(get_db), current_user= Depends(get_current_user)):
    check_role(current_user=current_user)
    deleted = service.delete(db, enrollment_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Enrollment with id {enrollment_id} not found"
        )


@router.put("/{enrollment_id}/grade")
def update_grade(enrollment_id: int, grade: str, db: Session = Depends(get_db), current_user= Depends(get_current_user)):
    """Update the grade for an enrollment."""
    check_role(current_user=current_user)
    
    updated = service.update_grade(db, enrollment_id, grade)
    if not updated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Enrollment with id {enrollment_id} not found"
        )
    return updated


@router.get("/student/{student_id}", response_model=List[Enrollment])
def get_student_enrollments(student_id: int, skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user= Depends(get_current_user)):

    """Get all enrollments for a specific student."""
    check_role(current_user=current_user)
    return service.get_by_student_id(db, student_id, skip=skip, limit=limit)


@router.get("/course/{course_id}", response_model=List[Enrollment])
def get_course_enrollments(course_id: int, skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get all enrollments for a specific course."""
    return service.get_by_course_id(db, course_id, skip=skip, limit=limit)