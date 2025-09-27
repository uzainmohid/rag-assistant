from transformers import AutoTokenizer, AutoModelForSeq2SeqLM, pipeline
from typing import List
import os

# Default generator uses a small model (flan-t5-small) for CPU-friendly use.
GEN_MODEL = os.getenv("GEN_MODEL", "google/flan-t5-small")

class Generator:
    def __init__(self, model_name=GEN_MODEL):
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
        self.pipe = pipeline("text2text-generation", model=self.model, tokenizer=self.tokenizer, device_map="auto" if False else None)

    def generate(self, question: str, contexts: List[str], max_length=256, temperature=0.2):
        # build prompt combining context + question
        context_text = "\n\n".join([f"Source {i+1}:\n{c}" for i, c in enumerate(contexts)])
        prompt = f"Answer the question based on the following context. If unknown, say you don't know.\n\n{context_text}\n\nQuestion: {question}\nAnswer:"
        out = self.pipe(prompt, max_length=max_length, do_sample=False)[0]["generated_text"]
        return out
