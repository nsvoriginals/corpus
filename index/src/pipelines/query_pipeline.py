from src.retrieval.retriever import retrieve
from src.generation.generator import generate, generate_stream


def ask(question: str, vectorstore, api_key: str):
    chunks = retrieve(question, vectorstore)
    answer = generate(question, chunks, api_key)
    return {"answer": answer, "sources": chunks}


def ask_stream(question: str, vectorstore, api_key: str):
    chunks = retrieve(question, vectorstore)
    return generate_stream(question, chunks, api_key), chunks
