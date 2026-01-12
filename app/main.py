from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.database import engine, Base
from app.api.v1.endpoints import auth, users, cafes, ponto

# Cria tabelas no banco
Base.metadata.create_all(bind=engine)

# Cria app FastAPI
app = FastAPI(
    title="Café Manager API",
    description="API para gestão de cafés e controle de ponto",
    version="1.0.0"
)

# Configura CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Inclui rotas
app.include_router(auth.router, prefix="/api/v1/auth", tags=["Autenticação"])
app.include_router(users.router, prefix="/api/v1/users", tags=["Usuários"])
app.include_router(cafes.router, prefix="/api/v1/cafes", tags=["Cafés"])
app.include_router(ponto.router, prefix="/api/v1/ponto", tags=["Ponto"])

@app.get("/")
def root():
    return {
        "message": "Bem-vindo ao Café Manager API!",
        "docs": "/docs",
        "version": "1.0.0"
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}
