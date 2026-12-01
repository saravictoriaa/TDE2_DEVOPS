
import pytest

from app.task_service import TaskService


# TESTES DE NORMALIZAÇÃO

def test_normalizar_titulo():
    resultado = TaskService.normalizar_titulo(
        "  Estudar   Docker  "
    )

    assert resultado == "Estudar Docker"


# TESTES DE VALIDAÇÃO DO TÍTULO

@pytest.mark.parametrize(
    "titulo",
    [
        "Estudar Docker",
        "A" * 200
    ]
)
def test_validar_titulo_aceita_valores_validos(titulo):
    resultado = TaskService.validar_titulo(titulo)

    assert resultado == titulo


@pytest.mark.parametrize(
    "titulo",
    [
        "",
        "   ",
        "\t\n",
        "A" * 201
    ]
)
def test_validar_titulo_rejeita_valores_invalidos(titulo):
    with pytest.raises(ValueError):
        TaskService.validar_titulo(titulo)


# TESTES DE VALIDAÇÃO DO ESTADO

@pytest.mark.parametrize(
    "estado",
    [True, False]
)
def test_validar_estado_aceita_booleanos(estado):
    resultado = TaskService.validar_estado_conclusao(estado)

    assert resultado is estado


@pytest.mark.parametrize(
    "estado",
    ["true", 1, None]
)
def test_validar_estado_rejeita_valores_invalidos(estado):
    with pytest.raises(ValueError):
        TaskService.validar_estado_conclusao(estado)

def test_falha_proposital_pipeline():
    assert 1 == 2, "Falha proposital para validar o GitHub Actions."