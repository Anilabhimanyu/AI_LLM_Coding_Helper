## 1. Goals & feature set (AI Coding Assistant)

Minimum viable features:
* Ask natural-language coding questions (e.g., “How to fix this error?”)
* Explain code snippets
* Generate function implementations
* Refactor code or make it more idiomatic
* Produce tests / unit tests for given code

Advanced (optional):
* Search your repo / codebase and answer with exact file references (RAG)
* Provide inline code suggestions (VS Code extension later)
* Run linting/static analysis + run tests in sandboxed environments
* Chat history, user-specific preferences, API-rate limits

## 2. Architecture (HLD)
Minimal (no RAG)
* User → FastAPI → Gemini model API → Response

Advanced (with RAG / code search)
* User → FastAPI → (if code-search requested) Vector DB (qdrant/chroma) ← embeddings store for repo
Retrieval → Combine retrieved context + prompt → Gemini → Response

Components:
* FastAPI backend (async)
* LLM adapter (modular: Gemini client)
* Prompt templates & safety wrapper
* Optional embeddings service + vector DB
* Frontend or simple CLI (Postman) to test
* (Optional) Worker queue for heavy tasks (Celery / RQ)

