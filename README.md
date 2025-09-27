# RAG-Assistant 🧠📄

![Project Banner](https://img.shields.io/badge/Project-RAG_Assistant-blue?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.13-yellow?style=flat-square)
![FastAPI](https://img.shields.io/badge/FastAPI-0.117.1-green?style=flat-square)
![LangChain](https://img.shields.io/badge/LangChain-0.0.315-orange?style=flat-square)

---

## 🚀 Project Overview

**RAG-Assistant** is an advanced **Retrieval-Augmented Generation (RAG) assistant** that allows users to ask natural language questions about documents (PDFs) and receive accurate, contextual answers.  

This project demonstrates how **Large Language Models (LLMs) can be combined with document retrieval systems** to solve real-world problems such as:

- Extracting information from reports and manuals
- Answering queries from training PDFs or SOPs
- Automating knowledge management for businesses

---

## 🧩 Key Features

- 📄 Upload and query PDFs easily  
- 🤖 Leverages **OpenAI GPT** via LangChain for contextual answers  
- 🔍 **Semantic search** using FAISS to retrieve relevant sections  
- 💻 Built with **FastAPI** for a lightweight, interactive server  
- ⚡ Quick and responsive query execution  
- 🛠️ Modular architecture for scalability

---

## 🏗️ How It Works

1. **PDF Loading:**  
   - The PDFs are loaded using `PyPDFLoader`.  
   - Each PDF is split into chunks for better processing.

2. **Embeddings & Semantic Search:**  
   - Text chunks are converted into vector embeddings using `OpenAIEmbeddings`.  
   - FAISS index is created for efficient similarity search.

3. **LLM Question Answering:**  
   - The most relevant chunks are fed into an **OpenAI LLM**.  
   - The LLM generates a contextual answer based on retrieved content.

4. **API Endpoint:**  
   - FastAPI provides a `/query` endpoint where users can POST a question and get the answer + source PDFs.  

---

## ⚙️ Tech Stack

| Layer               | Technology / Package |
|--------------------|-------------------|
| LLM & NLP           | OpenAI, LangChain |
| Document Loading     | PyPDFLoader       |
| Semantic Search      | FAISS, OpenAIEmbeddings |
| Web API              | FastAPI           |
| HTTP Requests        | Requests          |
| Environment          | Python 3.13, Virtualenv |

---

## 📂 Project Structure

rag-assistant/
├─ pdfs/ # Store all PDF documents here
├─ src/
│ ├─ server.py # FastAPI server
│ ├─ test_query.py # Client script to query the server
│ └─ llm_module.py # Core PDF retrieval + LLM integration
├─ .venv/ # Virtual environment
└─ README.md



---

## 💡 Example Usage

**Start the server (Terminal 1):**

```bash
uvicorn src.server:app --reload --host 127.0.0.1 --port 8000

Query using the client (Terminal 2):

python src/test_query.py


Sample interaction:

Enter your question: What tasks are included in Level 1 of the internship program?

--- ANSWER ---
- Complete onboarding
- Attend training sessions
- Work on small project tasks
- Submit weekly reports

--- SOURCES ---
ID: PDF-0, Source: pdfs/Data Analysis.pdf, Score: 1.0
🔧 How We Built It
Designed a modular architecture separating server, client, and LLM logic.

Integrated LangChain for PDF loading, embeddings, and QA chains.

Added FAISS vector store for efficient semantic search.

Used FastAPI to expose a REST API for querying PDFs.

Tested the system with multiple PDFs to ensure reliable answers.

🌟 Real-World Applications
Corporate training and knowledge bases

Research paper and report analysis

Customer support automation

Educational tools for document comprehension

⚡ Future Enhancements
Add support for multiple file types (DOCX, TXT, HTML)

Improve answer accuracy with chain-of-thought reasoning

Add user authentication for secure enterprise deployment

Add frontend interface for interactive queries

📝 License
MIT License © 2025 Uzain Mohid

📫 Contact
Email: uzainmohid@gmail.com

LinkedIn: UZAIN MOHID

an AI assistant that reads your documents and answers questions instantly! 🧠📄
