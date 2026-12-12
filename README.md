# API Todo List

API REST para gerenciamento de tarefas, desenvolvida com **Python, FastAPI, SQLAlchemy e Pytest**
(Projeto Final – Desenvolvimento de Web Backend).

- **Parte 1** (`parte1/main.py`): CRUD com armazenamento em memória.
- **Parte 2** (`app/`): persistência com SQLAlchemy (SQLite) e testes automatizados.

## Estrutura

```
.
├── app/
│   ├── main.py       # endpoints FastAPI
│   ├── database.py   # engine, sessão e get_db
│   ├── models.py     # modelo ORM (TodoModel)
│   ├── schemas.py    # validação Pydantic
│   └── crud.py       # operações no banco
├── parte1/main.py    # versão em memória (Parte 1)
├── tests/            # testes unitários e de integração
├── requirements.txt
└── pytest.ini
```

## Configuração do ambiente

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Executando

```bash
# Parte 2 (com banco de dados SQLite: todos.db)
uvicorn app.main:app --reload

# Parte 1 (em memória)
uvicorn parte1.main:app --reload
```

Documentação automática: http://127.0.0.1:8000/docs (Swagger) e `/redoc`.
Para outro banco, defina `DATABASE_URL` (padrão: `sqlite:///./todos.db`).

## Endpoints

| Método | Rota               | Descrição            | Sucesso | Erros    |
|--------|--------------------|----------------------|---------|----------|
| GET    | `/`                | Rota inicial         | 200     |          |
| GET    | `/todos`           | Lista tarefas        | 200     |          |
| POST   | `/todos`           | Cria tarefa          | 201     | 422      |
| GET    | `/todos/{todo_id}` | Obtém tarefa         | 200     | 404, 422 |
| PUT    | `/todos/{todo_id}` | Atualiza tarefa      | 200     | 404, 422 |
| DELETE | `/todos/{todo_id}` | Remove tarefa        | 204     | 404      |

Modelo da tarefa: `id`, `title` (1–100 caracteres), `description` (opcional, até 500),
`completed` (padrão `false`) e `created_at`.

Exemplo:

```bash
curl -X POST http://127.0.0.1:8000/todos \
  -H "Content-Type: application/json" \
  -d '{"title": "Estudar FastAPI", "description": "Capítulo 3"}'
```

## Testes

```bash
pytest                              # executa todos
pytest --cov=app --cov-report=term-missing   # com cobertura
```

- `tests/test_unit.py`: schemas Pydantic e camada CRUD.
- `tests/test_integration.py`: endpoints HTTP com banco SQLite em memória (override de `get_db`).
- `tests/test_parte1.py`: fluxo CRUD da versão em memória.

## Decisões de projeto

- Separação em camadas (rotas → crud → modelos), com injeção de dependência (`Depends(get_db)`).
- Schemas Pydantic separados do modelo ORM.
- Testes isolados: cada teste usa um banco SQLite em memória novo.
