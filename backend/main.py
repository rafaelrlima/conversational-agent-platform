from pathlib import Path
from dotenv import load_dotenv

load_dotenv(
    Path(__file__).resolve().parent.parent / ".env"
)


from fastapi import FastAPI

from app.api.chat import router as chat_router

from fastapi.middleware.cors import CORSMiddleware


from app.modules.decision_intelligence.router import (
    router as analytics_router,
)

app = FastAPI(
    title="Conversational Agent Platform",
    version="0.1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:4200",
        "http://127.0.0.1:4200",
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Content-Type", "Authorization"],
)


app.include_router(
    chat_router,
    prefix="/api"
)

app.include_router(
    analytics_router,
)

@app.get("/")
def health():

    return {
        "status": "running",
        "application": "conversational-agent-platform"
    }