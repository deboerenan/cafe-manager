from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.schemas.cafe import CafeCreate, CafeResponse
from app.crud.cafe import get_cafe, get_cafes, create_cafe

router = APIRouter()

@router.get("/", response_model=List[CafeResponse])
def read_cafes(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    cafes = get_cafes(db, skip=skip, limit=limit)
    return cafes

@router.get("/{cafe_id}", response_model=CafeResponse)
def read_cafe(
    cafe_id: int,
    db: Session = Depends(get_db)
):
    db_cafe = get_cafe(db, cafe_id=cafe_id)
    if db_cafe is None:
        raise HTTPException(status_code=404, detail="Café não encontrado")
    return db_cafe

@router.post("/", response_model=CafeResponse)
def create_new_cafe(
    cafe: CafeCreate,
    db: Session = Depends(get_db)
):
    return create_cafe(db, cafe=cafe)
