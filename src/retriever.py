import faiss
import numpy as np
import json
from pathlib import Path
from .embedder import Embedder
from .config import INDEX_PATH, DOCS_PATH, TOP_K

class Retriever:
    def __init__(self):
        self.embedder = Embedder()
        self.index = None
        self.docs = []
        self.dimension = self.embedder.model.get_sentence_embedding_dimension()

    def build_index(self, docs_path: Path = Path(DOCS_PATH)):
        with open(docs_path, "r", encoding="utf-8") as f:
            lines = [json.loads(l) for l in f]
        self.docs = lines
        embeddings = self.embedder.embed([d["text"] for d in lines]).astype("float32")
        self.index = faiss.IndexFlatIP(self.dimension)
        self.index.add(embeddings)
        faiss.write_index(self.index, str(INDEX_PATH))
        print("Index built and saved.")

    def load_index(self):
        self.index = faiss.read_index(str(INDEX_PATH))
        with open(DOCS_PATH, "r", encoding="utf-8") as f:
            self.docs = [json.loads(l) for l in f]

    def query(self, query_text: str, top_k=TOP_K):
        q_emb = self.embedder.embed([query_text]).astype("float32")
        D, I = self.index.search(q_emb, top_k)
        results = []
        for score, idx in zip(D[0], I[0]):
            if idx < 0 or idx >= len(self.docs):
                continue
            results.append({"score": float(score), "doc": self.docs[idx]})
        return results
