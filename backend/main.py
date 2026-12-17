import os
from typing import Literal
from uuid import uuid4

from fastapi import Depends, FastAPI
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict, Field

from demo import respond
from discovery_sample import FrozenProviders, ProviderUnavailable, sample_run

app = FastAPI(title="Atoms Research", version="0.1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[os.getenv("FRONTEND_URL", "http://localhost:5173").rstrip("/")],
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)


class Request(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    query: str = Field(min_length=1, max_length=300)


class Response(BaseModel):
    lines: list[str]


@app.get("/health")
def health():
    return {"service": "atoms-research", "mode": "demo", "status": "ok"}


@app.post("/api/v1/demo")
def demo(body: Request) -> Response:
    return Response(lines=respond(body.query))


class SampleDiscovery(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    niche: str = Field(min_length=1, max_length=100)
    windowHours: Literal[24, 48, 168] = 48
    limit: int = Field(default=10, ge=1, le=10)


@app.post("/api/v1/demo/discovery")
def sample_discovery(body: SampleDiscovery, providers: FrozenProviders = Depends(FrozenProviders)):
    try:
        return sample_run(providers, body.niche, body.windowHours, body.limit)
    except ProviderUnavailable:
        return JSONResponse(status_code=503, content={
            "error": {"code": "PROVIDER_UNAVAILABLE", "message": "Discovery is temporarily unavailable.",
                      "retryable": True}, "requestId": str(uuid4())})
