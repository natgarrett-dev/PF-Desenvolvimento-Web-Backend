"""Parte 1 - API Todo List com armazenamento em memória."""
from datetime import datetime
from typing import Dict, List, Optional

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI(title="API Todo List", version="1.0.0",
              description="CRUD de tarefas (armazenamento em memória).")


class TodoCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    completed: bool = False


class Todo(TodoCreate):
    id: int
    created_at: datetime


db: Dict[int, Todo] = {}
_next_id = 1


@app.get("/")
def root():
    return {"message": "Bem-vindo à API Todo List"}


@app.get("/todos", response_model=List[Todo])
def list_todos():
    return list(db.values())


@app.post("/todos", response_model=Todo, status_code=status.HTTP_201_CREATED)
def create_todo(payload: TodoCreate):
    global _next_id
    todo = Todo(id=_next_id, created_at=datetime.now(), **payload.model_dump())
    db[_next_id] = todo
    _next_id += 1
    return todo


@app.get("/todos/{todo_id}", response_model=Todo)
def get_todo(todo_id: int):
    if todo_id not in db:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return db[todo_id]


@app.put("/todos/{todo_id}", response_model=Todo)
def update_todo(todo_id: int, payload: TodoCreate):
    if todo_id not in db:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    updated = db[todo_id].model_copy(update=payload.model_dump())
    db[todo_id] = updated
    return updated


@app.delete("/todos/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(todo_id: int):
    if todo_id not in db:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    del db[todo_id]
