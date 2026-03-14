from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from database import get_db
from services.user_services import UserService, check_role
from schemas.user_schema import UserCreate, UserUpdate, UserResponse, UserChangePassword
from typing import List
from utils import hash_password, verify_password
from oauth2 import get_current_user


router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

service = UserService()

@router.get("/", response_model=List[UserResponse])
def get_all_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user= Depends(get_current_user)):
    check_role(current_user=current_user)
    return service.get_all(db, skip=skip, limit=limit)


@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db), current_user= Depends(get_current_user)):
    check_role(current_user=current_user)
    user = service.get_by_id(db, user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found"
        )
    return user


@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate, db: Session = Depends(get_db), current_user= Depends(get_current_user)):
    check_role(current_user=current_user)
    # Check if username already exists
    existing_user = service.get_by_username(db, user.username)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already registered"
        )
    # Check if email already exists
    existing_email = service.get_by_email(db, user.email)
    if existing_email:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    return service.create(db, user)


@router.put("/{user_id}", response_model=UserResponse)
def update_user(user_id: int, user: UserUpdate, db: Session = Depends(get_db), current_user= Depends(get_current_user)):
    check_role(current_user=current_user)
    # If username is being updated, check uniqueness
    if user.username is not None:
        existing_user = service.get_by_username(db, user.username)
        if existing_user and existing_user.id != user_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Username already taken"
            )
    # If email is being updated, check uniqueness
    if user.email is not None:
        existing_email = service.get_by_email(db, user.email)
        if existing_email and existing_email.id != user_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )

    updated = service.update(db, user_id, user)
    if not updated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found"
        )
    return updated


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int, db: Session = Depends(get_db), current_user= Depends(get_current_user)):
    check_role(current_user=current_user)
    deleted = service.delete(db, user_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found"
        )


@router.put("/{user_id}/change-password")
def change_password(user_id: int, password_change: UserChangePassword, db: Session = Depends(get_db), current_user= Depends(get_current_user)):
    check_role(current_user=current_user)
    """Change user password after verifying current password."""
    success = service.change_password(db, user_id, password_change)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Current password is incorrect or user not found"
        )
    return {"message": "Password changed successfully"}