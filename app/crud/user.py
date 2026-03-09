from sqlalchemy.orm import Session

from app.crud.base import add_and_refresh
from app.models import User
from app.schemas import UserCreate


def get_users(db: Session) -> list[User]:
    return db.query(User).order_by(User.id.asc()).all()


def create_user_record(db: Session, payload: UserCreate) -> User:
    user = User(email=payload.email, full_name=payload.full_name)
    return add_and_refresh(db, user)
