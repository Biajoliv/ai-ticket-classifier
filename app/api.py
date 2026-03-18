from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from src.agent import prever_prioridade

app = FastAPI(title="AI Ticket Classifier API")

# ===============================
# SCHEMA (estrutura do JSON)
# ===============================

class TicketRequest(BaseModel):
    categoria: str
    tempo: int

# ========================================================
# ENDPOINT POST /prever - recebe dados e retorna prioridade
# ========================================================

@app.post("/prever")
def prever(dados: TicketRequest):

    categorias_validas = ["infra", "software", "suporte"]

    if dados.categoria not in categorias_validas:
        raise HTTPException(status_code=400, detail="Categoria inválida")

    if dados.tempo < 0:
        raise HTTPException(status_code=400, detail="Tempo inválido")

    prioridade = prever_prioridade(dados.categoria, dados.tempo)

    return {"prioridade": prioridade}