from sqlalchemy.orm import Session

from app.crud.user import create_user_record, get_users
from app.schemas import UserCreate


def list_users(db: Session):
    return get_users(db)


def create_user(db: Session, payload: UserCreate):
    return create_user_record(db, payload)
