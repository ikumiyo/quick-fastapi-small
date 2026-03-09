from contextlib import asynccontextmanager

from fastapi import FastAPI

import app.models  # noqa: F401  # 确保模型在启动时完成注册
from app.database import Base, engine
from app.routers import auth, users


@asynccontextmanager
async def lifespan(_: FastAPI):
    """应用启动时自动建表，方便快速试跑。"""
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="Quick FastAPI Small",
    description="基于 uv 初始化的小型 FastAPI 项目示例",
    version="0.1.0",
    lifespan=lifespan,
)


@app.get("/", tags=["health"])
def read_root() -> dict[str, str]:
    """提供最小健康检查接口。"""
    return {"message": "FastAPI 小型项目已启动"}


app.include_router(users.router, prefix="/api")
app.include_router(auth.router, prefix="/api")
