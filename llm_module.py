from langchain_community.document_loaders import PyPDFLoader
from langchain.chains.question_answering import load_qa_chain
from langchain_community.llms import OpenAI
from langchain.vectorstores import FAISS
from langchain.embeddings.openai import OpenAIEmbeddings

import os

def query_pdf(question: str, pdf_paths: list[str]):
    docs = []
    for path in pdf_paths:
        full_path = os.path.join(os.getcwd(), path)
        if not os.path.exists(full_path):
            raise FileNotFoundError(f"PDF not found: {full_path}")
        loader = PyPDFLoader(full_path)
        docs.extend(loader.load())

    if not docs:
        return "No documents found in the provided PDFs.", []

    # Create embeddings for semantic search
    embeddings = OpenAIEmbeddings()
    vector_store = FAISS.from_documents(docs, embeddings)

    # Search for top 3 relevant chunks
    relevant_docs = vector_store.similarity_search(question, k=3)

    llm = OpenAI(temperature=0)
    chain = load_qa_chain(llm, chain_type="stuff")
    answer = chain.run(input_documents=relevant_docs, question=question)

    sources = [{"id": f"PDF-{i}", "source": pdf_paths[i], "score": 1.0} for i in range(len(pdf_paths))]

    return answer, sources
