from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

from agent import AgentOrchestrator
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(
    title="Ibrahim Fibres AI Agent",
    description="Agentic AI backend for Ibrahim Fibres",
    version="1.0.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


agent = AgentOrchestrator()


class ChatRequest(BaseModel):
    message: str
    session_id: int | None = None
    session_id: Optional[int] = None


@app.get("/")
def root():
    return {
        "status": "online",
        "service": "Ibrahim Fibres AI Agent"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.post("/chat")
def chat(request: ChatRequest):
    try:
        result = agent.process_request(request.message)

        return {
            "session_id": request.session_id,
            **result
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


@app.post("/api/chat")
def api_chat(request: ChatRequest):
    try:
        result = agent.process_request(request.message)

        return {
            "session_id": request.session_id,
            "answer": result.get("answer"),
            "classification": result.get("classification"),
            "evidence": result.get("evidence")
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )