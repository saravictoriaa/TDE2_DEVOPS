
import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client


def criar_tarefa(client, titulo):
    resposta = client.post(
        "/tasks",
        json={"title": titulo}
    )

    assert resposta.status_code == 201, resposta.text

    return resposta.json()["id"]


def limpar_tarefa(client, task_id):
    client.delete(f"/tasks/{task_id}")


# TESTE 1: VERIFICAR CONEXÃO COM O BANCO

def test_verificar_conexao(client):
    resposta = client.get("/health")

    assert resposta.status_code == 200

    dados = resposta.json()

    assert dados["status"] == "online"
    assert dados["database"] == "connected"


# TESTE 2: CADASTRAR E LISTAR TAREFA

def test_cadastrar_e_listar_tarefa(client):
    tarefa_id = criar_tarefa(
        client,
        "Estudar Docker"
    )

    try:
        resposta = client.get("/tasks")

        assert resposta.status_code == 200

        ids = [
            tarefa["id"]
            for tarefa in resposta.json()
        ]

        assert tarefa_id in ids

    finally:
        limpar_tarefa(client, tarefa_id)


# TESTE 3: REJEITAR TÍTULO VAZIO OU COM ESPAÇOS

def test_rejeitar_titulo_vazio(client):
    resposta = client.post(
        "/tasks",
        json={"title": "   "}
    )

    assert resposta.status_code == 422


# TESTE 4: REJEITAR TÍTULO ACIMA DE 200 CARACTERES

def test_rejeitar_titulo_acima_do_limite(client):
    resposta = client.post(
        "/tasks",
        json={"title": "A" * 201}
    )

    assert resposta.status_code == 422


# TESTE 5: CONCLUIR E REABRIR TAREFA

def test_concluir_e_reabrir_tarefa(client):
    tarefa_id = criar_tarefa(
        client,
        "Testar conclusão"
    )

    try:
        concluir = client.patch(
            f"/tasks/{tarefa_id}",
            json={"completed": True}
        )

        assert concluir.status_code == 200
        assert concluir.json()["completed"] is True

        reabrir = client.patch(
            f"/tasks/{tarefa_id}",
            json={"completed": False}
        )

        assert reabrir.status_code == 200
        assert reabrir.json()["completed"] is False

    finally:
        limpar_tarefa(client, tarefa_id)


# TESTE 6: EXCLUIR TAREFA

def test_excluir_tarefa(client):
    tarefa_id = criar_tarefa(
        client,
        "Testar exclusão"
    )

    try:
        resposta = client.delete(
            f"/tasks/{tarefa_id}"
        )

        assert resposta.status_code == 200

        consulta = client.get("/tasks")

        ids = [
            tarefa["id"]
            for tarefa in consulta.json()
        ]

        assert tarefa_id not in ids

    finally:
        limpar_tarefa(client, tarefa_id)


# TESTE 7: ATUALIZAR TAREFA INEXISTENTE

def test_atualizar_tarefa_inexistente(client):
    resposta = client.patch(
        "/tasks/2147483647",
        json={"completed": True}
    )

    assert resposta.status_code == 404


# TESTE 8: EXCLUIR TAREFA INEXISTENTE

def test_excluir_tarefa_inexistente(client):
    resposta = client.delete(
        "/tasks/2147483647"
    )

    assert resposta.status_code == 404
