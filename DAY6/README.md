# 🔀 Day 6: Workflows, Intent Routing & LangGraph State Machines

[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![LangGraph](https://img.shields.io/badge/LangGraph-StateGraph-purple.svg)](https://langchain-ai.github.io/langgraph/)
[![Groq Cloud](https://img.shields.io/badge/LLM-Groq%20Cloud-orange.svg)](https://groq.com/)
[![ChromaDB](https://img.shields.io/badge/VectorDB-ChromaDB-green.svg)](https://www.trychroma.com/)

Welcome to **Day 6** of the Agentic AI series. In this module, we transition from monolithic single-agent loops to **modular, graph-driven multi-agent workflows** using **LangGraph**. By decomposing complex agent responsibilities into focused specialists governed by explicit state machines, conditional routing edges, and post-execution review nodes, we achieve deterministic control, reduced token overhead, and robust handling of diverse customer interactions.

---

## 🎯 Overview & Objectives

- **Domain:** *BrightPage Stationery & Office Supplies*
- **Primary Notebook:** [`task.ipynb`](task.ipynb) (11 fully executed cells)
- **Models Used:** `openai/gpt-oss-120b` via Groq Cloud (`ChatGroq`, `temperature=0.2`) & `all-MiniLM-L6-v2` dense embeddings.
- **Core Deliverables:**
  1. Plain-Python intent router (`handle`) using Pydantic structured output.
  2. Compiled LangGraph workflow (`StateGraph`) with typed state, conditional router, and focused specialist agents.
  3. Visual graph rendering using Mermaid diagrams ([`brightpage_router_graph.png`](brightpage_router_graph.png)).
  4. Real-time streaming evaluation across 8 complex customer edge cases (including code-switched Telugu-English queries).
  5. **Student 50% Extension:** 4-way intent router (`order`, `faq`, `complaint`, `other`) featuring a post-order validation node (`review_order`) that flags bulk orders for owner review ([`brightpage_extended_graph.png`](brightpage_extended_graph.png)).

---

## 🧠 Architecture & Engineering Concepts

### 1. Monolithic Agents vs. Graph-Driven Workflows
Monolithic agents equipped with dozens of tools often suffer from tool confusion, excessive token consumption, and unpredictable execution paths. LangGraph solves this by enforcing:
- **Separation of Concerns:** Each node runs a single, narrowly scoped specialist agent or deterministic function.
- **Explicit Transitions:** Edges and conditional routing functions dictate which node can run next based on the current state.
- **Zero-Token Shortcuts:** Queries requiring no generative reasoning (e.g., standard greetings or out-of-scope banter) bypass expensive LLM loops entirely.

```
┌────────────────────────────────────────────────────────────────────────┐
│                     BrightPage LangGraph Workflow                      │
└────────────────────────────────────────────────────────────────────────┘

                           ┌───────────────┐
                           │    __START__  │
                           └───────┬───────┘
                                   │
                                   ▼
                           ┌───────────────┐
                           │   classify    │
                           └───────┬───────┘
                                   │ (conditional edge: route)
                 ┌─────────────────┼─────────────────┐
                 │                 │                 │
                 ▼                 ▼                 ▼
          ┌─────────────┐   ┌─────────────┐   ┌─────────────┐
          │ answer_faq  │   │ take_order  │   │    other    │
          │ (FAQ Agent) │   │(Order Agent)│   │(Static Resp)│
          └──────┬──────┘   └──────┬──────┘   └──────┬──────┘
                 │                 │                 │
                 └─────────────────┼─────────────────┘
                                   │
                                   ▼
                           ┌───────────────┐
                           │    __END__    │
                           └───────────────┘
```

### 2. Principle of Least Privilege: Focused Specialist Agents
Instead of granting one agent access to both read tools and transactional write tools:
- **`faq_agent`:** Granted `[search_brightpage_faq, get_stationery_price, is_store_open, check_delivery_fee]`. Deliberately restricted from accessing `log_stationery_order` to prevent unauthorized database modifications during information queries.
- **`order_agent`:** Granted `[get_stationery_price, check_delivery_fee, log_stationery_order]`. Focused exclusively on parameter extraction and transactional persistence.
- **`other` Node:** Employs a pure deterministic Python function returning a polite store greeting with **zero LLM invocations**.

### 3. State Management & Conditional Routing
- **Shared State (`BrightPageState`):** A `TypedDict` tracking `message`, `intent`, and `reply` across nodes.
- **Structured Classifier:** Utilizes `llm.with_structured_output(Intent)` where `Intent` is a Pydantic model constraining classifications to `Literal["order", "faq", "other"]`.
- **Conditional Edge (`route`):** Inspects `state["intent"]` and deterministically routes control to the appropriate branch.

### 4. Extended 4-Way Architecture & Post-Order Review (Student 50%)
To handle complex enterprise logistics, the workflow was extended into `my_graph`:
- **`CustomIntent`:** Expands categories to `Literal["order", "faq", "complaint", "other"]`.
- **`CustomShopState`:** Augmented with `order_record` and `approval_status`.
- **`review_order` Node:** Placed immediately downstream of `my_order`. Evaluates newly logged transactions and flags orders meeting any risk trigger (`qty >= 10`, `discount > 0`, or `total > 1000`) with `owner_review_required`.

```
START -> classify -> [faq | complaint | other] ------------------------> END
                 │
                 └──> my_order -> review_order (bulk check) -----------> END
```

---

## 🛠️ Implementation Breakdown

| Step / Cell | Component | Technical Highlights |
| :--- | :--- | :--- |
| **Cells 1–5** | **Environment & Knowledge Setup** | Groq LLM initialization, `LocalWorksheet` binding ([`brightpage_orders.csv`](brightpage_orders.csv)), 16 FAQ embeddings in ChromaDB, and 5 `@tool` definitions. |
| **Cell 6** | **Plain-Python Router (`handle`)** | Baseline classification with `Intent` Pydantic model and `if/elif/else` branching logic. |
| **Cell 7** | **Graph State & Classifier Node** | Defines `BrightPageState(TypedDict)` and `classify(state)` node. |
| **Cell 8** | **Specialist Agent Construction** | Assembles `faq_agent` and `order_agent` with restricted toolsets and tailored system instructions (`FAQ_PROMPT`, `ORDER_PROMPT`). |
| **Cell 9** | **LangGraph Compilation & Drawing** | Implements nodes (`answer_faq`, `take_order`, `other`), registers conditional router edge, compiles `StateGraph`, and renders [`brightpage_router_graph.png`](brightpage_router_graph.png). |
| **Cell 10** | **Streaming Evaluation (8/8 Cases)** | Executes `graph.stream(..., stream_mode="updates")` across realistic customer queries, validating routing accuracy and order persistence. |
| **Cell 11** | **Extended 4-Branch Workflow** | Builds `CustomShopState`, adds `complaint` branch, wires `review_order` approval node, and renders [`brightpage_extended_graph.png`](brightpage_extended_graph.png). |

---

## 📊 Evaluation & Verification Results

The compiled graph was evaluated against 8 diverse customer inputs testing ambiguous intents, quantity variations, and code-switched multilingual queries:

| Customer Query | Classified Intent | Executing Node | Result / Verification |
| :--- | :---: | :---: | :--- |
| *"I want to know if you can supply 20 spiral notebooks by tomorrow"* | `faq` | `answer_faq` | Correctly identified as inquiry (quoted Rs 1,530; free delivery; no false order logged). |
| *"I'm Ravi, book 2 a4 copier paper reams for home delivery on 24 Dec"* | `order` | `take_order` | Order parsed and logged to CSV (Rs 640.0 total). |
| *"Naku 2 geometry box sets kavali, store pickup on 28 Dec, my name is Priya"* | `order` | `take_order` | Multilingual Telugu-English mix resolved accurately (Rs 320.0 total). |
| *"Good morning!"* / *"hi"* | `other` | `other` | Handled instantly with static greeting; 0 tokens wasted. |
| *"Hi, delivery charges entha?"* | `faq` | `answer_faq` | Accurate delivery tier FAQ retrieval from ChromaDB. |
| *"Meena: 10 spiral notebooks, store pickup on 30 Dec"* | `order` | `review_order` | Extended graph saved order (Rs 765.0, 10% bulk discount) and flagged `owner_review_required`. |

---

## 📁 Files in This Directory

| File | Description |
| :--- | :--- |
| [`task.ipynb`](task.ipynb) | Complete Day 6 Jupyter notebook with state machines, specialist agents, and verification tests. |
| [`brightpage_router_graph.png`](brightpage_router_graph.png) | Rendered Mermaid diagram of the core 3-branch LangGraph workflow. |
| [`brightpage_extended_graph.png`](brightpage_extended_graph.png) | Rendered Mermaid diagram of the 4-branch workflow with `review_order` node. |
| [`brightpage_orders.csv`](brightpage_orders.csv) | Persistent CSV worksheet recording validated orders. |
| [`README.md`](README.md) | Technical architecture guide, design principles, and execution walkthrough (this file). |

---

## 🚀 How to Run

### Option A: Google Colab (Recommended)
1. Open [`DAY6/task.ipynb`](task.ipynb) in Google Colab.
2. In the **Secrets (🔑)** panel, add `GROQ_API_KEY` and toggle **Notebook access** to **ON**.
3. Run all cells (`Ctrl + F9`). The notebook runs in standard Python environments without external graphics drivers.

### Option B: Local Setup
1. Ensure your local virtual environment is active:
   ```bash
   pip install langchain langchain-groq langgraph chromadb sentence-transformers pydantic python-dotenv ipython
   ```
2. Verify your `GROQ_API_KEY` is present in the root `.env` file.
3. Launch Jupyter and execute [`DAY6/task.ipynb`](task.ipynb):
   ```bash
   jupyter notebook DAY6/task.ipynb
   ```
