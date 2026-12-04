# 🤖 Sweet Crumbs – Agentic AI Bakery Assistant

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![LangChain](https://img.shields.io/badge/LangChain-Framework-green.svg)](https://www.langchain.com/)
[![LangGraph](https://img.shields.io/badge/LangGraph-Agent%20Workflows-orange.svg)](https://www.langchain.com/langgraph)
[![Groq](https://img.shields.io/badge/LLM-Groq%20Cloud-red.svg)](https://groq.com/)
[![Google Gemini](https://img.shields.io/badge/LLM-Google%20Gemini-blue.svg)](https://ai.google.dev/)
[![ChromaDB](https://img.shields.io/badge/Vector%20Database-ChromaDB-purple.svg)](https://www.trychroma.com/)
[![Google Sheets](https://img.shields.io/badge/Integration-Google%20Sheets-green.svg)](https://www.google.com/sheets/about/)
[![GitHub](https://img.shields.io/badge/Version%20Control-GitHub-black.svg)](https://github.com/)

An AI-powered bakery ordering assistant developed using Python, Large Language Models and Multi-Agent AI architecture. The system automates customer interactions, understands bakery requirements, collects order details, validates information, manages customer confirmations and integrates with external services for order persistence and notifications.

This project represents a nine-day Agentic AI development journey, progressing from basic LLM integration and prompt engineering to advanced multi-agent systems, LangGraph workflows, tool execution, memory, retrieval-augmented generation and reliable order processing.

---

# 📌 Project Overview

**Sweet Crumbs Home Bakery Assistant** is an intelligent conversational AI application designed to simplify bakery operations and improve customer ordering experiences.

Customers can interact with the assistant using natural language to:

- 🍰 Enquire about bakery products.
- 💬 Ask bakery-related questions.
- 🛒 Place cake and bakery orders.
- 📅 Specify preferred order dates.
- 🕒 Select preferred pickup or delivery times.
- 📦 Choose pickup or delivery.
- 📍 Provide delivery information when required.
- 📞 Provide customer contact details.
- 🧾 Review their order summary.
- ✅ Confirm their order before saving.
- 📊 Store confirmed orders in Google Sheets.
- 🔔 Trigger order-related notifications.

The system uses specialized AI agents and structured workflows to manage customer conversations, collect order information, validate required details and coordinate order processing.

---

# ✨ Key Features

## 🤖 AI-Powered Chatbot
- Understands natural language customer messages.
- Generates contextual responses using an LLM.
- Handles multi-turn conversations.
- Uses bakery-specific instructions and context.

## 🧠 Multi-Agent Architecture
- Uses specialized agents for different responsibilities.
- Implements supervisor-based task coordination.
- Routes customer requests to appropriate agents.
- Separates sales, marketing, approval and operations responsibilities.

## 🍰 Bakery Product Assistance
- Handles bakery-related enquiries.
- Understands customer product requirements.
- Uses bakery-specific tools and information.

## 🛒 Order Collection
- Collects customer name and contact details.
- Collects product and order information.
- Records preferred date and time.
- Supports pickup and delivery workflows.
- Requests a delivery address when required.

## 🔍 Order Validation
- Checks required order information.
- Identifies missing or blank fields.
- Rejects ambiguous pickup or delivery choices.
- Validates order information before generating a save payload.
- Prevents incomplete orders from proceeding.

## 💰 Order Price Validation
- Requires a numeric amount explicitly associated with a bakery quote.
- Prevents unsupported or ambiguous amounts from being treated as confirmed prices.

## ✅ Customer Confirmation
- Generates an order summary.
- Requires explicit `YES` or `CONFIRM` before saving.
- Prevents unapproved orders from being recorded.

## 📊 Google Sheets Integration
- Integrates with Google Sheets for order persistence.
- Uses Python spreadsheet integration.
- Checks order-saving results.
- Handles previously recorded orders.
- Avoids falsely reporting successful saving when persistence cannot be verified.

## 🔔 Order Notifications
- Integrates order notification functionality.
- Handles notification exceptions.
- Separates order-saving status from notification status.

## 🔐 Security and Reliability
- Uses environment variables for API credentials.
- Protects sensitive configuration files.
- Implements validation and exception handling.
- Includes safeguards against incomplete and duplicate order processing.

---

# 🛠️ Technologies Used

The following technologies were explored and used across the nine-day development journey.

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Groq API | LLM access for chatbot responses and agent reasoning |
| Llama Models | Language model integration through Groq |
| Google Gemini API | LLM experimentation and evaluation |
| LangChain | LLM application development |
| LangChain Expression Language (LCEL) | Composing reusable processing chains |
| LangGraph | Stateful workflows and multi-agent orchestration |
| Prompt Engineering | Designing system instructions and chatbot behaviour |
| Prompt Templates | Creating reusable instructions |
| Pydantic | Structured schemas and data validation |
| Tool Calling | Connecting AI agents with Python functions |
| ChromaDB | Vector database and retrieval experimentation |
| Sentence Transformers | Generating text embeddings |
| RAG | Retrieving relevant information from documents |
| PyPDF | Extracting information from PDF documents |
| InMemorySaver | Maintaining LangGraph workflow state |
| Thread IDs | Identifying conversation workflows |
| CSV | Local data storage and evaluation datasets |
| Google Sheets | External order persistence |
| gspread | Python integration with Google Sheets |
| Google Authentication | Authentication for Google services |
| python-dotenv | Environment variable management |
| Logging | Recording application activities |
| Exception Handling | Handling errors and integration failures |
| Jupyter Notebook | Interactive development and experimentation |
| VS Code | Code editing and application development |
| Git | Version control |
| GitHub | Remote repository and project management |
| Linux / Kali Linux | Development and execution environment |
| Virtual Environment (venv) | Isolated Python dependency management |
| pip | Installing Python dependencies |

*Note: These technologies cover the complete workshop and development journey. Not every technology is required by the final Day 9 application.*

---

# 🏗️ Project Architecture

The application follows a modular multi-agent architecture.

### 1. Supervisor / Team Coordination
- Coordinates agent workflows.
- Manages task routing.
- Directs requests to appropriate specialist responsibilities.

### 2. Sales & Support Agent
- Handles customer conversations.
- Understands bakery requirements.
- Collects order information.
- Handles customer enquiries.

### 3. Marketing Agent
- Handles marketing-related responsibilities.
- Supports promotional and bakery-related interactions.

### 4. Owner Approval
- Supports human approval workflows.
- Controls order execution.
- Prevents unapproved actions from proceeding.

### 5. Operations Agent
- Handles order-processing responsibilities.
- Coordinates order persistence.
- Supports bakery operations.

### 6. Bakery Tools and Integrations
- Connects agents with application functions.
- Handles order validation.
- Integrates external services.
- Supports order-saving and notification operations.

## Overall Order Processing Workflow

```mermaid
flowchart TD
    A[Customer] --> B[AI Chatbot]
    B --> C[Groq LLM]
    C --> D[Agent Team]
    D --> E[Sales and Support]
    E --> F[Collect Order Details]
    F --> G[Validate Required Information]
    G --> H{Complete Order?}
    H -->|No| I[Ask Follow-up Questions]
    I --> F
    H -->|Yes| J[Generate Order Summary]
    J --> K[Customer Confirmation]
    K --> L{YES or CONFIRM?}
    L -->|No| M[Do Not Save]
    L -->|Yes| N[Save Order]
    N --> O[Google Sheets]
    N --> P[Notification Function]
```

*Conceptual representation of the bakery order-processing workflow.*

---

# 📚 Complete Development Journey – DAY 1 to DAY 9

## DAY 1 – LLM Fundamentals and Prompt Guardrails

**Technologies:** Python, Groq API, LLMs, Prompt Engineering.

Development steps:

- Learned Large Language Model fundamentals.
- Connected Python applications to Groq API.
- Configured API authentication.
- Created the initial Sweet Crumbs Home Bakery Assistant.
- Designed system prompts and user prompts.
- Implemented prompt guardrails.
- Explored LLM response generation.
- Tested customer interactions.

**Outcome:** Developed the foundation of an AI-powered bakery assistant.

## DAY 2 – Prompts, Memory and Agent Architecture

**Technologies:** Python, LangChain, Prompt Templates, Conversation Memory.

Development steps:

- Explored advanced prompt engineering.
- Created reusable prompt templates.
- Worked with system, human and AI message structures.
- Explored conversation context and memory.
- Organized chatbot responsibilities.
- Developed structured agent architecture.
- Explored the BrightPage Stationery assistant.

**Outcome:** Improved conversational consistency and application organization.

## DAY 3 – LCEL Chains and Model Evaluation

**Technologies:** LangChain, LCEL, Groq, Google Gemini, CSV.

Development steps:

- Explored LangChain Expression Language.
- Created composable LLM chains.
- Connected prompts, models and output components.
- Experimented with Google Gemini integration.
- Created CSV-based evaluation datasets.
- Tested chatbot responses.
- Explored regression testing.
- Evaluated AI responses against predefined test cases.

**Outcome:** Developed reusable LLM pipelines and systematic response evaluation methods.

## DAY 4 – Tool Calling and Structured Outputs

**Technologies:** LangChain, Python, Pydantic, Google Sheets, CSV, Logging.

Development steps:

- Implemented Python functions as tools.
- Explored LangChain `@tool`.
- Created structured output schemas.
- Used Pydantic for data validation.
- Connected AI agents with external functions.
- Explored Google Sheets integration.
- Implemented execution logging.
- Explored execution traces and persistent records.

**Outcome:** Enabled AI agents to interact with external functions and structured data.

## DAY 5 – Memory, ChromaDB and RAG

**Technologies:** LangGraph, ChromaDB, Sentence Transformers, PyPDF, RAG.

Development steps:

- Explored persistent conversation threads.
- Used LangGraph InMemorySaver.
- Implemented thread-based memory concepts.
- Generated text embeddings.
- Explored ChromaDB vector storage.
- Implemented semantic similarity search.
- Extracted information from PDF documents using PyPDF.
- Explored Retrieval-Augmented Generation.
- Tested retrieval using evaluation datasets.

**Outcome:** Learned how AI assistants can retrieve information from stored documents and vector databases.

## DAY 6 – LangGraph and Intelligent Workflow Routing

**Technologies:** LangGraph, StateGraph, Python, Conditional Edges, Specialist Agents.

Development steps:

- Created graph-based AI workflows.
- Defined shared application state.
- Implemented StateGraph.
- Created specialist agent nodes.
- Implemented intent classification.
- Added conditional routing.
- Connected workflow nodes.
- Explored post-order review.
- Created workflow diagrams.

**Outcome:** Developed structured workflows where different agents handle different customer requirements.

## DAY 7 – Human-in-the-Loop Approval

**Technologies:** LangGraph, Groq, Python, Pydantic, CSV, Checkpointing.

Development steps:

- Developed structured order extraction.
- Implemented order validation.
- Explored LangGraph interrupts.
- Implemented human approval.
- Used thread IDs and workflow checkpointing.
- Implemented workflow interruption and resumption.
- Created owner approval functionality.
- Added approval-gated order persistence.
- Tested approved and rejected order scenarios.

**Outcome:** Developed a controlled order-processing workflow requiring human authorization.

## DAY 8 – Multi-Agent AI Workforce

**Technologies:** Python, LangGraph, Groq, Multi-Agent Architecture, Tool Calling.

Development steps:

- Developed an AI workforce with a supervisor.
- Created specialist agents.
- Implemented Sales, Marketing, Approval and Operations responsibilities.
- Designed shared workflow state.
- Implemented supervisor-based routing.
- Connected specialist agents with bakery tools.
- Integrated order-processing functionality.
- Organized the application into separate modules.
- Tested agent coordination.

**Outcome:** Developed a coordinated AI workforce with supervisor-based task management.

## DAY 9 – Reliable Bakery Ordering Application

**Technologies:** Python, Groq API, LangChain, LangGraph, Pydantic, Google Sheets, gspread, python-dotenv.

Development steps:

**1. Application Architecture**
- Organized the application into separate Python modules.
- Separated agent definitions, chatbot interaction, team coordination and tools.
- Configured application dependencies.
- Set up environment variables.

**2. AI Agent Development**
- Connected the chatbot to the Groq LLM.
- Organized agent responsibilities.
- Implemented customer-facing conversational interaction.
- Used bakery-specific instructions and context.

**3. Customer Order Collection**
- Collected bakery product details.
- Collected pickup or delivery preference.
- Collected preferred order date and time.
- Collected customer contact information.
- Collected customer name.
- Requested a delivery address when delivery was selected.

**4. Order Validation and Guardrails**
- Checked whether required information was available.
- Prevented incomplete orders from proceeding.
- Validated pickup and delivery choices.
- Rejected ambiguous or negated responses.
- Required a numeric amount explicitly associated with a bakery quote.
- Prevented order summaries from being generated with missing required information.
- Prevented save payloads from being generated with blank fields.
- Ensured pickup orders did not unnecessarily require a delivery address.

**5. Human Confirmation**
- Generated an order summary.
- Required explicit `YES` or `CONFIRM` before saving.
- Prevented unapproved orders from being persisted.
- Distinguished order requests from confirmed orders.

**6. Google Sheets Integration**
- Connected the application to Google Sheets.
- Used gspread for spreadsheet integration.
- Implemented order persistence.
- Added checks for previously recorded orders.
- Handled saving failures without falsely reporting successful confirmation.

**7. Notification Integration**
- Integrated order notification functionality.
- Connected notification execution to the order-processing flow.
- Added exception handling for notification failures.
- Separated order persistence status from notification status.

**8. Reliability and Error Handling**
- Added checks for missing information.
- Handled invalid customer responses.
- Added safeguards against duplicate order recording.
- Added exception handling for external integrations.
- Ensured the application does not claim an order is confirmed when saving cannot be verified.

**Main application components:**

| File | Responsibility |
|---|---|
| `agents.py` | Agent definitions and responsibilities |
| `bot.py` | Customer-facing chatbot and order interaction |
| `team.py` | Agent team and workflow coordination |
| `tools.py` | Bakery tools and integrations |
| `requirements.txt` | Python dependencies |
| `.env.example` | Environment variable template |
| `.gitignore` | Files excluded from version control |
| `README.md` | Day 9 technical documentation |

**Outcome:** Developed a structured bakery ordering assistant with order validation, customer confirmation, external order persistence and notification handling.

---

# 💬 Example Customer Interaction

**Customer:**

```text
Hi, I want to order two egg puffs.
```

**AI Assistant:**

```text
Will this be for pickup or delivery?
```

**Customer:**

```text
Pickup.
```

**AI Assistant:**

```text
What time would you prefer?
```

The assistant continues collecting the required order information, validates the details, generates an order summary and requests explicit customer confirmation before attempting to save the order.

*Illustrative example based on the ordering workflow.*

---

# 📊 Order Management

The application uses Google Sheets for external order persistence.

The order-processing workflow is designed to:

- Collect required customer information.
- Validate the order before saving.
- Generate an order summary.
- Require customer confirmation.
- Check whether an order has already been recorded.
- Verify the result of the persistence operation.
- Trigger the configured notification functionality.

An order is not treated as confirmed merely because the customer requested it. Confirmation depends on the verified order-saving result.

---

# 🔒 Security and Reliability

- 🔑 API credentials are managed through environment variables.
- 🚫 `.env` files should not be committed to GitHub.
- 🛡️ `.gitignore` excludes sensitive files and unnecessary generated content.
- ✅ Required order fields are validated before saving.
- 🔐 Explicit confirmation is required before order persistence.
- ⚠️ External integration failures are handled separately.
- 📊 Duplicate order recording is checked.
- 🧾 Order-saving status is distinguished from notification status.

---

# 🚀 Installation and Setup

## 1. Clone the Repository

```bash
git clone https://github.com/SAIPAVANTEJA626/24P31A0521_DriveReady_OPC_2026-main.git
```

## 2. Navigate to the Project Folder

```bash
cd 24P31A0521_DriveReady_OPC_2026-main
```

## 3. Create a Virtual Environment

```bash
python3 -m venv .venv
```

## 4. Activate the Virtual Environment

Linux / Kali Linux:

```bash
source .venv/bin/activate
```

Windows:

```bash
.venv\Scripts\activate
```

## 5. Install Dependencies

```bash
pip install -r DAY9/requirements.txt
```

## 6. Configure Environment Variables

Create a `.env` file using the `.env.example` template.

Example:

```env
GROQ_API_KEY=your_groq_api_key
```

Configure any additional credentials required by the integrations enabled in your implementation.

## 7. Run the Application

```bash
cd DAY9
python bot.py
```

---

# 📂 Repository Structure

```text
24P31A0521_DriveReady_OPC_2026-main/
│
├── DAY1/
│   ├── .env.example
│   ├── README.md
│   └── agenticAI_Day1.ipynb
│
├── DAY2/
│   ├── README.md
│   └── agenticAI_Day2.ipynb
│
├── DAY3/
│   ├── README.md
│   ├── task.ipynb
│   ├── tests.csv
│   └── brightpage_tests.csv
│
├── DAY4/
│   ├── README.md
│   ├── task.ipynb
│   ├── sweet_crumbs_orders.csv
│   └── brightpage_orders.csv
│
├── DAY5/
│   ├── README.md
│   ├── task.ipynb
│   ├── story_rag.pdf
│   ├── tests.csv
│   └── brightpage_orders.csv
│
├── DAY6/
│   ├── README.md
│   ├── task.ipynb
│   ├── brightpage_router_graph.png
│   ├── brightpage_extended_graph.png
│   └── brightpage_orders.csv
│
├── DAY7/
│   ├── README.md
│   ├── app.py
│   ├── graph.py
│   ├── tools.py
│   ├── requirements.txt
│   └── tests/
│       └── test.csv
│
├── DAY8/
│   ├── README.md
│   ├── agents.py
│   ├── app.py
│   ├── team.py
│   ├── tools.py
│   └── requirements.txt
│
├── DAY9/
│   ├── .env.example
│   ├── .gitignore
│   ├── README.md
│   ├── agents.py
│   ├── bot.py
│   ├── requirements.txt
│   ├── team.py
│   └── tools.py
│
├── .env.example
├── .gitignore
└── README.md
```

---

# 🎯 Learning Outcomes

Through this nine-day development journey, I gained practical experience in:

1. Python programming and application development.
2. LLM integration using Groq and Google Gemini.
3. Prompt engineering and guardrail implementation.
4. LangChain and LCEL chain development.
5. Structured outputs and Pydantic validation.
6. Tool calling and external function integration.
7. Conversation memory and workflow state management.
8. ChromaDB, embeddings and RAG.
9. LangGraph StateGraph and conditional routing.
10. Multi-agent and supervisor architecture.
11. Human-in-the-loop approval workflows.
12. Google Sheets integration and data persistence.
13. Customer order validation and confirmation.
14. Exception handling and application reliability.
15. Environment configuration and API security.
16. Git, GitHub and repository management.

---

# 🚀 Future Enhancements

- 📱 Telegram chatbot integration.
- 🌐 Web-based bakery ordering interface.
- 💳 Online payment integration.
- 📈 Advanced bakery sales analytics.
- 📧 Automated email order receipts.
- 📦 Improved inventory management.
- 📅 Automated order reminders.
- 🧠 Advanced persistent customer memory.
- 🧪 Automated unit and integration testing.
- 📊 Owner dashboard for order monitoring.

---

# 👨‍💻 Developer and Repository

**Project:** Sweet Crumbs – Agentic AI Bakery Assistant

**Repository Name:** `24P31A0521_DriveReady_OPC_2026`

**GitHub:** [24P31A0521_DriveReady_OPC_2026](https://github.com/SAIPAVANTEJA626/24P31A0521_DriveReady_OPC_2026-main)

**Development:** Nine-Day Agentic AI Workshop and Implementation Journey.

---

⭐ This repository demonstrates the progression from basic LLM applications to structured, tool-enabled and multi-agent AI systems.

**From prompts to agents, from agents to workflows, and from workflows to real-world AI applications.**

© 2026 – Sweet Crumbs Agentic AI Bakery Assistant
