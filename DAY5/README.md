# 🧠 Day 5: Thread Memory (LangGraph), ChromaDB RAG & PDF Document Intelligence

Welcome to **Day 5** of the Agentic AI series. In this module, we advance from single-turn stateless tools to **isolated multi-turn thread memory** using LangGraph's `InMemorySaver`, implement semantic **Retrieval-Augmented Generation (RAG)** using **ChromaDB**, and deploy a multi-paragraph PDF document question-answering pipeline with strict boundary grounding.

---

## 🎯 Objectives & Overview

- **Domains:**
  - *BrightPage Stationery & Office Supplies* (Autonomous sales agent with thread-isolated memory & FAQ RAG tool)
  - *Multi-Paragraph PDF Lab* (*The Whispering Umbrella* — extraction, chunking, indexing, and grounded QA)
- **Models Used:** `openai/gpt-oss-120b` via Groq Cloud (`ChatGroq`, `temperature=0.2`) & `all-MiniLM-L6-v2` embeddings (`sentence-transformers`).
- **Core Goals:** Isolate concurrent customer dialogues using `thread_id`, index business policies into vector storage, expose retrieval as an autonomous `@tool`, evaluate against an 18-row benchmark suite, and extract grounded facts from PDF documents.

---

## 🧠 Architecture & Engineering Concepts

### 1. The Three Tiers of Agent Memory
```
┌────────────────────────────────────────────────────────┐
│                   Agent Memory Model                   │
├──────────────────────┬─────────────────┬───────────────┤
│ Short-Term Memory    │ Long-Term Memory│ Knowledge     │
│ (Conversational)     │ (Customer DB)   │ (RAG Vector)  │
├──────────────────────┼─────────────────┼───────────────┤
│ - Thread scope       │ - Across chats  │ - Fixed docs  │
│ - InMemorySaver      │ - SQL / Sheets  │ - ChromaDB    │
│ - Preserves context  │ - Preferences   │ - FAQs / PDF  │
└──────────────────────┴─────────────────┴───────────────┘
```

### 2. Multi-Turn Session Isolation (`InMemorySaver` + `thread_id`)
- Passing `checkpointer=InMemorySaver()` into `create_agent` allows session tracking without state leakage.
- Requests pass `config={"configurable": {"thread_id": "<unique_id>"}}`:
  - Thread `"ravi"` retains Ravi's cart, pricing discount, and customer name throughout his order journey.
  - Thread `"sravani"` operates simultaneously in a clean context with zero data spill from Ravi's session.

### 3. Vector Embeddings, Chunking & Semantic Search (`ChromaDB`)
- **Text Chunking Pipeline:** Implemented `chunk_text(text, chunk_size=220, overlap=40)` to divide document bodies into dense semantic passages while maintaining transition continuity.
- **Embedding Generation:** Leveraged `SentenceTransformerEmbeddingFunction("all-MiniLM-L6-v2")` to project text chunks into dense 384-dimensional vector space.
- **RAG as a Tool:** Wrapped vector retrieval inside `@tool search_brightpage_faq(question)`, allowing the agent to query store policy chunks dynamically before generating responses.

### 4. PDF Document RAG Lab (`story_rag.pdf`)
- Ingested multi-paragraph PDF text using `pypdf.PdfReader`.
- Segmented into clean paragraph chunks and stored in a distinct ChromaDB collection (`story_pdf_rag`).
- Verified grounded QA:
  - Answers factual questions accurately when supported by text.
  - Demonstrates strict hallucination resistance: outputs *"The answer is not available in the PDF."* when asked out-of-document queries (e.g., questions about unmentioned pet dogs).

---

## 🛠️ Step-by-Step Implementation Breakdown

1. **Section 1 · Setup & Persistent Storage:**
   - Initializes `ChatGroq(model="openai/gpt-oss-120b", temperature=0.2)` with `invoke_retry`.
   - Connects to Google Sheets (`gspread` in Colab) or local CSV (`LocalWorksheet`).
2. **Section 2 · ChromaDB FAQ Knowledge Base:**
   - Upserts 16 store policies and FAQs into the `brightpage_faq` collection.
3. **Section 3 · Chunking & Autonomous Tools:**
   - Defines `@tool` functions: `get_stationery_price`, `is_store_open`, `check_delivery_fee`, `search_brightpage_faq`, and `log_stationery_order`.
4. **Section 4 · Thread Memory Agent (`InMemorySaver`):**
   - Binds checkpointer and verifies session isolation between `"ravi"` and `"sravani"`.
5. **Section 5 · Customer Edge-Case Testing & Sign-Off:**
   - Evaluates the agent against all 18 benchmark queries in [`tests.csv`](tests.csv).
   - Achieves a **94% pass rate (17/18)**.
6. **Section 6 · Standalone Multi-Paragraph PDF RAG Lab:**
   - Parses [`story_rag.pdf`](story_rag.pdf), indexes chunks into vector storage, and verifies question answering.

---

## 📁 Files in This Directory

| File | Description |
| :--- | :--- |
| [`task.ipynb`](task.ipynb) | Day 5 notebook containing thread memory, ChromaDB FAQ RAG, sign-off evaluation, and the PDF RAG lab. |
| [`story_rag.pdf`](story_rag.pdf) | Multi-paragraph PDF document used for vector chunking and question answering. |
| [`tests.csv`](tests.csv) | 18-query sign-off evaluation test suite covering pricing, FAQs, and edge cases. |
| [`brightpage_orders.csv`](brightpage_orders.csv) | Local CSV mirror logging confirmed stationery orders. |
| [`README.md`](README.md) | Technical architecture guide, memory tier breakdown, and run instructions (this file). |

---

## 🚀 How to Run

### Option A: Google Colab (Recommended)
1. Upload [`task.ipynb`](task.ipynb), [`story_rag.pdf`](story_rag.pdf), and [`tests.csv`](tests.csv) to Google Colab.
2. In the **Secrets (🔑)** panel, add your `GROQ_API_KEY` and toggle **Notebook access** to ON.
3. Run all cells (`Ctrl + F9`). Authenticate with Google Sheets when prompted.

### Option B: Local Setup
1. Ensure your virtual environment is active and dependencies are installed:
   ```bash
   pip install langchain langchain-groq langgraph chromadb sentence-transformers pypdf gspread pydantic python-dotenv
   ```
2. Verify `GROQ_API_KEY` is set in your root `.env` file:
   ```env
   GROQ_API_KEY=gsk_your_groq_api_key_here
   ```
3. Launch Jupyter:
   ```bash
   jupyter notebook task.ipynb
   ```
