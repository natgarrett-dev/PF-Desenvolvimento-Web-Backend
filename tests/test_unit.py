"""Testes unitários: schemas e camada CRUD (sem HTTP)."""
import pytest
from pydantic import ValidationError

from app import crud
from app.schemas import TodoCreate


def test_schema_valido():
    t = TodoCreate(title="  Estudar  ")
    assert t.title == "Estudar" and t.completed is False and t.description is None


@pytest.mark.parametrize("title", ["", "   ", "x" * 101])
def test_schema_titulo_invalido(title):
    with pytest.raises(ValidationError):
        TodoCreate(title=title)


def test_schema_descricao_longa():
    with pytest.raises(ValidationError):
        TodoCreate(title="ok", description="d" * 501)


def test_crud_create_e_get(db_session):
    t = crud.create_todo(db_session, TodoCreate(title="A", description="desc"))
    assert t.id is not None and t.created_at is not None
    assert crud.get_todo(db_session, t.id).title == "A"


def test_crud_list_ordenado(db_session):
    for n in "ABC":
        crud.create_todo(db_session, TodoCreate(title=n))
    assert [t.title for t in crud.list_todos(db_session)] == ["A", "B", "C"]


def test_crud_update(db_session):
    t = crud.create_todo(db_session, TodoCreate(title="A"))
    crud.update_todo(db_session, t, TodoCreate(title="B", completed=True))
    assert (t.title, t.completed) == ("B", True)


def test_crud_delete(db_session):
    t = crud.create_todo(db_session, TodoCreate(title="A"))
    crud.delete_todo(db_session, t)
    assert crud.get_todo(db_session, t.id) is None


def test_crud_get_inexistente(db_session):
    assert crud.get_todo(db_session, 999) is None
