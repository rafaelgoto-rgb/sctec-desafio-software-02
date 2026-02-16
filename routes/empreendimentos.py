"""
Rotas CRUD de empreendimentos.
Pydantic para request/response, códigos HTTP explícitos e injeção de sessão.
"""
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from database import get_db
from models.empreendimento import (
    EmpreendimentoCreate,
    EmpreendimentoUpdate,
    EmpreendimentoResponse,
)
from services.empreendimento_service import EmpreendimentoService

router = APIRouter(prefix="/empreendimentos", tags=["empreendimentos"])


@router.get(
    "",
    response_model=list[EmpreendimentoResponse],
    status_code=status.HTTP_200_OK,
    summary="Lista empreendimentos",
)
def listar_empreendimentos(
    ativo: Optional[bool] = Query(None, description="Filtrar por ativo"),
    limit: int = Query(50, ge=1, le=100, description="Máximo de registros"),
    offset: int = Query(0, ge=0, description="Offset paginação"),
    db: Session = Depends(get_db),
) -> list[EmpreendimentoResponse]:
    """Lista empreendimentos com filtro e paginação."""
    itens = EmpreendimentoService.listar(
        db, ativo=ativo, limit=limit, offset=offset
    )
    return [EmpreendimentoResponse.model_validate(e) for e in itens]


@router.get(
    "/{id}",
    response_model=EmpreendimentoResponse,
    status_code=status.HTTP_200_OK,
    summary="Busca por id",
)
def obter_empreendimento(
    id: int,
    db: Session = Depends(get_db),
) -> EmpreendimentoResponse:
    """Retorna um empreendimento pelo id."""
    obj = EmpreendimentoService.get_by_id(db, id)
    if not obj:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Empreendimento não encontrado",
        )
    return EmpreendimentoResponse.model_validate(obj)


@router.post(
    "",
    response_model=EmpreendimentoResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Cadastra empreendimento",
)
def cadastrar_empreendimento(
    payload: EmpreendimentoCreate,
    db: Session = Depends(get_db),
) -> EmpreendimentoResponse:
    """Cadastra novo empreendimento com validação Pydantic."""
    obj = EmpreendimentoService.create(db, payload)
    return EmpreendimentoResponse.model_validate(obj)


@router.patch(
    "/{id}",
    response_model=EmpreendimentoResponse,
    status_code=status.HTTP_200_OK,
    summary="Atualiza empreendimento",
)
def atualizar_empreendimento(
    id: int,
    payload: EmpreendimentoUpdate,
    db: Session = Depends(get_db),
) -> EmpreendimentoResponse:
    """Atualiza campos enviados (parcial)."""
    obj = EmpreendimentoService.update(db, id, payload)
    if not obj:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Empreendimento não encontrado",
        )
    return EmpreendimentoResponse.model_validate(obj)


@router.delete(
    "/{id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Remove (soft delete)",
)
def remover_empreendimento(
    id: int,
    db: Session = Depends(get_db),
) -> None:
    """Marca empreendimento como inativo (soft delete)."""
    ok = EmpreendimentoService.soft_delete(db, id)
    if not ok:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Empreendimento não encontrado",
        )
