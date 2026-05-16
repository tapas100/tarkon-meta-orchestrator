from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Tarkon Meta Orchestrator", version="0.1.0")


@app.get("/health")
async def health() -> dict:
    return {"status": "ok", "service": "tarkon-meta-orchestrator"}


@app.get("/platform/state")
async def platform_state() -> dict:
    raise NotImplementedError("Meta orchestrator not yet implemented")


@app.post("/platform/route")
async def route_request(payload: dict) -> dict:
    raise NotImplementedError("Meta orchestrator not yet implemented")
