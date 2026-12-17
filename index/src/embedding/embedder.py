from functools import lru_cache

from app.config import EMBEDDING_MODEL


@lru_cache(maxsize=1)
def get_embedder():
    # Imported lazily: importing sentence_transformers pulls in torch/transformers
    # and costs ~15s on this machine, so keep it out of app startup.
    from langchain_huggingface import HuggingFaceEmbeddings

    model_kwargs = {}
    try:
        import torch

        if torch.cuda.is_available():
            model_kwargs["device"] = "cuda"
    except ImportError:
        pass
    return HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL, model_kwargs=model_kwargs)
