# RAG Pipeline

Workspace containing:

- `index/` — Streamlit PDF RAG app (upload, index, ask). See [`index/README.md`](index/README.md).
- `src/rag_pipeline/` — workspace package placeholder.
- `notebook/` — exploration notebooks.
- `data/` — local PDFs and generated vector stores (gitignored).

## Quick start

```bash
uv sync
cp .env.example .env   # add your GROQ_API_KEY
uv run --project index streamlit run index/app/main.py
```

## Secrets

`.env` files are gitignored. Only `.env.example` should be committed.
