from sqlalchemy.orm import Session
from app.models.cafe import Cafe
from app.schemas.cafe import CafeCreate

def get_cafe(db: Session, cafe_id: int):
    return db.query(Cafe).filter(Cafe.id == cafe_id).first()

def get_cafe_by_name(db: Session, nome: str):
    return db.query(Cafe).filter(Cafe.nome == nome).first()

def get_cafes(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Cafe).offset(skip).limit(limit).all()

def create_cafe(db: Session, cafe: CafeCreate):
    db_cafe = Cafe(
        nome=cafe.nome,
        endereco=cafe.endereco,
        telefone=cafe.telefone,
        email=cafe.email,
        gerente_id=cafe.gerente_id,
        orcamento_mensal=cafe.orcamento_mensal,
        meta_faturamento=cafe.meta_faturamento,
        hora_abertura=cafe.hora_abertura,
        hora_fechamento=cafe.hora_fechamento,
        horas_extras_auto_aprovacao=cafe.horas_extras_auto_aprovacao,
        tolerancia_minutos=cafe.tolerancia_minutos,
        limite_horas_extras_diario=cafe.limite_horas_extras_diario
    )
    
    db.add(db_cafe)
    db.commit()
    db.refresh(db_cafe)
    
    return db_cafe