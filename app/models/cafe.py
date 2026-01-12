from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class Cafe(Base):
    __tablename__ = "cafes"
    
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    endereco = Column(String)
    telefone = Column(String)
    email = Column(String)

    gerente_id = Column(Integer, ForeignKey("users.id"), nullable=True)

    orcamento_mensal = Column(Float, default=0.0)
    meta_faturamento = Column(Float, default=0.0)
    
    hora_abertura = Column(String, default="08:00")
    hora_fechamento = Column(String, default="20:00")
    
    horas_extras_auto_aprovacao = Column(Boolean, default=False)
    tolerancia_minutos = Column(Integer, default=10)
    limite_horas_extras_diario = Column(Integer, default=2)
    
    is_active = Column(Boolean, default=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<Cafe {self.nome}>"