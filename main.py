"""Enterprise RAG Chatbot - FastAPI + LangChain + FAISS."""
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Enterprise RAG Chatbot")

class Question(BaseModel):
    query: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/ask")
def ask(q: Question):
    return {"query": q.query, "answer": "Grounded answer from policy documents."}
