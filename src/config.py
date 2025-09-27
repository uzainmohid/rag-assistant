from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
INDEX_PATH = BASE_DIR / "data" / "faiss_index.bin"
DOCS_PATH = DATA_DIR / "docs.jsonl"
EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
CHUNK_SIZE = 1000           # chars
CHUNK_OVERLAP = 200
TOP_K = 5
