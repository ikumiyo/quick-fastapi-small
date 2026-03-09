from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import app.models  # noqa: F401  # 确保模型在建表前完成注册
from app.database import Base, engine


def init_db() -> None:
    """初始化数据库表。"""
    Base.metadata.create_all(bind=engine)


if __name__ == "__main__":
    init_db()
    print("数据库表已初始化")
