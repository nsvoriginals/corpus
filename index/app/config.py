from pathlib import Path

CHUNK_SIZE = 1200
CHUNK_OVERLAP = 250
EMBEDDING_MODEL = "BAAI/bge-small-en-v1.5"
TOP_K = 5
CHROMA_DIR = str(Path(__file__).resolve().parents[1] / "data" / "chroma")
GROQ_MODEL = "openai/gpt-oss-120b"
