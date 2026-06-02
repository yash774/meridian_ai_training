from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path

from source.schema import ChatRequest, ChatResponse
from source.agent import FinancialAgent
from source.database import init_db, save_chat

app = FastAPI()

agent = FinancialAgent()

# init DB on startup
@app.on_event("startup")
def startup():
    init_db()

# serve static files
app.mount("/static", StaticFiles(directory="frontend/static"), name="static")


# -------------------
# HEALTH
# -------------------
@app.get("/health")
def health():
    return {"status": "ok"}


# -------------------
# AGENT INFO
# -------------------
@app.get("/agent_info")
def info():
    return {
        "name": "Financial Analyst Agent",
        "version": "1.0"
    }


# -------------------
# CHAT API
# -------------------
@app.post("/main/chat", response_model=ChatResponse)
def chat(req: ChatRequest):

    answer = agent.run(req.question)

    save_chat(req.question, answer)

    return ChatResponse(answer=answer)


# -------------------
# FRONTEND
# -------------------
@app.get("/", response_class=HTMLResponse)
def home():

    html = Path("frontend/templates/index.html").read_text(encoding="utf-8")

    return HTMLResponse(content=html)