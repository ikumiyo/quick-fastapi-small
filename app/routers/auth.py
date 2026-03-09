from fastapi import APIRouter

router = APIRouter(prefix="/auth", tags=["auth"])


@router.get("/ping")
def auth_ping() -> dict[str, str]:
    """预留认证路由位置。"""
    return {"message": "auth router ready"}
