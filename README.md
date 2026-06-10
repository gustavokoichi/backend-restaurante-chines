# 🥡 Restaurante Chinês — Backend

API REST para gerenciamento do cardápio de um restaurante chinês.

## Tecnologias

- **FastAPI** — framework web moderno e assíncrono
- **SQLAlchemy** — ORM para banco de dados
- **Pydantic** — validação e serialização de dados
- **SQLite** — banco de dados local

## Arquitetura

```
backend/
├── main.py
└── app/
    ├── database.py        # Configuração SQLAlchemy + sessão
    ├── models/            # Modelos ORM (tabelas)
    ├── schemas/           # DTOs com validação Pydantic
    ├── controllers/       # Regras de negócio
    └── routes/            # Endpoints HTTP
```

## Endpoints

| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/api/v1/pratos` | Lista todos os pratos |
| GET | `/api/v1/pratos/{id}` | Busca prato por ID |
| POST | `/api/v1/pratos` | Cadastra novo prato |
| PUT | `/api/v1/pratos/{id}` | Atualiza prato |
| DELETE | `/api/v1/pratos/{id}` | Remove prato |

## Como rodar

```bash
py -3.12 -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

Documentação disponível em: `http://localhost:8000/docs`

## Categorias disponíveis

`Entradas` `Sopas` `Frutos do Mar` `Carnes` `Aves` `Vegetariano` `Massas` `Arroz` `Sobremesas` `Bebidas`
