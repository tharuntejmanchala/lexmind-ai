from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.storage.mongodb import init_db
from app.storage.qdrant import init_qdrant
from app.storage.neo4j import init_neo4j
from app.api.v1 import ingestion, cases, search, graph
import os
from dotenv import load_dotenv
import asyncio

load_dotenv()

app = FastAPI(title="LexMind AI API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup_event():
    # Initialize connections to databases
    await init_db()
    await init_qdrant()
    await init_neo4j()

app.include_router(ingestion.router, prefix="/api/v1/ingestion", tags=["Ingestion"])
app.include_router(cases.router, prefix="/api/v1/cases", tags=["Cases"])
app.include_router(search.router, prefix="/api/v1/search", tags=["Search"])
app.include_router(graph.router, prefix="/api/v1/graph", tags=["Graph Explorer"])

@app.get("/")
async def root():
    return {"message": "LexMind AI Backend is running"}
