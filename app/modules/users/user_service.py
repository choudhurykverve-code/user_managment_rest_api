from sqlalchemy.orm import Session
from sqlalchemy import select, or_
from app.model.user_model import User
from app.exceptions.handlers import raise_user_not_found, raise_email_already_exists
from app.dto.user_schema import UserCreate,UserUpdate
from app.constants.messages import USER_DEACTIVATED_SUCCESSFULLY

def create_user(db:Session, user:UserCreate):
    
    existsing_user = db.query(User).filter(User.email == user.email).first()

    if existsing_user:
        raise_email_already_exists()

    new_user = User(
        username = user.username,
        email = user.email,
        password = user.password
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


def get_all_users(db:Session, skip:int = 0, limit: int=10):
    lst = db.query(User).filter(User.is_active == True).offset(skip).limit(limit).all()
    return lst


def get_user_by_id(db:Session, user_id:int):
    user = db.query(User).filter(User.id==user_id, User.is_active == True).first()

    if not user:
        raise_user_not_found()

    return user


def update_user(db:Session, user_id:int, user: UserUpdate):

    db_user = get_user_by_id(db, user_id)

    if user.username != None:
        db_user.username = user.username

    if user.email != None:
        db_user.email = user.email

    db.commit()
    db.refresh(db_user)
    return db_user

def delete_user(db: Session, user_id: int):

    db_user = get_user_by_id(db, user_id)

    db_user.is_active = False

    db.commit()

    return {"message": USER_DEACTIVATED_SUCCESSFULLY}

def search_user(db: Session, keyword: str):

    statement  = (
        select(User).where(
            or_(
                User.username.like(f"%{keyword}%"),
                User.email.like(f"%{keyword}%")
            )
        ).filter(User.is_active==True)
    )

    return db.scalars(statement).all()




