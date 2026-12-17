from app.config import TOP_K

def retrieve(question: str, vectorstore):
    return vectorstore.similarity_search(question, k=TOP_K)