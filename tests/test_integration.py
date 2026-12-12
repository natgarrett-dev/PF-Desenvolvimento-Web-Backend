"""Testes de integração: API HTTP + banco SQLite em memória."""


def test_root(client):
    r = client.get("/")
    assert r.status_code == 200 and "message" in r.json()


def test_criar_tarefa(client):
    r = client.post("/todos", json={"title": "Estudar", "description": "FastAPI"})
    assert r.status_code == 201
    body = r.json()
    assert body["id"] == 1 and body["completed"] is False and "created_at" in body


def test_listar_vazio_e_cheio(client):
    assert client.get("/todos").json() == []
    client.post("/todos", json={"title": "A"})
    client.post("/todos", json={"title": "B"})
    assert len(client.get("/todos").json()) == 2


def test_obter_tarefa(client):
    tid = client.post("/todos", json={"title": "A"}).json()["id"]
    r = client.get(f"/todos/{tid}")
    assert r.status_code == 200 and r.json()["title"] == "A"


def test_atualizar_tarefa(client):
    tid = client.post("/todos", json={"title": "A"}).json()["id"]
    r = client.put(f"/todos/{tid}", json={"title": "B", "completed": True})
    assert r.status_code == 200
    assert r.json()["title"] == "B" and r.json()["completed"] is True
    assert client.get(f"/todos/{tid}").json()["title"] == "B"


def test_remover_tarefa(client):
    tid = client.post("/todos", json={"title": "A"}).json()["id"]
    assert client.delete(f"/todos/{tid}").status_code == 204
    assert client.get(f"/todos/{tid}").status_code == 404


def test_404_em_get_put_delete(client):
    assert client.get("/todos/999").status_code == 404
    assert client.put("/todos/999", json={"title": "x"}).status_code == 404
    assert client.delete("/todos/999").status_code == 404


def test_validacao_422(client):
    assert client.post("/todos", json={}).status_code == 422
    assert client.post("/todos", json={"title": ""}).status_code == 422
    assert client.post("/todos", json={"title": "ok", "completed": "talvez"}).status_code == 422
    assert client.get("/todos/abc").status_code == 422


def test_docs_disponiveis(client):
    assert client.get("/docs").status_code == 200
    assert client.get("/openapi.json").status_code == 200
