"""
Serviço de negócio para empreendimentos: CRUD com sessão injetada.
Suporta listagem com filtro por ativo e paginação (limit/offset).
"""
from typing import List, Optional

from sqlalchemy.orm import Session
from sqlalchemy import select

from models.empreendimento import (
    Empreendimento,
    EmpreendimentoCreate,
    EmpreendimentoUpdate,
)


class EmpreendimentoService:
    """Operações de persistência e regras de negócio."""

    @staticmethod
    def create(db: Session, payload: EmpreendimentoCreate) -> Empreendimento:
        """Cadastra novo empreendimento."""
        obj = Empreendimento(
            nome_empreendimento=payload.nome_empreendimento,
            nome_empreendedor=payload.nome_empreendedor,
            municipio=payload.municipio,
            segmento=payload.segmento,
            email_contato=payload.email_contato,
            ativo=payload.ativo,
        )
        db.add(obj)
        db.commit()
        db.refresh(obj)
        return obj

    @staticmethod
    def listar(
        db: Session,
        ativo: Optional[bool] = None,
        limit: int = 50,
        offset: int = 0,
    ) -> List[Empreendimento]:
        """Lista com filtro por ativo (soft delete) e paginação."""
        q = select(Empreendimento)
        if ativo is not None:
            q = q.where(Empreendimento.ativo == ativo)
        q = q.limit(limit).offset(offset)
        return list(db.execute(q).scalars().all())

    @staticmethod
    def get_by_id(db: Session, id: int) -> Optional[Empreendimento]:
        """Busca por id."""
        return db.get(Empreendimento, id)

    @staticmethod
    def update(
        db: Session, id: int, payload: EmpreendimentoUpdate
    ) -> Optional[Empreendimento]:
        """Atualiza empreendimento (campos enviados)."""
        obj = db.get(Empreendimento, id)
        if not obj:
            return None
        data = payload.model_dump(exclude_unset=True)
        for k, v in data.items():
            setattr(obj, k, v)
        db.commit()
        db.refresh(obj)
        return obj

    @staticmethod
    def soft_delete(db: Session, id: int) -> bool:
        """Marca como inativo (soft delete)."""
        obj = db.get(Empreendimento, id)
        if not obj:
            return False
        obj.ativo = False
        db.commit()
        return True
