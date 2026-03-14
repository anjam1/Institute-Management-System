from sqlalchemy.orm import Session
from models.enrollment_model import Enrollment
from models.students_model import Student
from models.course_model import Course
from schemas.enrollment_schema import EnrollmentCreate, EnrollmentUpdate
from typing import List, Optional


class EnrollmentService:
    def get_all(self, db: Session, skip: int = 0, limit: int = 100) -> List[Enrollment]:
        return db.query(Enrollment).offset(skip).limit(limit).all()

    def get_by_id(self, db: Session, enrollment_id: int) -> Optional[Enrollment]:
        return db.query(Enrollment).filter(Enrollment.id == enrollment_id).first()

    def get_by_student_id(self, db: Session, student_id: int, skip: int = 0, limit: int = 100) -> List[Enrollment]:
        """Get all enrollments for a specific student."""
        return db.query(Enrollment).filter(Enrollment.student_id == student_id).offset(skip).limit(limit).all()

    def get_by_course_id(self, db: Session, course_id: int, skip: int = 0, limit: int = 100) -> List[Enrollment]:
        """Get all enrollments for a specific course."""
        return db.query(Enrollment).filter(Enrollment.course_id == course_id).offset(skip).limit(limit).all()

    def get_student_course_enrollment(self, db: Session, student_id: int, course_id: int) -> Optional[Enrollment]:
        """Get specific enrollment by student_id and course_id."""
        return db.query(Enrollment).filter(
            Enrollment.student_id == student_id,
            Enrollment.course_id == course_id
        ).first()

    def create(self, db: Session, enrollment: EnrollmentCreate) -> Optional[Enrollment]:
        # Check if student exists
        student = db.query(Student).filter(Student.id == enrollment.student_id).first()
        if not student:
            return None  # Student not found

        # Check if course exists
        course = db.query(Course).filter(Course.id == enrollment.course_id).first()
        if not course:
            return None  # Course not found

        # Check if enrollment already exists for this student and course
        existing = self.get_student_course_enrollment(db, enrollment.student_id, enrollment.course_id)
        if existing:
            return None  # Already enrolled

        db_enrollment = Enrollment(**enrollment.dict())
        db.add(db_enrollment)
        db.commit()
        db.refresh(db_enrollment)
        return db_enrollment

    def update(self, db: Session, enrollment_id: int, enrollment_update: EnrollmentUpdate) -> Optional[Enrollment]:
        db_enrollment = self.get_by_id(db, enrollment_id)
        if not db_enrollment:
            return None

        update_data = enrollment_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_enrollment, field, value)

        db.commit()
        db.refresh(db_enrollment)
        return db_enrollment

    def delete(self, db: Session, enrollment_id: int) -> bool:
        db_enrollment = self.get_by_id(db, enrollment_id)
        if not db_enrollment:
            return False
        db.delete(db_enrollment)
        db.commit()
        return True

    def update_grade(self, db: Session, enrollment_id: int, grade: str) -> Optional[Enrollment]:
        """Update only the grade field of an enrollment."""
        db_enrollment = self.get_by_id(db, enrollment_id)
        if not db_enrollment:
            return None
        db_enrollment.grade = grade
        db.commit()
        db.refresh(db_enrollment)
        return db_enrollment