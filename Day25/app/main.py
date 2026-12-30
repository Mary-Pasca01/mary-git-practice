"""
Day 25 - FastAPI Application
"""

from fastapi import FastAPI

from pydantic import (
    BaseModel,
    Field,
    ConfigDict
)

from app.analyzer import analyze_execution


app = FastAPI(
    title="Day 25 - AI Agent Reliability API",
    description=(
        "CI-ready FastAPI application "
        "for analyzing AI agent executions."
    ),
    version="1.0.0"
)


class AnalyzeRequest(BaseModel):

    model_config = ConfigDict(
        extra="forbid"
    )

    agent_name: str = Field(
        min_length=1,
        max_length=100
    )

    latency_ms: float = Field(
        ge=0
    )

    retries: int = Field(
        ge=0
    )

    status: str


@app.get("/")
def home():

    return {
        "message": "Day25 AI Agent Reliability API",
        "status": "running"
    }


@app.get("/health")
def health():

    return {
        "status": "healthy"
    }


@app.post("/analyze")
def analyze(request: AnalyzeRequest):

    return analyze_execution(
        agent_name=request.agent_name,
        latency_ms=request.latency_ms,
        retries=request.retries,
        status=request.status
    )