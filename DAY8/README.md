# 🤝 Day 8: An AI Workforce with a Supervisor

Welcome to **Day 8** of the Agentic AI series. This module expands the bakery workflow into a small AI workforce coordinated by a LangGraph supervisor. Sales and marketing handle different requests, shared tools answer customer questions, and a valid order must pass an owner approval interrupt before it can be saved and invoiced.

---

## 🎯 Overview & Objectives

- **Domain:** *Sweet Crumbs Home Bakery*
- **Model:** `openai/gpt-oss-120b` via Groq Cloud (`ChatGroq`, `temperature=0.2`).
- **Core deliverables:**
  1. Coordinate sales, marketing, approval, and operations nodes with a LangGraph `StateGraph`.
  2. Route customer and owner requests with a structured supervisor decision.
  3. Answer bakery questions with menu, opening-hours, and ChromaDB FAQ tools.
  4. Extract and validate typed orders, then calculate totals from the bakery menu.
  5. Pause for owner approval before saving an order or issuing its invoice.
  6. Record agent decisions and activity in a local log.

---

## 🧠 Architecture & Workflow

```text
Incoming message
      │
      ▼
  supervisor ── Choose the next worker using a structured decision
      │
      ├── sales ── Answer a customer or extract a complete order
      │                │
      │                └── valid order ──> owner_approval ── interrupt
      │                                           │
      │                          approved ────────┴──────── declined
      │                             │                          │
      │                             ▼                          ▼
      │                        operations                  decline
      │                    save CSV + invoice          non-confirmation
      │                             │                          │
      ├── marketing ── Draft an owner-requested post ──────────┤
      │                                                        ▼
      └──────────────────────────────────────────────────────> END
```

### 1. Supervisor and Shared State

`team.py` defines the graph state and a structured supervisor decision. The supervisor uses the message and the workers already recorded in `done` to choose `sales`, `marketing`, `operations`, or `FINISH`. The graph sends worker results back to the supervisor, and code rules stop completed requests from being handled again.

Before routing to order processing, the supervisor checks that the order contains a supported item, a non-empty name and pickup date, a positive whole-number quantity, an eggless choice, and a matching total. Invalid or incomplete orders cannot enter the approval and operations path.

### 2. Sales, Marketing, and Bakery Tools

The sales worker in `agents.py` answers customer questions with `get_price`, `is_open`, and `search_faq`. For order requests, it uses structured output to collect the required details and calculates the total from `MENU`. The marketing worker writes a short post for owner requests and does not invent prices or offers.

`tools.py` contains the menu and opening hours, plus twelve bakery FAQs stored in a persistent ChromaDB collection. `get_price` accepts only positive whole-number quantities; the other tools look up opening hours and retrieve relevant FAQ entries.

### 3. Owner Approval and Order Execution

When the supervisor routes a valid order to `operations`, the graph first enters `owner_approval`. That node validates the order and pauses with LangGraph's `interrupt`. The terminal app displays the order and asks the owner to approve or decline; it resumes the same graph thread with `Command(resume=answer)`.

An approval routes to `operations`, which validates the order again, appends it to `data/orders.csv`, and returns an invoice. A decline routes to `decline`, which returns a non-confirmation response without saving the order.

### 4. Local Data, Logging, and Configuration

The ChromaDB FAQ collection, approved-order CSV, and `team.log` are stored under the `DAY8/` directory, independent of the current working directory. The graph uses an in-memory checkpointer, and the app creates a new UUID thread for each customer message.

The Groq API key must be provided as the `GROQ_API_KEY` environment variable or in a local, untracked `DAY8/.env` file. The key is read by `tools.py`; do not put credentials in source code or commit them.

---

## 🛠️ Files in This Directory

| File | Description |
| :--- | :--- |
| [`agents.py`](agents.py) | Sales and marketing workers, typed order schemas, owner approval interrupt, operations, and decline handling. |
| [`app.py`](app.py) | Terminal interface for customer messages and owner decisions; invokes and resumes the graph. |
| [`team.py`](team.py) | Shared graph state, structured supervisor, order validation, routing, and in-memory checkpointer. |
| [`tools.py`](tools.py) | Groq model setup, bakery menu and hours, ChromaDB FAQ search, pricing tools, and approved-order CSV writer. |
| [`requirements.txt`](requirements.txt) | Python packages required for the Day 8 app. |

---

## 🚀 How to Run

### Local Setup

1. Create and activate a virtual environment from the repository root, then install the Day 8 dependencies:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r DAY8/requirements.txt
   ```
   On Windows, activate with `.venv\Scripts\activate`.
2. Provide `GROQ_API_KEY` through the environment or a local `DAY8/.env` file. Never add the actual key to source control.
3. Run the app from the repository root:
   ```bash
   python DAY8/app.py
   ```
4. Enter a customer message, or start a message with `Owner:` to request marketing content. For a valid order, answer `yes` or `no` at the owner prompt. Type `quit` at the customer prompt to exit.

The app writes its activity log to `DAY8/team.log`; ChromaDB files and approved orders are stored under `DAY8/data/`.
