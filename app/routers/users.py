from fastapi import APIRouter, status

from app.dependencies import DbSession
from app.schemas import UserCreate, UserRead
from app.services.user_service import create_user, list_users

router = APIRouter(prefix="/users", tags=["users"])


@router.get("", response_model=list[UserRead])
def get_users(db: DbSession) -> list[UserRead]:
    return list_users(db)


@router.post("", response_model=UserRead, status_code=status.HTTP_201_CREATED)
def post_user(payload: UserCreate, db: DbSession) -> UserRead:
    return create_user(db, payload)
