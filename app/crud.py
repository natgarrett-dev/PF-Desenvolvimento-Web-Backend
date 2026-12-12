"""Operações de banco de dados (camada de serviço)."""
from typing import List, Optional

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import TodoModel
from app.schemas import TodoCreate


def list_todos(db: Session) -> List[TodoModel]:
    return list(db.scalars(select(TodoModel).order_by(TodoModel.id)))


def get_todo(db: Session, todo_id: int) -> Optional[TodoModel]:
    return db.get(TodoModel, todo_id)


def create_todo(db: Session, data: TodoCreate) -> TodoModel:
    todo = TodoModel(**data.model_dump())
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return todo


def update_todo(db: Session, todo: TodoModel, data: TodoCreate) -> TodoModel:
    for key, value in data.model_dump().items():
        setattr(todo, key, value)
    db.commit()
    db.refresh(todo)
    return todo


def delete_todo(db: Session, todo: TodoModel) -> None:
    db.delete(todo)
    db.commit()
