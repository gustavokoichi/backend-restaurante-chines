from pydantic import BaseModel, Field, field_validator
from typing import Optional
from datetime import datetime

CATEGORIAS_VALIDAS = [
    "Entradas", "Sopas", "Frutos do Mar", "Carnes",
    "Aves", "Vegetariano", "Massas", "Arroz", "Sobremesas", "Bebidas"
]

class PratoBase(BaseModel):
    nome: str = Field(..., min_length=2, max_length=100)
    descricao: Optional[str] = Field(None, max_length=500)
    preco: float = Field(..., gt=0)
    categoria: str
    disponivel: bool = True
    imagem_url: Optional[str] = None

    @field_validator("categoria")
    @classmethod
    def categoria_valida(cls, v):
        if v not in CATEGORIAS_VALIDAS:
            raise ValueError(f"Categoria inválida. Opções: {', '.join(CATEGORIAS_VALIDAS)}")
        return v

class PratoCreate(PratoBase):
    pass

class PratoUpdate(BaseModel):
    nome: Optional[str] = Field(None, min_length=2, max_length=100)
    descricao: Optional[str] = None
    preco: Optional[float] = Field(None, gt=0)
    categoria: Optional[str] = None
    disponivel: Optional[bool] = None
    imagem_url: Optional[str] = None

    @field_validator("categoria")
    @classmethod
    def categoria_valida(cls, v):
        if v is not None and v not in CATEGORIAS_VALIDAS:
            raise ValueError(f"Categoria inválida. Opções: {', '.join(CATEGORIAS_VALIDAS)}")
        return v

class PratoResponse(PratoBase):
    id: int
    criado_em: datetime
    atualizado_em: Optional[datetime] = None

    class Config:
        from_attributes = True

class PratoListResponse(BaseModel):
    total: int
    pratos: list[PratoResponse]
