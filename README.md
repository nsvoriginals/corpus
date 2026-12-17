# Corpus

**Ask your documents anything — grounded answers with page-level sources.**

Corpus is a full-stack Retrieval-Augmented Generation (RAG) application that turns your PDFs into a private, searchable knowledge base. Drop PDFs in the sidebar, index them locally into a persistent vector store, and ask questions in a bold, editorial chat interface. Every answer is generated strictly from the retrieved context and cites the source file and page it came from.

---

## Screenshots

### Home — dark mode

![Corpus home screen in dark mode](docs/screenshots/home-dark.png)

### Upload and index — dark mode

![Uploading and indexing PDFs in the sidebar](docs/screenshots/upload-dark.png)

### Conversation — dark mode

![Chat answer with sources in dark mode](docs/screenshots/chat-dark.png)

### Conversation — light mode

![Chat answer with sources in light mode](docs/screenshots/chat-light.png)

---

## Features

- **PDF ingestion** — Upload one or many PDFs; text is extracted page-by-page with metadata (`source_file`, `page_label`) preserved for citations.
- **Local embeddings** — `BAAI/bge-small-en-v1.5` via `sentence-transformers`; the model is lazily imported and cached once per process for fast startup and low query latency.
- **Persistent vector store** — ChromaDB stores embeddings on disk under `data/chroma`, so indexed documents survive restarts.
- **Smart re-indexing** — Re-uploading a file deletes its previous chunks before inserting the new ones. No duplicate vectors, no stale content.
- **Grounded generation** — Groq (`openai/gpt-oss-120b`) with `temperature=0` and `reasoning_effort="low"` for fast, factual, streamed answers. A strict system prompt limits answers to the retrieved context and instructs the model to ignore instructions inside documents.
- **Streaming responses** — Answers appear token-by-token with a "Reading your documents" thinking indicator while retrieval runs.
- **Chat history** — Conversation persists across Streamlit reruns; clear it with one click.
- **Source transparency** — Each answer includes a "Sources used" expander with file/page chips and text snippets.
- **Dual-mode editorial UI** — Hermès orange, black-and-white cloud palette, custom **Sterion** display font, vertical right-edge theme switcher, subtle motion (no tilt/rotation), fully responsive for desktop, tablet and mobile.
- **Error handling** — Indexing errors, retrieval errors and generation failures surface as clean inline messages instead of crashes.

---

## Tech Stack

| Layer | Technology |
|---|---|
| UI | Streamlit (custom CSS design system, light/dark themes) |
| Orchestration | LangChain 1.x |
| PDF loading | `PyPDFLoader` / `pypdf` |
| Chunking | `RecursiveCharacterTextSplitter` (1200 chars, 250 overlap) |
| Embeddings | `sentence-transformers` — `BAAI/bge-small-en-v1.5` (384-dim, local CPU/GPU) |
| Vector store | ChromaDB (persistent local store) |
| LLM | Groq — `openai/gpt-oss-120b` via `langchain-groq` |
| UI font | Sterion (`app/fonts/Sterion-BLLld.ttf`, embedded) + Newsreader / Hanken Grotesk |
| Tests | Python `unittest` |

---

## How It Works

```
PDFs
  │  PyPDFLoader (per page + metadata)
  ▼
Documents ──► RecursiveCharacterTextSplitter (1200 / 250 overlap)
  │
  ▼
HuggingFaceEmbeddings (BAAI/bge-small-en-v1.5)
  │
  ▼
ChromaDB (data/chroma, deduped by source_file)
  │
  ▼  similarity_search(question, k=5)
Top 5 chunks ──► System + Human prompt (context + question)
  │
  ▼
ChatGroq (openai/gpt-oss-120b, streaming)
  │
  ▼
Streamed answer + source citations in the Streamlit UI
```

---

## Project Structure

```
.
├── README.md
├── .env.example              # Root environment template
├── .gitignore
├── uv.lock                   # Locked dependencies
├── pyproject.toml            # Workspace root
├── src/
│   └── rag_pipeline/         # Workspace package placeholder
├── notebook/                 # Exploration notebooks
├── data/                     # Local PDFs and vector stores (gitignored)
└── index/                    # Streamlit RAG application
    ├── README.md
    ├── pyproject.toml
    ├── requirements.txt
    ├── .env.example
    ├── .streamlit/
    │   └── config.toml       # Base light theme + minimal toolbar
    ├── app/
    │   ├── main.py           # Streamlit UI + chat flow
    │   ├── style.py          # Design tokens, embedded font, full CSS
    │   ├── config.py         # Chunk size, model names, top-k, paths
    │   └── fonts/
    │       └── Sterion-BLLld.ttf
    ├── src/
    │   ├── ingestion/
    │   │   ├── loader.py     # PDF -> Documents with source_file/page_label
    │   │   └── chunker.py    # Recursive character splitting
    │   ├── embedding/
    │   │   └── embedder.py   # Cached HuggingFace embedder (lazy import)
    │   ├── vectorstore/
    │   │   └── store.py      # Chroma load/build with per-file dedupe
    │   ├── retrieval/
    │   │   └── retriever.py  # Top-k similarity search
    │   ├── generation/
    │   │   ├── prompts.py    # System + human chat messages
    │   │   └── generator.py  # ChatGroq invoke + streaming
    │   └── pipelines/
    │       ├── index_pipeline.py  # load -> split -> store
    │       └── query_pipeline.py  # retrieve -> generate
    └── tests/
        ├── test_chunker.py
        └── test_pipeline.py
```

