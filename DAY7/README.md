# 🤝 Day 7: LangGraph Workflows & Human-in-the-Loop Approval

Welcome to **Day 7** of the Agentic AI series. This module builds a graph-based bakery order workflow with structured order extraction, a human approval interrupt, and approval-gated persistence. Instead of allowing the model-backed sales stage to write an order immediately, the graph pauses for an owner decision and resumes along an explicit approval or decline path.

---

## 🎯 Overview & Objectives

- **Domain:** *Sweet Crumbs Home Bakery*
- **Model:** `openai/gpt-oss-120b` via Groq Cloud (`ChatGroq`, `temperature=0.2`).
- **Core deliverables:**
  1. Extract a typed order from a customer's message with a Pydantic schema.
  2. Calculate the order total from the bakery menu.
  3. Pause the LangGraph workflow with `interrupt` so the owner can approve or decline.
  4. Save an order only after approval; return a decline response without writing it otherwise.
  5. Resume the interrupted graph using LangGraph's `Command(resume=...)`.

---

## 🧠 Architecture & Workflow

```text
Customer message
      │
      ▼
  sales node ── Extract structured order and calculate total
      │
      ▼
owner_approval ── interrupt and wait for owner decision
      │
      ├── approved ──> operations ──> append to data/orders.csv ──> END
      │
      └── declined ──> decline ──> return a non-confirmation ──> END
```

### 1. Structured Order Extraction

The `Order` Pydantic model requires the customer's name, a supported menu item, a quantity of at least one, a pickup date, and an eggless preference. The `sales` node uses the structured-output model to turn the customer message into an order and calculate its total from `MENU`.

### 2. Human-in-the-Loop Approval

The `owner_approval` node calls LangGraph's `interrupt` with the draft order. The terminal app displays the order details and prompts the owner for `yes` or `no`. It then resumes the same graph thread with `Command(resume=answer)`.

Each incoming order is assigned a new UUID thread ID by the app. Approval routes to `operations`, which writes the order to the CSV file; decline routes to `decline` and does not save the order.

### 3. Local CSV Persistence

Approved orders are appended to `data/orders.csv`. The file is created when needed and receives a header row on first write. The generated `data/` directory is ignored by Git so local customer/order records are not included in repository changes.

---

## 🛠️ Files in This Directory

| File | Description |
| :--- | :--- |
| [`app.py`](app.py) | Terminal customer and owner prompts; resumes interrupted workflows. |
| [`graph.py`](graph.py) | State definition, extraction, approval interrupt, and graph routing. |
| [`tools.py`](tools.py) | Groq model initialization, bakery menu, and approved-order CSV writer. |
| [`requirements.txt`](requirements.txt) | Python packages required for the Day 7 app. |
| [`tests/test.csv`](tests/test.csv) | Five sample customer prompts and expected policy/order details. |
| [`.env.example`](.env.example) | Day-level template for the required `GROQ_API_KEY` variable. |
| [`.gitignore`](.gitignore) | Excludes local environment files, credentials, generated data, and caches. |

---

## 🚀 How to Run

### Local Setup

1. Create and activate a virtual environment from the repository root, then install the Day 7 dependencies:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r DAY7/requirements.txt
   ```
   On Windows, activate with `.venv\Scripts\activate`.
2. Provide `GROQ_API_KEY` through an untracked `.env` file in the repository root or as an environment variable. The root `.env.example` shows the variable name and placeholder format; replace the placeholder locally and never commit the actual key.
3. Run the app from the repository root:
   ```bash
   python DAY7/app.py
   ```
4. Enter a customer message, then approve or decline the displayed order when prompted. Type `quit` at the customer prompt to exit.

The `tests/test.csv` file contains sample prompts for manual evaluation; it is not an executable automated test suite.
