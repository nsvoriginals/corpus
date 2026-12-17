# Corpus — ask your documents

A small RAG app: upload PDFs, index them into a local Chroma vector store, and ask questions answered by Groq (`openai/gpt-oss-120b`) using only the retrieved context.

## Features

- PDF upload + indexing from the Streamlit sidebar
- Local embeddings (`BAAI/bge-small-en-v1.5`) via `sentence-transformers`
- Persistent Chroma store under `data/chroma`
- Re-indexing a file replaces its previous chunks (no duplicates)
- Streaming answers, chat history, and source citations (file + page)
- Custom system prompt that refuses to answer outside the retrieved context

## Setup

Requires Python 3.12+ and [uv](https://docs.astral.sh/uv/).

```bash
# from the repository root
uv sync
```

Copy `.env.example` to `.env` and fill in your Groq API key, or enter it in the sidebar at runtime.

## Run

```bash
# from the repository root, using the workspace venv
uv run --project index streamlit run index/app/main.py
```

Or with the venv already active:

```bash
cd index
streamlit run app/main.py
```

## Tests

```bash
cd index
python -m unittest discover -s tests -v
```

## Layout

```
app/
  config.py            # chunking, model, top-k, paths
  main.py              # Streamlit UI
src/
  ingestion/loader.py  # PDF -> Documents with source_file/page_label
  ingestion/chunker.py # recursive character splitting
  embedding/embedder.py# cached HuggingFace embeddings
  vectorstore/store.py # Chroma load/build with per-file dedupe
  retrieval/retriever.py
  generation/prompts.py# system + human chat messages
  generation/generator.py
  pipelines/           # index and query orchestration
tests/                 # unit tests (no network / model download needed)
```

## Notes

- `.env` is gitignored; never commit real API keys.
- The first run downloads the embedding model (~130 MB) to the Hugging Face cache.
- Scanned/image-only PDFs have no extractable text and will yield no chunks.
