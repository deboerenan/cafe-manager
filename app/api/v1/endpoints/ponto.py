from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.core.security import get_current_user
from app.models.user import User
from app.schemas.ponto import PontoCreate, PontoResponse, TipoRegistro
from app.crud.ponto import (
    criar_registro_ponto, 
    get_registros_hoje,
    get_ultimo_registro
)

router = APIRouter()

@router.post("/registrar", response_model=PontoResponse)
def registrar_ponto(
    ponto: PontoCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Registra ponto (entrada, pausa, retorno, saída)"""
    
    # Verifica se usuário pertence ao café
    if current_user.cafe_id != ponto.cafe_id:
        raise HTTPException(status_code=403, detail="Usuário não pertence a este café")
    
    # Cria registro
    registro = criar_registro_ponto(db, ponto, current_user.id)
    
    return registro

@router.get("/meus-registros", response_model=List[PontoResponse])
def listar_meus_registros(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Lista registros do usuário logado hoje"""
    registros = get_registros_hoje(db, current_user.id)
    return registros

@router.get("/estado-atual")
def verificar_estado_atual(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Retorna estado atual do usuário"""
    ultimo_registro = get_ultimo_registro(db, current_user.id)
    
    if not ultimo_registro:
        return {"estado": "fora", "proximo_botao": "entrada"}
    
    # Lógica simples para próximo botão
    if ultimo_registro.tipo == "entrada":
        return {"estado": "trabalhando", "proximo_botao": "pausa"}
    elif ultimo_registro.tipo == "pausa":
        return {"estado": "pausa", "proximo_botao": "retorno"}
    elif ultimo_registro.tipo == "retorno":
        return {"estado": "trabalhando", "proximo_botao": "saida"}
    else:  # saida
        return {"estado": "fora", "proximo_botao": "entrada"}

@router.get("/teste")
def teste_ponto():
    """Endpoint de teste"""
    return {"mensagem": "Sistema de ponto funcionando!"}
