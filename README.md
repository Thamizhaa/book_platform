# 📚 AI Book Insight Platform

A full-stack AI-powered system for exploring books, answering questions using RAG (Retrieval-Augmented Generation), and recommending books based on semantic similarity.

---

## 🔹 Features

- **Book List & Detail APIs** – View all books and individual book details via Django REST APIs.  
- **RAG-powered Q&A** – Ask questions about books; AI answers using embeddings and ChromaDB.  
- **Book Recommendations** – Suggest similar books based on embeddings of titles/descriptions.  
- **Persistent Vector DB** – ChromaDB stores embeddings persistently, surviving server restarts.  
- **Frontend UI** – Clean and interactive interface to interact with the system.

---

## 🔹 Tech Stack

- **Backend**: Django REST Framework  
- **Database**: SQLite  
- **AI/Embeddings**: SentenceTransformers (`all-MiniLM-L6-v2`)  
- **Vector Store**: ChromaDB (persistent)  
- **Frontend**: HTML + JavaScript + CSS

---

## 🔹 Architecture

- **Book list** and **book details** fetched from Django API  
- **Questions** processed using RAG pipeline (semantic embeddings + vector search)  
- **Recommendations** returned using embedding similarity

---
book-insight-platform/
 ├── book_platform/
 │    ├── books/
 │    │    ├── models.py
 │    │    ├── views.py
 │    │    ├── urls.py
 │    │    ├── rag.py
 │    │    └── __init__.py
 │    ├── book_platform/
 │    └── manage.py
 ├── db.sqlite3
 ├── index.html
 ├── README.md
 └── venv/ or requirements.txt