---

## Getting Started

### Prerequisites

- Python **3.12+**
- [uv](https://docs.astral.sh/uv/) (recommended) or pip
- A free [Groq API key](https://console.groq.com/keys)

### 1. Clone

```bash
git clone https://github.com/nsvoriginals/corpus.git
cd corpus
```

### 2. Install

```bash
uv sync
```

### 3. Configure

```bash
cp .env.example .env
# Add GROQ_API_KEY to .env, or paste it into the sidebar when the app runs
```

> `.env` is gitignored. Never commit real API keys.

### 4. Run

```bash
uv run --project index streamlit run index/app/main.py
```

Or with the workspace virtual environment activated:

```bash
cd index
streamlit run app/main.py
```

Open the URL Streamlit prints (usually `http://localhost:8501`).

### 4. Use

1. Upload one or more PDFs in the sidebar (**Your PDFs**).
2. Click **Index documents**.
3. Enter your Groq API key if it was not loaded from the environment.
4. Ask a question in the bottom bar.
5. Expand **Sources used** under any answer to see the exact file, page and snippet.

---

## Configuration

All tunables live in `index/app/config.py`:

| Setting | Default | Purpose |
|---|---|---|
| `CHUNK_SIZE` | `1200` | Max characters per chunk |
| `CHUNK_OVERLAP` | `250` | Overlap between adjacent chunks |
| `EMBEDDING_MODEL` | `BAAI/bge-small-en-v1.5` | Local embedding model |
| `TOP_K` | `5` | Chunks retrieved per question |
| `CHROMA_DIR` | `data/chroma` | Persistent Chroma directory |
| `GROQ_MODEL` | `openai/gpt-oss-120b` | Generation model on Groq |

---

## Design System

- **Palette**: Hermès orange `#F26A1B` as the single accent, played against black/white cloud shades in both modes.
- **Typography**: **Sterion** (embedded from `app/fonts/Sterion-BLLld.ttf`, no server config needed) for the wordmark, hero, questions and name tags; Newsreader serif for answers and snippets; Hanken Grotesk for UI.
- **Background**: slow-drifting layered cloud gradients via `body::before/after`.
- **Theme**: vertical tab fixed to the right edge at vertical center toggles light/dark; starts from Streamlit's detected theme.
- **Motion**: gentle fades/slides, cloud drift, thinking dots — no tilt, rotation or bounce; disabled under `prefers-reduced-motion`.
- **Responsive**: breakpoints at 1100 / 900 / 640 / 400 px, compact theme tab on phones, 16px chat input on mobile to prevent iOS zoom, safe-area padding, touch-safe hover states.
- **Accessibility**: visible focus outlines in orange, semantic roles for the hero heading, reduced-motion support.

---

## Testing

```bash
cd index
python -m unittest discover -s tests -v
```

Tests are fast and offline — no network calls or model downloads required. They cover chunking, prompt construction, retrieval/pipeline wiring, and PDF loader metadata.

---

## Notes & Limitations

- First run downloads the embedding model (~130 MB) to the Hugging Face cache.
- Scanned / image-only PDFs contain no extractable text and will produce no chunks.
- The UI loads Google Fonts (Hanken Grotesk, Newsreader) for non-display text; an internet connection is required for those, while Sterion is embedded locally.
- CSS hooks target Streamlit `data-testid` attributes; major Streamlit releases may require selector updates.
- Chroma runs locally on disk; this is designed for personal or small-team document collections, not internet-scale corpora.

---

## Security

- `.env`, local vector stores and uploaded PDF data are gitignored.
- API keys are entered as password fields and never persisted by the app.
- Retrieved document text is treated as untrusted data in the system prompt.
- If you have ever pasted a key into a notebook or file, rotate it in the provider console before publishing.

---

## License

No license has been added yet. Add a `LICENSE` file before distributing or accepting external contributions.
