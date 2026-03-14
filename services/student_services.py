from sqlalchemy.orm import Session
from models.students_model import Student
from schemas.students_schema import StudentCreate, StudentUpdate
from typing import List, Optional

class StudentService:
    def get_all(self, db: Session, skip: int = 0, limit: int = 100) -> List[Student]:
         return db.query(Student).offset(skip).limit(limit).all()

    def get_by_id(self, db: Session, student_id: int) -> Optional[Student]:
         return db.query(Student).filter(Student.id == student_id).first()
    
    def create(self, db: Session, student: StudentCreate) -> Student:
        db_student = Student(**student.dict())
        db.add(db_student)
        db.commit()
        db.refresh(db_student)
        return db_student
    def update(self, db: Session, student_id: int, student_update: StudentUpdate) -> Optional[Student]:
        db_student = self.get_by_id(db, student_id)
        if not db_student:
            return None
        
        update_data = student_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_student, field, value)

        db.commit()
        db.refresh(db_student)
        return db_student
    
    def delete(self, db: Session, student_id: int) -> bool:
        db_student = self.get_by_id(db, student_id)
        if not db_student:
            return False
        db.delete(db_student)
        db.commit()
        return True