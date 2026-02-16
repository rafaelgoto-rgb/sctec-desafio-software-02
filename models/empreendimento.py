"""
Modelo de domínio e schemas Pydantic para Empreendimento.
Campos obrigatórios conforme edital do desafio IA para DEVs.
"""
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field, ConfigDict
from sqlalchemy import Boolean, Column, Integer, String, Enum as SQLEnum

from database import Base


class Segmento(str, Enum):
    """Segmento de atuação do empreendimento (edital)."""
    TECNOLOGIA = "Tecnologia"
    COMERCIO = "Comércio"
    INDUSTRIA = "Indústria"
    SERVICOS = "Serviços"
    AGRONEGOCIO = "Agronegócio"


class Empreendimento(Base):
    """Modelo SQLAlchemy: tabela de empreendimentos (soft delete via ativo)."""
    __tablename__ = "empreendimentos"

    id = Column(Integer, primary_key=True, index=True)
    nome_empreendimento = Column(String(255), nullable=False, index=True)
    nome_empreendedor = Column(String(255), nullable=False)
    municipio = Column(String(120), nullable=False)
    segmento = Column(SQLEnum(Segmento), nullable=False)
    email_contato = Column(String(255), nullable=False)
    ativo = Column(Boolean, nullable=False, default=True)


# --- Schemas Pydantic (request/response) ---

class EmpreendimentoBase(BaseModel):
    """Campos comuns para criação e atualização."""
    nome_empreendimento: str = Field(..., min_length=1, max_length=255)
    nome_empreendedor: str = Field(..., min_length=1, max_length=255)
    municipio: str = Field(..., min_length=1, max_length=120)
    segmento: Segmento
    email_contato: str = Field(..., min_length=1, max_length=255)
    ativo: bool = True


class EmpreendimentoCreate(EmpreendimentoBase):
    """Schema para criação de empreendimento."""


class EmpreendimentoUpdate(BaseModel):
    """Schema para atualização parcial."""
    nome_empreendimento: Optional[str] = Field(None, min_length=1, max_length=255)
    nome_empreendedor: Optional[str] = Field(None, min_length=1, max_length=255)
    municipio: Optional[str] = Field(None, min_length=1, max_length=120)
    segmento: Optional[Segmento] = None
    email_contato: Optional[str] = Field(None, min_length=1, max_length=255)
    ativo: Optional[bool] = None


class EmpreendimentoResponse(EmpreendimentoBase):
    """Schema de resposta com id."""
    id: int
    model_config = ConfigDict(from_attributes=True)
