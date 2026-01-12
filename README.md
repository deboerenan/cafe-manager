# ☕ Café Manager

Sistema de gestão para cafés e pequenas redes.

## 🚀 Tecnologias
- Backend: Python + FastAPI
- Database: PostgreSQL/SQLite
- Autenticação: JWT

## 📦 Instalação

1. Clone o repositório
2. Crie ambiente virtual: `python -m venv venv`
3. Ative: `venv\Scripts\activate` (Windows)
4. Instale dependências: `pip install -r requirements.txt`
5. Execute: `uvicorn app.main:app --reload`

## 📚 Documentação API
Acesse: `http://localhost:8000/docs`

## 👥 Tipos de Usuários
- **Dono**: Acesso completo a todas unidades
- **Gerente**: Gerencia uma ou mais unidades  
- **Funcionário**: Bate ponto, vê seus horários