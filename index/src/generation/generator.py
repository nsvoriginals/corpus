from langchain_groq import ChatGroq
from app.config import GROQ_MODEL
from src.generation.prompts import build_prompt


def _get_llm(api_key: str):
    return ChatGroq(
        model=GROQ_MODEL,
        api_key=api_key,
        temperature=0,
        reasoning_effort="low",
        timeout=60,
        max_retries=1,
    )


def generate(question: str, chunks, api_key: str):
    llm = _get_llm(api_key)
    return llm.invoke(build_prompt(question, chunks)).content


def generate_stream(question: str, chunks, api_key: str):
    llm = _get_llm(api_key)
    for chunk in llm.stream(build_prompt(question, chunks)):
        yield chunk.content
