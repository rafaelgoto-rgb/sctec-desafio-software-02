"""
Entrada da API - Cadastro de Empreendimentos Catarinenses.
Desafio IA para DEVs (SCTEC) - Desafio Prático de Software.

Monta rotas (models, routes, services, database) conforme README.
"""
from contextlib import asynccontextmanager

from fastapi import FastAPI

from database import engine, Base
from models.empreendimento import Empreendimento  # noqa: F401 - registra tabela
from routes.empreendimentos import router as empreendimentos_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Cria tabelas ao subir a aplicação."""
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="Cadastro de Empreendimentos Catarinenses",
    description="API CRUD para gerenciamento de empreendimentos em Santa Catarina",
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(empreendimentos_router)


@app.get("/")
def root() -> dict:
    """Health check."""
    return {"status": "ok", "projeto": "empreendimentos-sc"}
