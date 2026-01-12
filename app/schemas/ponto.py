from pydantic import BaseModel, validator
from typing import Optional
from datetime import datetime
from enum import Enum

class TipoRegistro(str, Enum):
    entrada = "entrada"
    pausa = "pausa"
    retorno = "retorno"
    saida = "saida"

class PontoBase(BaseModel):
    cafe_id: int
    tipo: TipoRegistro

class PontoCreate(PontoBase):
    pass

class PontoResponse(PontoBase):
    id: int
    user_id: int
    data_hora: datetime
    hora_extra: bool
    duracao_hora_extra: float
    aprovado: bool
    aprovado_por: Optional[int] = None
    aprovado_em: Optional[datetime] = None
    is_active: bool
    created_at: datetime
    
    class Config:
        from_attributes = True
