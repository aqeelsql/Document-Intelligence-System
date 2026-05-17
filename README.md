# 📄 Document Intelligence System

An AI-powered **Document Intelligence System** built using **LangChain, ChromaDB, FastAPI, Streamlit, and Groq API** that enables users to upload documents and perform **semantic search** with **context-aware question answering (RAG)**.

The system supports multiple document formats and retrieves relevant document chunks before generating intelligent responses using an LLM.

---

## 🚀 Features

- 📂 Upload documents (`PDF`, `DOCX`, `TXT`)
- 🔍 Semantic document search using embeddings
- 🤖 Context-aware Question Answering using **RAG**
- ⚡ Fast LLM inference using **Groq API**
- 🧠 Vector storage with **ChromaDB**
- 🌐 FastAPI backend
- 🎨 Streamlit frontend
- 📑 Retrieved document context display

---

## 🛠️ Tech Stack

### Frontend
- Streamlit

### Backend
- FastAPI
- Uvicorn

### AI / NLP
- LangChain
- Groq API (LLM)
- Sentence Transformers

### Vector Database
- ChromaDB

### Document Processing
- PyPDF
- Docx2txt

---

## 🏗️ Project Architecture

```text
User Uploads Document
        ↓
FastAPI Backend
        ↓
Document Loader
(PDF / DOCX / TXT)
        ↓
Text Chunking
        ↓
Sentence Transformer Embeddings
        ↓
ChromaDB Vector Store
        ↓
User Question
        ↓
Retriever fetches relevant chunks
        ↓
Groq LLM generates answer
        ↓
Response displayed in Streamlit
```

---

## 📁 Project Structure

```text
Document-Intelligence-System/
│
├── backend/
│   ├── main.py
│   ├── rag_pipeline.py
│   ├── vector_store.py
│   └── document_loader.py
│
├── frontend/
│   └── app.py
│
├── data/
│   └── uploads/
│
├── chroma_db/
│
├── requirements.txt
├── .env
└── README.md
```

---

## ⚙️ Installation

### 1. Clone Repository

```bash
git clone https://github.com/your-username/Document-Intelligence-System.git
cd Document-Intelligence-System
```

---

### 2. Create Virtual Environment

```bash
py -3.11 -m venv venv
```

Activate environment:

### Windows

```bash
venv\Scripts\activate
```

### Mac/Linux

```bash
source venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Setup Environment Variables

Create a `.env` file in the root directory.

```env
GROQ_API_KEY=your_groq_api_key
```

Get free API key from:

https://console.groq.com/keys

---

## ▶️ Running the Project

### Start Backend Server

```bash
uvicorn backend.main:app --reload
```

Backend runs on:

```text
http://127.0.0.1:8000
```

API Docs:

```text
http://127.0.0.1:8000/docs
```

---

### Start Frontend

Open another terminal and run:

```bash
streamlit run frontend/app.py
```

Streamlit runs on:

```text
http://localhost:8501
```

---

## 📌 Supported File Types

| File Type | Supported |
|-----------|------------|
| PDF | ✅ |
| DOCX | ✅ |
| TXT | ✅ |

---

## 🧠 How RAG Works in This Project

1. User uploads a document
2. Document text is extracted
3. Text is split into chunks
4. Embeddings are generated
5. Chunks are stored in ChromaDB
6. User asks a question
7. Relevant chunks are retrieved
8. Groq LLM receives retrieved context
9. Context-aware answer is generated

---

## 📸 Demo Workflow

### Upload Document

Upload any supported file format.

### Ask Questions

Example:

```text
What is this document about?
```

```text
Summarize the experience section.
```

```text
What skills are mentioned?
```

---

## 🔮 Future Improvements

- Multi-document support
- Chat history memory
- OCR support for scanned PDFs
- Authentication system
- Document summarization
- Multi-user support
- Cloud deployment (AWS / Azure)

---

## 👨‍💻 Author

**Zarrar Abbasi**  
Data Science Student | AI Enthusiast | Full Stack Learner

---

## 📜 License

This project is for educational and portfolio purposes.