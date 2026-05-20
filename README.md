# AI-Powered Document QA Chatbot

## Overview
AI-Powered Document QA Chatbot is an intelligent document-based conversational assistant developed using Flask, Hugging Face embeddings, Sentence Transformers, and FAISS. The chatbot enables users to upload documents and ask context-aware questions using semantic search and Retrieval-Augmented Generation (RAG) techniques.

---

## Features
- PDF document parsing using PyPDF2
- Semantic similarity search
- Vector embeddings with Sentence Transformers
- FAISS-based vector retrieval
- Context-aware answer generation
- Fast document querying
- Lightweight and efficient architecture
- Conversational question answering

---

## Tech Stack
- Flask
- Hugging Face Hub
- PyPDF2
- Sentence Transformers
- FAISS
- NumPy
- Python-Dotenv

---

## Project Structure

```bash
document-qa-bot/
│
├── backend/
│   ├── chunker.py
│   ├── embeddings.py
│   ├── llm.py
│   ├── memory.py
│   ├── parser.py
│   └── retriever.py
│
├── data/
├── templates/
│   └── index.html
│
├── vectorstore/
├── .env
├── app.py
└── requirements.txt
```

---

## Installation

### 1. Clone Repository

```bash
git clone <repository-url>
cd document-qa-bot
```

### 2. Create Virtual Environment

```bash
python -m venv env
```

### 3. Activate Virtual Environment

#### Windows

```bash
env\Scripts\activate
```

#### Linux/Mac

```bash
source env/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run the Application

```bash
python app.py
```

Open browser:

```bash
http://127.0.0.1:5000
```

---

## Workflow
1. Upload documents
2. Parse and chunk document text
3. Generate vector embeddings
4. Store embeddings using FAISS
5. Retrieve relevant chunks
6. Generate context-aware answers

---

## Challenges Faced
- Improving retrieval accuracy
- Reducing response latency
- Managing vector indexing
- Handling large document chunks efficiently

---

## Future Improvements
- Multi-document support
- Better UI/UX
- Streaming responses
- Local LLM integration
- Chat history persistence
- Improved summarization

---

## Author
**Priya Merupala**  
Computer Science Engineering Student  
VIT Vellore
