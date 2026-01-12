# criar_usuario_teste.py
from app.database import SessionLocal
from app.models.user import User
from datetime import datetime

db = SessionLocal()

# Verifica se já existe
if not db.query(User).filter(User.id == 1).first():
    user = User(
        id=1,
        nome="Teste",
        email="teste@teste.com",
        senha="hash_fake",  # só para teste, não precisa do hash real
        cafe_id=1,
        is_active=True,
        created_at=datetime.utcnow()
    )
    db.add(user)
    db.commit()
    print("Usuário de teste criado com sucesso!")
else:
    print("Usuário de teste já existe.")

db.close()
