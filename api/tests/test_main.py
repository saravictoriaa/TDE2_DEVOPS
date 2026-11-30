from fastapi.testclient import TestClient
from app.main import app


def test_verificar_conexao():
    with TestClient(app) as client:
        resposta = client.get("/health")

        assert resposta.status_code == 200
        assert resposta.json()["database"] == "connected"


def test_cadastrar_e_listar_tarefa():
    with TestClient(app) as client:

        cadastro = client.post(
            "/tasks",
            json={"title": "Estudar Docker"}
        )

        assert cadastro.status_code == 201

        tarefa_id = cadastro.json()["id"]

        consulta = client.get("/tasks")

        assert consulta.status_code == 200
        assert any(
            tarefa["id"] == tarefa_id
            for tarefa in consulta.json()
        )