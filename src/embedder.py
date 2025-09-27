from sentence_transformers import SentenceTransformer
import numpy as np
from .config import EMBED_MODEL

class Embedder:
    def __init__(self, model_name=EMBED_MODEL):
        self.model = SentenceTransformer(model_name)

    def embed(self, texts):
        # texts: list[str]
        arr = self.model.encode(texts, show_progress_bar=True, convert_to_numpy=True)
        # normalize
        norms = np.linalg.norm(arr, axis=1, keepdims=True)
        arr = arr / (norms + 1e-10)
        return arr
