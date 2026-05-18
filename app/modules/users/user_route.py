from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.dependencies.db import get_db
from app.dto.user_schema import UserCreate, UserUpdate
from app.dto.response_schema import UserResponse
from app.modules.users import user_service

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.post("/", response_model=UserResponse)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    return user_service.create_user(db, user)

@router.get("/", response_model=list[UserResponse])
def get_all_users(skip:int = 0, limit:int = 10 , db:Session = Depends(get_db)):
    return user_service.get_all_users(db, skip, limit)

@router.get("/{user_id}", response_model=UserResponse)
def get_user_by_id(user_id: int, db: Session = Depends(get_db)):
    return user_service.get_user_by_id(db, user_id)

@router.put("/{user_id}", response_model=UserResponse)
def update_user(user_id:int, user: UserUpdate, db: Session = Depends(get_db)):
    return user_service.update_user(db, user_id, user)

@router.delete("/{user_id}")
def delete_user(user_id:int, db: Session = Depends(get_db)):
    return user_service.delete_user(db, user_id)

@router.get("/search/", response_model=list[UserResponse])
def search_user(keyword: str, db: Session = Depends(get_db)):
    return user_service.search_user(db, keyword)


