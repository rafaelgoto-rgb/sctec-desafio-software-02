"""
Configuração e sessão do banco de dados.
SQLite para desenvolvimento; trocar URL para PostgreSQL em produção.
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.ext.declarative import declarative_base

SQLALCHEMY_DATABASE_URL = "sqlite:///./empreendimentos.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db() -> Session:
    """Dependência para injeção de sessão nos endpoints."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
