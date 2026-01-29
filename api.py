from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict
from uuid import uuid4
from fastapi.middleware.cors import CORSMiddleware

from routing.tool_registry import TOOL_REGISTRY
from routing.intent_classifier import IntentClassifier
from routing.argument_extractor import ArgumentExtractor
from core.conversation_state import ConversationState
from core.interactive_executor import InteractiveExecutor

app = FastAPI(title="Agent API", version="1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -----------------------------
# Session Store (in-memory)
# -----------------------------

sessions: Dict[str, InteractiveExecutor] = {}


# -----------------------------
# Request / Response Models
# -----------------------------

class ChatRequest(BaseModel):
    message: str
    session_id: str | None = None


class ChatResponse(BaseModel):
    session_id: str
    response: str


# -----------------------------
# Helpers
# -----------------------------

def create_executor():
    state = ConversationState()
    return InteractiveExecutor(
        tools=TOOL_REGISTRY,
        classifier=IntentClassifier(),
        extractor=ArgumentExtractor(),
        state=state
    )


# -----------------------------
# Routes
# -----------------------------

@app.get("/agent/health")
def health():
    return {"status": "ok"}


@app.post("/agent/chat", response_model=ChatResponse)
def chat(req: ChatRequest):

    # create new session
    if not req.session_id:
        session_id = str(uuid4())
        sessions[session_id] = create_executor()
    else:
        session_id = req.session_id

        if session_id not in sessions:
            raise HTTPException(404, "Session not found")

    executor = sessions[session_id]

    try:
        reply = executor.handle_input(req.message)
    except Exception as e:
        raise HTTPException(500, str(e))

    return {
        "session_id": session_id,
        "response": reply
    }


@app.post("/agent/reset")
def reset_session(session_id: str):

    if session_id in sessions:
        sessions.pop(session_id)

    return {"status": "reset", "session_id": session_id}
