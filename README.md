# Enterprise RAG Chatbot

Retrieval-Augmented Generation (RAG) system for enterprise policy documents.

## What it does
- Stores company policy documents in a vector database (FAISS)
- Answers questions grounded in retrieved policy chunks to reduce hallucinations
- FastAPI backend with LangChain orchestration
- Designed for MCP server integration

## Stack
Python, FastAPI, LangChain, FAISS, OpenAI Embeddings, LLM

## Architecture
Documents -> Chunking -> Embeddings -> FAISS Vector DB -> Retrieval -> Prompt with policy context -> LLM Answer

## Evaluation

- Test questions: a curated set of policy questions with expected answers and source documents, run against the chatbot to check retrieval and answer quality.
- Accuracy: answers are scored against the expected policy content, and retrieved sources are checked to confirm the correct chunks were returned.
- Latency: retrieval latency is measured per query, targeting under 90ms retrieval, with end-to-end latency reported in each response (`latency_ms`).
- Hallucination checks: out-of-scope and unanswerable questions are included to verify the assistant says it does not know instead of inventing an answer, and answers are checked for claims not supported by the retrieved context.

## Guardrails

- Answer only from context: the prompt instructs the model to answer ONLY from the retrieved policy context.
- Say "I do not know": if the answer is not in the context, the assistant says it does not know rather than guessing.
- Policy grounding: every answer is grounded in retrieved policy chunks and returned with its sources for verification.
- Logging: queries, retrieved sources and latency are logged to support auditing, evaluation and hallucination checks.

## API

- `GET /health` - returns service status, LLM model and embedding model.
- `POST /ask` - accepts a question and returns a grounded answer with sources and latency.

Example request:

```bash
curl -X POST http://localhost:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"query": "What is the leave policy?", "top_k": 5}'
```

Example response:

```json
{
  "query": "What is the leave policy?",
  "answer": "Grounded answer from policy documents.",
  "sources": ["policy.pdf"],
  "latency_ms": 42.0
}
```
