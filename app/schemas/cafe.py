from pydantic import BaseModel, validator
from typing import Optional
from datetime import datetime

class CafeBase(BaseModel):
    nome: str
    endereco: Optional[str] = None
    telefone: Optional[str] = None
    email: Optional[str] = None
    gerente_id: Optional[int] = None
    orcamento_mensal: float = 0.0
    meta_faturamento: float = 0.0
    hora_abertura: str = "08:00"
    hora_fechamento: str = "20:00"
    horas_extras_auto_aprovacao: bool = False
    tolerancia_minutos: int = 10
    limite_horas_extras_diario: int = 2
    
    @validator('hora_abertura', 'hora_fechamento')
    def validate_hour_format(cls, v):
        try:
            datetime.strptime(v, "%H:%M")
            return v
        except ValueError:
            raise ValueError('Formato de hora inválido. Use HH:MM')
    
    @validator('tolerancia_minutos')
    def validate_tolerancia(cls, v):
        if v < 0 or v > 60:
            raise ValueError('Tolerância deve estar entre 0 e 60 minutos')
        return v

class CafeCreate(CafeBase):
    pass

class CafeResponse(CafeBase):
    id: int
    is_active: bool
    created_at: datetime
    
    class Config:
        from_attributes = True