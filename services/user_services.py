from sqlalchemy.orm import Session
from models.user_model import User
from schemas.user_schema import UserCreate, UserUpdate, UserChangePassword
from typing import List, Optional
from utils import hash_password, verify_password
from oauth2 import get_current_user
from fastapi import HTTPException, Depends, status
from models.user_model import UserRole



class UserService:
    def get_all(self, db: Session, skip: int = 0, limit: int = 100) -> List[User]:
        return db.query(User).offset(skip).limit(limit).all()

    def get_by_id(self, db: Session, user_id: int) -> Optional[User]:
        return db.query(User).filter(User.id == user_id).first()

    def get_by_username(self, db: Session, username: str) -> Optional[User]:
        return db.query(User).filter(User.username == username).first()

    def get_by_email(self, db: Session, email: str) -> Optional[User]:
        return db.query(User).filter(User.email == email).first()

    def create(self, db: Session, user: UserCreate) -> User:
        hashed_pw= hash_password(user.password)
        db_user = User(
            username=user.username,
            email=user.email,
            hashed_password=hashed_pw,  
            role=user.role
        )
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user

    def update(self, db: Session, user_id: int, user_update: UserUpdate) -> Optional[User]:
        db_user = self.get_by_id(db, user_id)
        if not db_user:
            return None

        update_data = user_update.dict(exclude_unset=True)
        # If password is being updated, hash it and map to hashed_password field
        if "password" in update_data:
            update_data["hashed_password"] = hash_password(update_data.pop("password"))
        for field, value in update_data.items():
            setattr(db_user, field, value)

        db.commit()
        db.refresh(db_user)
        return db_user

    def delete(self, db: Session, user_id: int) -> bool:
        db_user = self.get_by_id(db, user_id)
        if not db_user:
            return False
        db.delete(db_user)
        db.commit()
        return True

    def change_password(self, db: Session, user_id: int, password_change: UserChangePassword) -> bool:
        """Change password after verifying current password."""
        db_user = self.get_by_id(db, user_id)
        if not db_user:
            return False
        # Verify current password using hash verification
        if not verify_password(password_change.current_password, db_user.hashed_password):
            return False
        
        # Hash and Update password (plain text)
        db_user.hashed_password = hash_password(password_change.new_password)
        db.commit()
        return True

    def authenticate(self, db: Session, username: str, password: str) -> Optional[User]:
        """Authenticate user by username and password."""
        user = self.get_by_username(db, username)
        if not user:
            return None
        # Plain text comparison for now
        if not verify_password(password, user.hashed_password):
            return None
        return user
    
    
    
def check_role(current_user = Depends(get_current_user)):
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="You are not authorized"
        )
    return current_user

    