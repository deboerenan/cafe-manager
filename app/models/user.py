from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from datetime import datetime
from app.database import Base

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    
    # Informações de login
    email = Column(String, unique=True, index=True, nullable=False)
    username = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    
    # Informações pessoais
    full_name = Column(String)
    phone = Column(String, nullable=True)
    
    # Papel no sistema
    role = Column(String, default="funcionario")  # dono, gerente, funcionario
    
    # Status
    is_active = Column(Boolean, default=True)
    
    # Unidade (café) onde trabalha
    cafe_id = Column(Integer, nullable=True)  # Vamos criar modelo Cafe depois
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<User {self.username} ({self.role})>"