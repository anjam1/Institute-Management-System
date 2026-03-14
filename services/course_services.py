from sqlalchemy.orm import Session
from models.course_model import Course
from schemas.course_schema import CourseCreate, CourseUpdate
from typing import List, Optional

class CourseService:
    def get_all(self, db: Session, skip: int = 0, limit: int = 100) -> List[Course]:
         return db.query(Course).offset(skip).limit(limit).all()
    
    def get_by_id(self, db: Session, course_id: int) -> Optional[Course]:
         return db.query(Course).filter(Course.id == course_id).first()
    
    def create(self, db: Session, course: CourseCreate) -> Course:
        db_course = Course(**course.dict())
        db.add(db_course)
        db.commit()
        db.refresh(db_course)
        return db_course

    def update(self, db: Session, course_id: int, course_update: CourseUpdate) -> Optional[Course]:
        db_course = self.get_by_id(db, course_id)
        if not db_course:
            return None

        update_data = course_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_course, field, value)

        db.commit()
        db.refresh(db_course)
        return db_course
      
    def delete(self, db: Session, course_id: int) -> bool:
        db_course = self.get_by_id(db, course_id)
        if not db_course:
            return False

        db.delete(db_course)
        db.commit()
        return True