import os
import time
from contextlib import asynccontextmanager

import psycopg
from psycopg.rows import dict_row
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field


DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://app:devpassword@db:5432/tasksdb"
)


def conectar():
    return psycopg.connect(
        DATABASE_URL,
        row_factory=dict_row
    )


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


@asynccontextmanager
async def lifespan(app: FastAPI):
    inicializar_banco()
    yield


app = FastAPI(
    title="Sistema de Cadastro de Tarefas",
    lifespan=lifespan
)


class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)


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
            status_code=503,
            detail="Banco de dados indisponível"
        ) from erro


@app.get("/tasks")
def listar_tarefas():
    with conectar() as conn:
        tarefas = conn.execute(
            "SELECT * FROM tasks ORDER BY id"
        ).fetchall()

    return tarefas


@app.post("/tasks", status_code=201)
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