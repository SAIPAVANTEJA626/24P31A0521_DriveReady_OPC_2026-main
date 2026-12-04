# 🤖 Agentic AI Workshop & Implementations

[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![LangChain](https://img.shields.io/badge/LangChain-Integration-green.svg)](https://www.langchain.com/)
[![Groq](https://img.shields.io/badge/LLM-Groq%20Cloud-orange.svg)](https://groq.com/)
[![Google Gemini](https://img.shields.io/badge/LLM-Google%20Gemini-blue.svg)](https://ai.google.dev/)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebooks-orange.svg)](https://jupyter.org/)

Hands-on repository tracking the progressive architecture of autonomous LLM agents — from single API calls and safety guardrails to composable LCEL chains, tool execution loops, LangGraph workflows, vector-backed RAG, and human-approved order processing.

---

## 🗂️ Daily Modules & Navigation

| Module | Focus & Domain | Documentation | Notebook |
| :--- | :--- | :---: | :---: |
| **Day 1** | **LLM Fundamentals, Groq API & Prompt Guard**<br>Sweet Crumbs Home Bakery Assistant | [📖 Day 1 Guide](DAY1/README.md) | [💻 Day 1 Notebook](DAY1/agenticAI_Day1.ipynb) |
| **Day 2** | **Prompts, Memory & Structured Agent Architecture**<br>BrightPage Stationery & Office Supplies Assistant | [📖 Day 2 Guide](DAY2/README.md) | [💻 Day 2 Notebook](DAY2/agenticAI_Day2.ipynb) |
| **Day 3** | **LCEL Chains, Systematic Evaluation & Agent Sneak Peek**<br>Composable Chains, CSV Evaluations & Google Gemini | [📖 Day 3 Guide](DAY3/README.md) | [💻 Day 3 Notebook](DAY3/task.ipynb) |
| **Day 4** | **Tool Calling, Structured Outputs & Persistent Logs**<br>LangChain `@tool`, Pydantic Schemas, Sheets Logging & Execution Traces | [📖 Day 4 Guide](DAY4/README.md) | [💻 Day 4 Notebook](DAY4/task.ipynb) |
| **Day 5** | **Thread Memory, ChromaDB RAG & PDF Extraction**<br>LangGraph `InMemorySaver`, Vector Search, Semantic FAQs & PDF RAG | [📖 Day 5 Guide](DAY5/README.md) | [💻 Day 5 Notebook](DAY5/task.ipynb) |
| **Day 6** | **Workflows, Intent Routing & LangGraph State Machines**<br>StateGraph, Focused Specialist Agents, Intent Router & Post-Order Review | [📖 Day 6 Guide](DAY6/README.md) | [💻 Day 6 Notebook](DAY6/task.ipynb) |
| **Day 7** | **LangGraph Workflows & Human-in-the-Loop Approval**<br>Interrupts, structured order extraction & approval-gated persistence | [📖 Day 7 Guide](DAY7/README.md) | [💻 Day 7 App](DAY7/app.py) |
| **Day 8** | **An AI Workforce with a Supervisor**<br>Supervisor routing, specialist agents, bakery tools & owner-approved order execution | [📖 Day 8 Guide](DAY8/README.md) | [💻 Day 8 App](DAY8/app.py) |
| **Day 9** | **Production-Ready Agentic AI Ordering Assistant**<br>Order validation, human confirmation, Google Sheets persistence & notifications | [📖 Day 9 Guide](DAY9/README.md) | [💻 Day 9 App](DAY9/bot.py) |

---

## 🚀 Quickstart

1. **Clone & Set Up Virtual Environment:**

   ```bash
   git clone https://github.com/harsha-medapati/24B11CS275_DriveReady_OPC_2026.git
   cd 24B11CS275_DriveReady_OPC_2026
   python -m venv venv
   .\venv\Scripts\activate   # On Windows
   # source venv/bin/activate # On Linux/macOS
   ```

2. **Configure API Keys:**

   ```bash
   cp .env.example .env
   ```

   Add your keys inside `.env`:

   ```env
   GROQ_API_KEY=gsk_your_groq_api_key_here
   GOOGLE_API_KEY=your_gemini_api_key_here
   ```

   *(For Google Colab, add them under the **Secrets (🔑)** panel and toggle **Notebook access** to ON).*

3. **Install Dependencies & Launch:**

   ```bash
   pip install langchain langchain-groq langchain-google-genai langgraph chromadb sentence-transformers pypdf gspread openai pydantic ipywidgets python-dotenv
   jupyter notebook
   ```

---

## 📁 Repository Structure

```text
.
├── .env.example                  # Environment variables template (Groq & Gemini)
├── .gitignore                    # Git ignore rules for secrets & caches
├── README.md                     # Main repository hub (this file)
├── DAY1/
│   ├── .env.example              # Local day-level env template
│   ├── README.md                 # Detailed Day 1 technical breakdown
│   └── agenticAI_Day1.ipynb      # Sweet Crumbs Bakery implementation
├── DAY2/
│   ├── README.md                 # Detailed Day 2 technical breakdown
│   └── agenticAI_Day2.ipynb      # BrightPage Stationery implementation
├── DAY3/
│   ├── README.md                 # Detailed Day 3 LCEL & Evaluation guide
│   ├── task.ipynb                # Composable chains, evaluation & agent notebook
│   ├── tests.csv                 # 13 regression test cases for Sweet Crumbs Bakery
│   └── brightpage_tests.csv      # 10 test cases for BrightPage Stationery
├── DAY4/
│   ├── README.md                 # Detailed Day 4 Tools & Traces guide
│   ├── task.ipynb                # Autonomous tool-calling agent implementation
│   ├── sweet_crumbs_orders.csv   # Local persistent order log for Sweet Crumbs Bakery
│   └── brightpage_orders.csv     # Local persistent order log for BrightPage Stationery
├── DAY5/
│   ├── README.md                 # Detailed Day 5 Thread Memory & RAG guide
│   ├── task.ipynb                # Thread memory, ChromaDB RAG & PDF notebook
│   ├── story_rag.pdf             # Multi-paragraph PDF document for vector extraction
│   ├── tests.csv                 # 18-query sign-off evaluation test suite
│   └── brightpage_orders.csv     # Local persistent order log for BrightPage Stationery
├── DAY6/
│   ├── README.md                 # Detailed Day 6 LangGraph & Workflow guide
│   ├── task.ipynb                # StateGraph, specialist agents & review node notebook
│   ├── brightpage_router_graph.png # Rendered Mermaid router workflow diagram
│   ├── brightpage_extended_graph.png # Rendered Mermaid 4-branch extended graph
│   └── brightpage_orders.csv     # Persistent CSV worksheet for stationery orders
├── DAY7/
│   ├── README.md                 # Detailed Day 7 LangGraph and approval guide
│   ├── app.py                    # Customer/owner terminal interaction and interrupt resume
│   ├── graph.py                  # Order extraction and approval-gated LangGraph workflow
│   ├── tools.py                  # Groq model setup, bakery menu, and order persistence
│   ├── requirements.txt          # Day 7 Python dependencies
│   └── tests/
│       └── test.csv              # Five sample order and policy prompts
├── DAY8/
│   ├── README.md                 # Detailed Day 8 supervisor and agent workflow guide
│   ├── agents.py                 # Sales, marketing, approval, and operations workers
│   ├── app.py                    # Terminal customer/owner interaction and graph resume
│   ├── team.py                   # Shared state, supervisor routing, and LangGraph definition
│   ├── tools.py                  # Groq model, bakery tools, ChromaDB FAQs, and CSV persistence
│   └── requirements.txt          # Day 8 Python dependencies
└── DAY9/
    ├── .env.example              # Environment variables template
    ├── .gitignore                # Day 9 ignore rules
    ├── README.md                 # Detailed Day 9 project documentation
    ├── agents.py                 # Agent definitions and responsibilities
    ├── bot.py                    # Customer ordering chatbot
    ├── requirements.txt          # Day 9 Python dependencies
    ├── team.py                   # Agent team and workflow coordination
    └── tools.py                  # Bakery tools and integrations
```

---

## 🎯 Project Goal

Progressively develop practical Agentic AI applications using modern LLM frameworks, tool integration, workflow orchestration, memory, retrieval-augmented generation, and human-approved execution.

Each daily module builds on the previous concepts and demonstrates a step toward developing reliable, autonomous AI assistants.
