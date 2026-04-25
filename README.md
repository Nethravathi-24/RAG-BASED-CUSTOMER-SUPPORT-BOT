# 🤖 RAG-Based Customer Support Bot with HITL

A Retrieval-Augmented Generation (RAG) chatbot designed to answer customer queries using a knowledge base. The system retrieves relevant information from documents and generates accurate responses using a local LLM. If the system confidence is low, the query is escalated to human support using a Human-in-the-Loop (HITL) mechanism.

---

# 🚀 Features

✅ Retrieval-Augmented Generation (RAG)  
✅ FastAPI Backend  
✅ Streamlit User Interface  
✅ Vector Database using ChromaDB  
✅ Ollama Local LLM Integration  
✅ Confidence Scoring System  
✅ Human-in-the-Loop (HITL) Escalation  
✅ PDF-based Knowledge Base  
✅ Real-time Query Handling  

---

# 🏗️ System Architecture

User Query  
⬇  
Streamlit UI  
⬇  
FastAPI Backend  
⬇  
Retriever (Vector Search)  
⬇  
ChromaDB Vector Store  
⬇  
LLM (Ollama - phi3)  
⬇  
Generated Response  

If confidence is low → Escalated to Human Dashboard

---

# 📂 Project Structure
```
RAG-Based-Customer-Support-Bot/
│
├── app/
│ ├── ingestion/
│ │ ├── loader.py
│ │ ├── chunker.py
│ │ ├── embedder.py
│ │
│ ├── retrieval/
│ │ ├── retriever.py
│ │
│ ├── workflow/
│ │ ├── graph.py
│ │
│ ├── vectorstore/
│ │ ├── chroma_store.py
│ │
│ ├── llm/
│ │ ├── llm_client.py
│ │
│ ├── main.py
│ ├── config.py
│ ├── schemas.py
│
├── ui/
│ ├── app.py
│ ├── hitl_dashboard.py
│
├── chroma/
├── data/
├── requirements.txt
├── README.md
```

---

# ⚙️ Installation Guide

## Step 1 — Clone Repository

```
git clone https://github.com/yourusername/RAG-Based-Customer-Support-Bot.git

cd RAG-Based-Customer-Support-Bot
```
## Step 2 — 
Create Virtual Environment
python -m venv venv

Activate environment:
venv\Scripts\activate

## Step 3 — Install Dependencies
pip install -r requirements.txt

## Step 4 — Install Ollama
Download from:
https://ollama.com

## Step 5 — Pull LLM Model
ollama pull phi3

▶️ Running the Application
Start Backend
uvicorn app.main:app
Start Streamlit UI
streamlit run ui/app.py
Open Browser
http://localhost:8501

---

## 🧪 Example Queries

Try these:
What is the refund policy?
What services do you provide?
Do you support cryptocurrency payments?
How can I contact support?

---

## 📊 Technologies Used
Python
FastAPI
Streamlit
LangChain
ChromaDB
Ollama (phi3)
HuggingFace Embeddings

---

## 🎯 Use Cases
Customer Support Automation
FAQ Chatbots
Knowledge Base Assistants
Helpdesk Systems
AI-Powered Support Bots
🧠 Key Functionalities
🔍 Retrieval System

---

## 📌 Future Enhancements
Multi-document support
Cloud deployment
Authentication system
Chat history tracking
Multi-language support

---
