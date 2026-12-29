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
