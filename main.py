from fastapi import FastAPI, status
from pydantic import BaseModel
from typing import List
from uuid import uuid4, UUID

# Inicializa o aplicativo FastAPI
app = FastAPI(
    title="API de Acessibilidade Urbana",
    description="Microsserviço de Recepção de Relatos de barreiras arquitetônicas."
)

# Passo 2: Modelagem dos Dados
# Classe base para receber os dados do usuário (POST)
class RelatoCreate(BaseModel):
    tipo_barreira: str  # ex: "Falta de rampa", "Buraco"
    latitude: float     # Coordenada fictícia
    longitude: float    # Coordenada fictícia
    status: str = "Registrado"

# Classe para o relato completo armazenado (incluindo ID)
class Relato(RelatoCreate):
    id: UUID

# Lista em memória para armazenar os relatos
db_relatos: List[Relato] = []

# Passo 3: Desenvolvimento dos Endpoints

# 1. POST /relatos
@app.post("/relatos", status_code=status.HTTP_201_CREATED, response_model=Relato)
def registrar_relato(relato: RelatoCreate):
    """
    Recebe os dados em formato JSON e adiciona à lista em memória.
    Retorna status 201 Created.
    """
    novo_relato = Relato(
        id=uuid4(), # Gera um UUID único automaticamente
        tipo_barreira=relato.tipo_barreira,
        latitude=relato.latitude,
        longitude=relato.longitude,
        status=relato.status
    )
    db_relatos.append(novo_relato)
    return novo_relato

# 2. GET /relatos
@app.get("/relatos", response_model=List[Relato])
def listar_relatos():
    """
    Retorna a lista completa de todas as barreiras reportadas em formato JSON.
    """
    return db_relatos