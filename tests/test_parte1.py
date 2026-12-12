"""Testes da Parte 1 (armazenamento em memória)."""
import importlib.util
import pathlib

from fastapi.testclient import TestClient

spec = importlib.util.spec_from_file_location(
    "parte1_main", pathlib.Path(__file__).parent.parent / "parte1" / "main.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
client = TestClient(mod.app)


def test_fluxo_crud_memoria():
    mod.db.clear()
    r = client.post("/todos", json={"title": "A"})
    assert r.status_code == 201
    tid = r.json()["id"]
    assert client.get(f"/todos/{tid}").status_code == 200
    assert client.put(f"/todos/{tid}", json={"title": "B", "completed": True}).json()["title"] == "B"
    assert len(client.get("/todos").json()) == 1
    assert client.delete(f"/todos/{tid}").status_code == 204
    assert client.get(f"/todos/{tid}").status_code == 404
    assert client.get("/").status_code == 200
    assert client.put("/todos/99", json={"title": "x"}).status_code == 404
    assert client.delete("/todos/99").status_code == 404
