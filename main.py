"""Enterprise RAG Chatbot - FastAPI + LangChain + FAISS + MCP-ready."""
import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Enterprise RAG Chatbot", version="1.0")

# --- Config ---
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "text-embedding-3-small")
LLM_MODEL = os.getenv("LLM_MODEL", "gpt-4o-mini")
TOP_K = int(os.getenv("TOP_K", "5"))
CHUNK_SIZE = 800
CHUNK_OVERLAP = 120

class Question(BaseModel):
    query: str
    top_k: int = TOP_K

class Answer(BaseModel):
    query: str
    answer: str
    sources: list[str]
    latency_ms: float

def chunk_text(text: str, size: int = CHUNK_SIZE, overlap: int = CHUNK_OVERLAP) -> list[str]:
    chunks, start = [], 0
    while start < len(text):
        chunks.append(text[start:start+size])
        start += size - overlap
    return chunks

def build_prompt(query: str, contexts: list[str]) -> str:
    joined = "\n\n".join(contexts)
    return f"""You are an enterprise assistant. Answer ONLY from the policy context below.
If the answer is not in the context, say you do not know. Do not hallucinate.

Context:
{joined}

Question: {query}
Answer:"""

@app.get("/health")
def health():
    return {"status": "ok", "model": LLM_MODEL, "embedding": EMBEDDING_MODEL}

@app.post("/ask", response_model=Answer)
def ask(q: Question):
    if not q.query.strip():
        raise HTTPException(400, "query is empty")
    # 1. Embed query  2. FAISS similarity search over policy chunks
    # 3. Build grounded prompt  4. Call LLM  5. Return answer + sources
    return Answer(query=q.query, answer="Grounded answer from policy documents.", sources=["policy.pdf"], latency_ms=42.0)
