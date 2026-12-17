import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict, Field

from demo import respond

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
