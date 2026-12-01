
import os
import time
from contextlib import asynccontextmanager

import psycopg
from psycopg.rows import dict_row

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, field_validator

from app.task_service import TaskService


# CONFIGURAÇÃO DO BANCO DE DADOS

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://app:devpassword@db:5432/tasksdb"
)


# CONEXÃO COM O POSTGRESQL

def conectar():
    return psycopg.connect(
        DATABASE_URL,
        row_factory=dict_row
    )


# INICIALIZAÇÃO DO BANCO DE DADOS

def inicializar_banco():

    for tentativa in range(10):

        try:
            with conectar() as conn:

                conn.execute("""
                    CREATE TABLE IF NOT EXISTS tasks (
                        id SERIAL PRIMARY KEY,
                        title VARCHAR(200) NOT NULL,
                        completed BOOLEAN NOT NULL DEFAULT FALSE
                    )
                """)

            return

        except psycopg.OperationalError:

            if tentativa == 9:
                raise

            time.sleep(2)


# CICLO DE VIDA DA APLICAÇÃO

@asynccontextmanager
async def lifespan(app: FastAPI):
    inicializar_banco()
    yield


# CONFIGURAÇÃO DO FASTAPI

app = FastAPI(
    title="Sistema de Cadastro de Tarefas",
    description="API para gerenciamento de tarefas com PostgreSQL.",
    version="1.0.0",
    lifespan=lifespan
)


# MODELOS DE DADOS

class TaskCreate(BaseModel):
    title: str

    @field_validator("title")
    @classmethod
    def validar_titulo(cls, value):
        return TaskService.validar_titulo(value)


class TaskUpdate(BaseModel):
    completed: bool

    @field_validator("completed", mode="before")
    @classmethod
    def validar_conclusao(cls, value):
        return TaskService.validar_estado_conclusao(value)


# VERIFICAR DISPONIBILIDADE DA API E DO BANCO

@app.get("/health")
def health():

    try:
        with conectar() as conn:
            conn.execute("SELECT 1")

        return {
            "status": "online",
            "database": "connected"
        }

    except psycopg.Error as erro:

        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Banco de dados indisponível"
        ) from erro


# LISTAR TAREFAS

@app.get("/tasks")
def listar_tarefas():

    with conectar() as conn:

        tarefas = conn.execute(
            """
            SELECT *
            FROM tasks
            ORDER BY id DESC
            """
        ).fetchall()

    return tarefas


# CADASTRAR TAREFA

@app.post(
    "/tasks",
    status_code=status.HTTP_201_CREATED
)
def cadastrar_tarefa(tarefa: TaskCreate):

    with conectar() as conn:

        resultado = conn.execute(
            """
            INSERT INTO tasks (title)
            VALUES (%s)
            RETURNING *
            """,
            (tarefa.title,)
        ).fetchone()

    return resultado


# CONCLUIR OU REABRIR TAREFA

@app.patch("/tasks/{task_id}")
def atualizar_tarefa(
    task_id: int,
    dados: TaskUpdate
):

    with conectar() as conn:

        tarefa = conn.execute(
            """
            UPDATE tasks
            SET completed = %s
            WHERE id = %s
            RETURNING *
            """,
            (dados.completed, task_id)
        ).fetchone()

    if tarefa is None:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tarefa não encontrada"
        )

    return tarefa


# EXCLUIR TAREFA

@app.delete("/tasks/{task_id}")
def excluir_tarefa(task_id: int):

    with conectar() as conn:

        tarefa = conn.execute(
            """
            DELETE FROM tasks
            WHERE id = %s
            RETURNING id
            """,
            (task_id,)
        ).fetchone()

    if tarefa is None:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tarefa não encontrada"
        )

    return {
        "message": "Tarefa excluída com sucesso",
        "id": tarefa["id"]
    }
