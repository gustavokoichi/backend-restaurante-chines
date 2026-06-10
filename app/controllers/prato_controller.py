from sqlalchemy.orm import Session
from sqlalchemy import or_
from fastapi import HTTPException, status
from typing import Optional
from app.models.prato import Prato
from app.schemas.prato import PratoCreate, PratoUpdate

def listar_pratos(db: Session, skip=0, limit=100, categoria=None, disponivel=None, busca=None):
    query = db.query(Prato)
    if categoria:
        query = query.filter(Prato.categoria == categoria)
    if disponivel is not None:
        query = query.filter(Prato.disponivel == disponivel)
    if busca:
        query = query.filter(or_(Prato.nome.ilike(f"%{busca}%"), Prato.descricao.ilike(f"%{busca}%")))
    total = query.count()
    pratos = query.order_by(Prato.nome).offset(skip).limit(limit).all()
    return {"total": total, "pratos": pratos}

def obter_prato(db: Session, prato_id: int):
    prato = db.query(Prato).filter(Prato.id == prato_id).first()
    if not prato:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Prato {prato_id} não encontrado.")
    return prato

def criar_prato(db: Session, data: PratoCreate):
    if db.query(Prato).filter(Prato.nome == data.nome).first():
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=f"Já existe um prato com o nome '{data.nome}'.")
    prato = Prato(**data.model_dump())
    db.add(prato)
    db.commit()
    db.refresh(prato)
    return prato

def atualizar_prato(db: Session, prato_id: int, data: PratoUpdate):
    prato = obter_prato(db, prato_id)
    dados = data.model_dump(exclude_unset=True)
    if "nome" in dados:
        existente = db.query(Prato).filter(Prato.nome == dados["nome"], Prato.id != prato_id).first()
        if existente:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=f"Já existe outro prato com o nome '{dados['nome']}'.")
    for campo, valor in dados.items():
        setattr(prato, campo, valor)
    db.commit()
    db.refresh(prato)
    return prato

def deletar_prato(db: Session, prato_id: int):
    prato = obter_prato(db, prato_id)
    nome = prato.nome
    db.delete(prato)
    db.commit()
    return {"message": f"Prato '{nome}' deletado com sucesso."}
