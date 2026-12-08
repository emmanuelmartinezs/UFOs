"""EMMETT AI service: a small API for AI features plus the HTML5 front end."""

from pathlib import Path
from typing import Literal

import anthropic
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from . import config
from .claude_client import ClaudeRefusal, ask_claude

app = FastAPI(title="EMMETT AI", version="0.1.0")


class ChatMessage(BaseModel):
    role: Literal["user", "assistant"]
    content: str = Field(min_length=1, max_length=20000)


class ChatRequest(BaseModel):
    messages: list[ChatMessage] = Field(min_length=1, max_length=50)


class ChatResponse(BaseModel):
    reply: str


@app.get("/api/health")
def health() -> dict:
    return {"status": "ok", "model": config.CLAUDE_MODEL}


@app.post("/api/chat", response_model=ChatResponse)
def chat(request: ChatRequest) -> ChatResponse:
    if request.messages[-1].role != "user":
        raise HTTPException(status_code=422, detail="The last message must be from the user.")
    try:
        reply = ask_claude([m.model_dump() for m in request.messages])
    except ClaudeRefusal:
        raise HTTPException(status_code=422, detail="The assistant can't help with that request.")
    except anthropic.AuthenticationError:
        raise HTTPException(status_code=500, detail="AI service is not configured (check ANTHROPIC_API_KEY).")
    except anthropic.RateLimitError:
        raise HTTPException(status_code=429, detail="Too many requests. Try again shortly.")
    except anthropic.APIStatusError as exc:
        raise HTTPException(status_code=502, detail=f"AI service error ({exc.status_code}).")
    except anthropic.APIConnectionError:
        raise HTTPException(status_code=503, detail="Could not reach the AI service.")
    return ChatResponse(reply=reply)


# Serve the HTML5 front end from /web at the site root.
WEB_DIR = Path(__file__).resolve().parents[2] / "web"
if WEB_DIR.is_dir():
    app.mount("/", StaticFiles(directory=WEB_DIR, html=True), name="web")
