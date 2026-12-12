"""Parte 2 - API Todo List com persistência (SQLAlchemy)."""
from contextlib import asynccontextmanager
from typing import List

from fastapi import Depends, FastAPI, HTTPException, status
from sqlalchemy.orm import Session

from app import crud
from app.database import Base, engine, get_db
from app.schemas import TodoCreate, TodoResponse


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title="API Todo List", version="2.0.0",
              description="CRUD de tarefas com FastAPI, SQLAlchemy e Pytest.",
              lifespan=lifespan)


def _get_or_404(db: Session, todo_id: int):
    todo = crud.get_todo(db, todo_id)
    if todo is None:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return todo


@app.get("/")
def root():
    return {"message": "Bem-vindo à API Todo List"}


@app.get("/todos", response_model=List[TodoResponse])
def list_todos(db: Session = Depends(get_db)):
    return crud.list_todos(db)


@app.post("/todos", response_model=TodoResponse, status_code=status.HTTP_201_CREATED)
def create_todo(payload: TodoCreate, db: Session = Depends(get_db)):
    return crud.create_todo(db, payload)


@app.get("/todos/{todo_id}", response_model=TodoResponse)
def get_todo(todo_id: int, db: Session = Depends(get_db)):
    return _get_or_404(db, todo_id)


@app.put("/todos/{todo_id}", response_model=TodoResponse)
def update_todo(todo_id: int, payload: TodoCreate, db: Session = Depends(get_db)):
    return crud.update_todo(db, _get_or_404(db, todo_id), payload)


@app.delete("/todos/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(todo_id: int, db: Session = Depends(get_db)):
    crud.delete_todo(db, _get_or_404(db, todo_id))
