import json
from pathlib import Path
from tqdm import tqdm
import pdfplumber
from .utils import clean_text, chunk_text
from .embedder import Embedder
from .config import DATA_DIR, DOCS_PATH, CHUNK_SIZE, CHUNK_OVERLAP

DATA_DIR.mkdir(parents=True, exist_ok=True)

def extract_text_from_pdf(path: Path) -> str:
    text = []
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            text.append(page.extract_text() or "")
    return "\n".join(text)

def ingest_documents(folder: Path = DATA_DIR / "pdfs"):
    folder = Path(folder)
    docs = []
    for file in folder.glob("*"):
        if file.suffix.lower() == ".pdf":
            raw = extract_text_from_pdf(file)
        else:
            raw = file.read_text(encoding="utf-8")
        clean = clean_text(raw)
        chunks = chunk_text(clean, chunk_size=CHUNK_SIZE, overlap=CHUNK_OVERLAP)
        for i, chunk in enumerate(chunks):
            docs.append({
                "id": f"{file.stem}-{i}",
                "source": str(file.name),
                "text": chunk
            })

    # save JSONL
    with open(DOCS_PATH, "w", encoding="utf-8") as f:
        for doc in docs:
            f.write(json.dumps(doc, ensure_ascii=False) + "\n")
    print(f"Ingested {len(docs)} chunks.")
    return DOCS_PATH

if __name__ == "__main__":
    ingest_documents()
