# 🚀 AI Copilot – RAG, Autonomous Agents & Multi-Agent AI

An AI-powered Copilot built using FastAPI, Ollama, CrewAI, Firebase and Retrieval-Augmented Generation (RAG).

The system enables intelligent PDF understanding, autonomous web-search agents and collaborative multi-agent workflows.

---

## ✨ Features

📄 PDF Upload & Document Understanding

🧠 Retrieval-Augmented Generation (RAG)

🔍 Autonomous Web Search Agent

👥 Multi-Agent Collaboration (CrewAI)

📝 PDF Summarization

❓ Quiz Generation from Documents

💬 AI Chat Interface

🔐 Firebase Authentication

🧩 Local LLM Support using Ollama

📊 Embedding Visualization (PCA 3D Mapping)

---

## 🏗 Tech Stack

Frontend:
- React
- Firebase
- Vite

Backend:
- FastAPI
- CrewAI
- LangChain
- Ollama
- ChromaDB

AI Components:
- RAG Pipeline
- PDF Chunking
- Embeddings
- Multi-Agent System

---

## ⚙ Installation

Clone repository:

```bash
git clone YOUR_REPO_LINK
cd REPO_NAME
```

Create virtual environment:

```bash
python -m venv venv
```

Activate:

Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run backend:

```bash
python -m backend.main
```

Run frontend:

```bash
cd frontend
npm install
npm run dev
```

Run Ollama:

```bash
ollama run gemma2:2b
```

---

## 🧠 Architecture

PDF
↓
Chunking
↓
Embeddings
↓
Chroma Vector Database
↓
Retriever
↓
LLM (Ollama)
↓
Response Generation

---

## 🚀 Future Improvements

- Cloud Deployment
- Better UI/UX
- Additional AI Tools
- Enhanced Multi-Agent Collaboration

---

## 👩‍💻 Author

Shreya Aggarwal
