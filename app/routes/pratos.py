from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from typing import Optional
from app.database import get_db
from app.schemas.prato import PratoCreate, PratoUpdate, PratoResponse, PratoListResponse
from app.controllers import prato_controller

router = APIRouter()

@router.get("/pratos", response_model=PratoListResponse)
def listar(skip: int = 0, limit: int = 100,
           categoria: Optional[str] = None, disponivel: Optional[bool] = None,
           busca: Optional[str] = None, db: Session = Depends(get_db)):
    return prato_controller.listar_pratos(db, skip, limit, categoria, disponivel, busca)

@router.get("/pratos/{prato_id}", response_model=PratoResponse)
def obter(prato_id: int, db: Session = Depends(get_db)):
    return prato_controller.obter_prato(db, prato_id)

@router.post("/pratos", response_model=PratoResponse, status_code=status.HTTP_201_CREATED)
def criar(prato: PratoCreate, db: Session = Depends(get_db)):
    return prato_controller.criar_prato(db, prato)

@router.put("/pratos/{prato_id}", response_model=PratoResponse)
def atualizar(prato_id: int, prato: PratoUpdate, db: Session = Depends(get_db)):
    return prato_controller.atualizar_prato(db, prato_id, prato)

@router.delete("/pratos/{prato_id}")
def deletar(prato_id: int, db: Session = Depends(get_db)):
    return prato_controller.deletar_prato(db, prato_id)
