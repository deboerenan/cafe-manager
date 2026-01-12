from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey, Float
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class RegistroPonto(Base):
    __tablename__ = "registros_ponto"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    cafe_id = Column(Integer, ForeignKey("cafes.id"), nullable=False)
    tipo = Column(String(20), nullable=False)  # entrada, pausa, retorno, saida
    data_hora = Column(DateTime, default=datetime.utcnow, nullable=False)
    
    # Para horas extras
    hora_extra = Column(Boolean, default=False)
    duracao_hora_extra = Column(Float, default=0.0)
    
    # Aprovação
    aprovado = Column(Boolean, default=False)
    aprovado_por = Column(Integer, ForeignKey("users.id"), nullable=True)
    aprovado_em = Column(DateTime, nullable=True)
    
    # Status
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relacionamentos
    user = relationship("User", foreign_keys=[user_id])
    aprovador = relationship("User", foreign_keys=[aprovado_por])
    cafe = relationship("Cafe")
    
    def __repr__(self):
        return f"<RegistroPonto {self.tipo} - {self.user_id}>"
