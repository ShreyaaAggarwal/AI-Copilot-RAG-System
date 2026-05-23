# 🚀 BYOC: Build Your Own Copilot

Welcome to the **Build Your Own Copilot** workshop! This template is your starting point for building a personal AI assistant that can read your documents, search the web, and work in teams.

## 🛠️ Tech Stack
- **Backend:** Python (FastAPI) + LangChain + Ollama
- **Frontend:** React (Vite) + Tailwind CSS
- **Vector DB:** ChromaDB
- **Auth:** Firebase

## ⚡ Quick Start

### 1. Prerequisites
- [Ollama](https://ollama.com/) installed and running.
- [Node.js](https://nodejs.org/) (v18+) installed.
- [Python](https://www.python.org/) (3.10+) installed.

### 2. Setup & Installation
Run the setup script to create a virtual environment, install dependencies, and setup the frontend:
```bash
# Mac/Linux
bash setup.sh

# Windows (Git Bash or WSL)
bash setup.sh
```

### 3. Running the App
**Start the Backend:**
```bash
source venv/bin/activate  # Windows: venv\Scripts\activate
python -m backend.main
```

**Start the Frontend:**
```bash
cd frontend
npm run dev
```

## 📖 Documentation
- Follow the live workshop for phase-by-phase implementation!

---
*Built with ❤️ for the AI community.*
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
