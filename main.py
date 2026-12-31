"""Web server of the fraud case assistant."""

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse

ROOT = Path(__file__).parent

app = FastAPI(title="Fraud Case Assistant")


@app.get("/")
def page():
    return FileResponse(ROOT / "static" / "index.html")


@app.get("/health")
def health():
    return {"status": "ok"}
