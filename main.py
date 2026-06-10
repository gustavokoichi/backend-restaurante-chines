from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import pratos
from app.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Restaurante Chinês API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(pratos.router, prefix="/api/v1", tags=["Pratos"])

@app.get("/")
def root():
    return {"message": "API do Restaurante Chinês 🥡"}
