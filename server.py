# server.py
from fastapi import FastAPI
from pydantic import BaseModel
from llm_module import query_pdf

app = FastAPI()

class Query(BaseModel):
    question: str
    pdfs: list[str] = []

@app.post("/query")
def handle_query(payload: Query):
    print(f"[SERVER] Received question: {payload.question}")
    print(f"[SERVER] PDFs: {payload.pdfs}")
    try:
        answer, sources = query_pdf(payload.question, payload.pdfs)
        return {"answer": answer, "sources": sources}
    except Exception as e:
        print(f"[SERVER] Error: {e}")
        return {"error": str(e)}
