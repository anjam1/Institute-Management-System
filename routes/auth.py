from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from database import get_db
from services.user_services import UserService
from schemas.user_schema import UserCreate, UserUpdate, UserResponse, UserChangePassword
from typing import List
from utils import hash_password, verify_password
from oauth2 import create_access_token  


router = APIRouter(
    prefix="/auth",
    tags=["authentication"]
)

service = UserService()
@router.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
    ):
    """Authenticate user and return access token."""
    user = service.authenticate(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
          )
    access_token = create_access_token(data={
        "user_id": user.id,
        "role": user.role.value  # .value converts enum to string e.g. "admin"
    })
    
    
    return {
        "access_token": access_token,  
        "token_type": "bearer",
        "user": UserResponse.from_orm(user)
        }

