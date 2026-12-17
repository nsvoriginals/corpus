from pathlib import Path

from langchain_chroma import Chroma
from app.config import CHROMA_DIR
from src.embedding.embedder import get_embedder


def _open_store() -> Chroma:
    Path(CHROMA_DIR).mkdir(parents=True, exist_ok=True)
    return Chroma(
        persist_directory=CHROMA_DIR,
        embedding_function=get_embedder(),
    )


def build_store(chunks):
    """Upsert chunks, replacing any previous chunks from the same source files."""
    store = _open_store()
    sources = {
        c.metadata["source_file"]
        for c in chunks
        if c.metadata.get("source_file")
    }
    for src in sources:
        existing = store.get(where={"source_file": src}).get("ids", [])
        if existing:
            store.delete(ids=existing)
    if chunks:
        store.add_documents(chunks)
    return store


def load_store():
    return _open_store()
