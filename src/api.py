from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from .retriever import Retriever
from .generator import Generator
from .config import TOP_K

app = FastAPI(title="RAG Assistant")

retriever = Retriever()
retriever.load_index()
generator = Generator()

class QueryRequest(BaseModel):
    query: str
    top_k: int = TOP_K

class QueryResponse(BaseModel):
    answer: str
    sources: List[dict]

@app.post("/query", response_model=QueryResponse)
def query(req: QueryRequest):
    results = retriever.query(req.query, top_k=req.top_k)
    if not results:
        raise HTTPException(status_code=404, detail="No results found.")
    contexts = [r["doc"]["text"] for r in results]
    answer = generator.generate(req.query, contexts)
    sources = [{"id": r["doc"]["id"], "source": r["doc"]["source"], "score": r["score"]} for r in results]
    return {"answer": answer, "sources": sources}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
