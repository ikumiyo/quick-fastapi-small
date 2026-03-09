from sqlalchemy.orm import Session


def add_and_refresh(db: Session, instance):
    """保存并刷新模型实例。"""
    db.add(instance)
    db.commit()
    db.refresh(instance)
    return instance
