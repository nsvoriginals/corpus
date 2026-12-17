import logging
from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader

logger = logging.getLogger(__name__)


def load_pdfs(pdf_dir: str):
    all_docs = []
    pdf_dir = Path(pdf_dir)
    for pdf_file in sorted(pdf_dir.rglob("*")):
        if pdf_file.suffix.lower() != ".pdf" or not pdf_file.is_file():
            continue
        try:
            docs = PyPDFLoader(str(pdf_file)).load()
            for d in docs:
                d.metadata["source_file"] = pdf_file.name
                d.metadata["file_type"] = "pdf"
            all_docs.extend(docs)
        except Exception as e:
            logger.warning("Skip %s: %s", pdf_file.name, e)
    return all_docs
