#!/usr/bin/env python3
"""
Standalone ChromaDB HTTP server.
Deployed as a separate Render web service so the backend can connect via HTTP.
Data is persisted to /data (Render persistent disk).
"""
import os
import chromadb
from chromadb.server.fastapi import ChromaServer, ChromaAPIRouter
from fastapi import FastAPI

PERSIST_DIR = os.getenv("CHROMA_PERSIST_DIR", "/data/chroma")
PORT = int(os.getenv("PORT", 8001))

os.makedirs(PERSIST_DIR, exist_ok=True)

settings = chromadb.config.Settings(
    chroma_db_impl="duckdb+parquet",
    persist_directory=PERSIST_DIR,
    anonymized_telemetry=False,
    allow_reset=False,
)

server = ChromaServer(settings=settings)
app = server.app()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=PORT)
