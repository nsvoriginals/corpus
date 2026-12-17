import logging

from src.ingestion.loader import load_pdfs
from src.ingestion.chunker import split_documents
from src.vectorstore.store import build_store

logger = logging.getLogger(__name__)


def index_pdfs(pdf_dir: str):
    docs = load_pdfs(pdf_dir)
    if not docs:
        logger.warning("No extractable PDF text found in %s", pdf_dir)
    chunks = split_documents(docs)
    return build_store(chunks)
