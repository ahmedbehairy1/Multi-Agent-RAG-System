# 🍽️ NovaBite Multi-Agent RAG System

---

## 📌 Overview

This project is a smart assistant built for NovaBite Restaurants.
The goal was to design a system (not just a chatbot) that can:

* Answer questions using internal restaurant data (RAG)
* Handle simple operations like booking tables
* Support follow-up questions using memory
* Route requests between different agents

---

## 🏗️ Architecture

The system is divided into 3 main components:

### 🔹 1. Orchestrator

This is the main controller of the system.
It is responsible for:

* Detecting user intent (RAG vs Operations)
* Routing the request to the correct agent
* Handling follow-up questions using memory
* Validating responses before returning them

---

### 🔹 2. RAG Agent

Handles all knowledge-based questions.

It works by:

* Retrieving relevant chunks from the vector database
* Filtering the results to keep only useful context
* Returning grounded answers (no hallucination)

Used for:

* Menu questions
* Opening hours
* Policies
* Events, etc.

---

### 🔹 3. Operations Agent

Handles action-based requests using simulated tools.

Implemented tools:

* check_table_availability
* book_table
* get_today_special
* check_loyalty_points

This simulates calling a real backend system.

---

### 🔹 4. Memory

A simple in-memory system that stores conversation history.

Used for:

* Understanding follow-up questions (e.g. "how much is it?")
* Keeping context between user messages

---

## 🧠 RAG Design Decisions

### 📦 Chunking

* Chunk size: 200
* Overlap: 40
  This helps keep context small but meaningful.

---

### 🔍 Embeddings

* Model: all-MiniLM-L6-v2
  Chosen because it is lightweight and fast, and works well for semantic search.

---

### 🗄️ Vector Database

* FAISS
  Used because it is simple, fast, and easy to integrate locally.

---

### 🎯 Retrieval

* Top-K = 3
  We retrieve the most relevant chunks and then filter them based on the query.

---

### 🚫 Hallucination Prevention

* If no relevant documents are found → return safe fallback message
* Responses are always based on retrieved context only

---

## 💬 Example Queries

### 📖 RAG

* Do you have vegan pasta?
* Is the chicken grilled or fried?
* What are your opening hours on weekends?
* Do you host birthday events?

### ⚙️ Operations

* book a table
* check availability
* what is today’s special?
* check loyalty points

### 🔁 Follow-up

* how much is it?
* for 4 people

---

## 🧪 Example Output

```text
User: do you have vegan pasta?
Bot: Vegan Pasta Primavera – £13

User: how much is it?
Bot: £13

User: book a table
Bot: Table booked for Customer at Downtown on tomorrow at 8 PM.
```

---

## 🧩 Architecture Diagram

```text
                ┌────────────────────┐
                │      User Query     │
                └─────────┬──────────┘
                          │
                          ▼
               ┌──────────────────────┐
               │   Orchestrator       │
               │ - Intent Detection   │
               │ - Memory Handling    │
               │ - Routing            │
               └───────┬───────┬──────┘
                       │       │
          ┌────────────┘       └────────────┐
          ▼                                  ▼
 ┌───────────────────┐            ┌────────────────────┐
 │   RAG Agent       │            │ Operations Agent   │
 │ - FAISS Search    │            │ - Tools (Booking)  │
 │ - Context Filter  │            │ - Availability     │
 └─────────┬─────────┘            └─────────┬──────────┘
           ▼                                ▼
   ┌────────────────────────────────────────────┐
   │              Response to User              │
   └────────────────────────────────────────────┘
```

---

## 📌 Assumptions

* Booking data is static (no real database)
* Tools simulate backend behavior
* No real-time availability check
* Memory is session-based only (not persistent across restarts)
* Vector database is pre-built locally using FAISS

---

## 🧠 Why FAISS + MiniLM?

* FAISS is used because it is lightweight, fast, and works well for local similarity search without needing external services.
* MiniLM-L6-v2 is used because it provides a good balance between speed and embedding quality.
* This combination allows the system to run efficiently on a local machine without GPU dependency.

---

## ⚙️ Why rule-based LLM-free approach?

* The system focuses on deterministic and reliable responses
* Avoids hallucinations caused by generative models
* Keeps control inside the orchestrator and RAG layer
* Reduces cost and dependency on external APIs (OpenAI / Gemini)
* Suitable for production-style backend systems where accuracy is more important than creativity

---

## ▶️ How to Run

### 1. Run ingestion

```bash
python rag/ingest.py
```

### 2. Run the assistant

```bash
python main.py
```

---

## 📝 Notes

* The system is designed as a multi-agent architecture, not a single chatbot
* Each component has a clear responsibility
* Focus was on correctness and structure rather than UI
