from sqlalchemy.orm import Session
from fastapi import HTTPException
from datetime import datetime
from app.models.ponto import RegistroPonto
from app.schemas.ponto import PontoCreate, TipoRegistro


from app.schemas.ponto import PontoCreate, TipoRegistro

def criar_registro_ponto(db: Session, ponto: PontoCreate, user_id: int):
    # Pega o último registro do usuário
    ultimo = db.query(RegistroPonto)\
        .filter(RegistroPonto.user_id == user_id)\
        .order_by(RegistroPonto.data_hora.desc())\
        .first()

    # Valida sequência de registro
    if ultimo:
        ultimo_tipo = TipoRegistro(ultimo.tipo)  # converte string do DB para Enum
        if ultimo_tipo == TipoRegistro.entrada and ponto.tipo not in [TipoRegistro.pausa, TipoRegistro.saida]:
            raise HTTPException(status_code=400, detail="Após entrada só é permitido registrar pausa ou saída")
        elif ultimo_tipo == TipoRegistro.pausa and ponto.tipo != TipoRegistro.retorno:
            raise HTTPException(status_code=400, detail="Após pausa só é permitido registrar retorno")
        elif ultimo_tipo == TipoRegistro.retorno and ponto.tipo not in [TipoRegistro.pausa, TipoRegistro.saida]:
            raise HTTPException(status_code=400, detail="Após retorno só é permitido registrar pausa ou saída")
        elif ultimo_tipo == TipoRegistro.saida and ponto.tipo != TipoRegistro.entrada:
            raise HTTPException(status_code=400, detail="Após saída só é permitido registrar entrada (novo dia)")
    else:
        # Sem registro anterior → só permite entrada
        if ponto.tipo != TipoRegistro.entrada:
            raise HTTPException(status_code=400, detail="O primeiro registro do dia deve ser entrada")

    # Cria o registro
    db_registro = RegistroPonto(
        user_id=user_id,
        cafe_id=ponto.cafe_id,
        tipo=ponto.tipo.value,
        data_hora=datetime.utcnow()
    )

    db.add(db_registro)
    db.commit()
    db.refresh(db_registro)

    return db_registro
