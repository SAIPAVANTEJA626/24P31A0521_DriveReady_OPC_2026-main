# 🤖 Sweet Crumbs – Agentic AI Bakery Assistant

An AI-powered bakery ordering assistant developed using Python, Large Language Models and Multi-Agent AI architecture. The system automates customer interactions, understands bakery requirements, collects order details, validates information, calculates order totals based on bakery quotes, manages customer confirmations and integrates with external services for order persistence and notifications.

This project is the result of a nine-day Agentic AI development journey, progressing from basic LLM integration to structured multi-agent workflows and a production-oriented order-processing application.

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

The application uses AI agents and structured workflows to manage customer conversations, collect order information, validate required details and coordinate order processing.

---

# ✨ Key Features

### 🤖 AI-Powered Chatbot
- Understands natural language customer messages.
- Generates contextual responses using an LLM.
- Handles multi-turn customer conversations.
- Guides customers through the ordering process.

### 🧠 Multi-Agent Architecture
- Uses specialized agents for different responsibilities.
- Coordinates agent execution through a team workflow.
- Separates customer interaction, business operations and order processing.

### 🍰 Bakery Product Assistance
- Handles bakery-related enquiries.
- Understands customer product requirements.
- Uses bakery-specific context and available tools.

### 🛒 Order Collection
- Collects customer name and contact details.
- Collects product and order information.
- Records preferred date and time.
- Supports pickup and delivery workflows.

### 🔍 Order Validation
- Checks required order information.
- Identifies missing or blank fields.
- Rejects ambiguous pickup or delivery choices.
- Validates order information before generating a save payload.
- Prevents incomplete orders from proceeding.

### 💰 Order Price Validation
- Requires a numeric amount explicitly associated with a bakery quote.
- Prevents unsupported or ambiguous amounts from being treated as confirmed prices.

### ✅ Customer Confirmation
- Generates an order summary.
- Requires explicit `YES` or `CONFIRM` before saving.
- Prevents unapproved orders from being recorded.

### 📊 Google Sheets Integration
- Integrates with Google Sheets for order persistence.
- Checks order-saving results.
- Handles previously recorded orders.
- Avoids falsely reporting successful saving when persistence cannot be verified.

### 🔔 Order Notifications
- Integrates order notification functionality.
- Handles notification exceptions.
- Separates order-saving status from notification status.

### 🔐 Security and Reliability
- Uses environment variables for API credentials.
- Protects sensitive configuration files.
- Implements validation and exception handling.
- Includes safeguards against incomplete and duplicate order processing.

---

# 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Groq API | Accessing LLMs for chatbot responses and agent reasoning |
| Llama Models | Language model integration through Groq |
| Google Gemini API | LLM experimentation during workshop development |
| LangChain | LLM application development and tool integration |
| LangChain Expression Language (LCEL) | Composing reusable LLM processing chains |
| LangGraph | Stateful workflows and multi-agent orchestration |
| Pydantic | Structured data schemas and validation |
| Prompt Engineering | Designing system instructions and chatbot behaviour |
| Tool Calling | Connecting AI agents with Python functions |
| CSV | Local data storage and evaluation datasets |
| Google Sheets | External order persistence |
| gspread | Python integration with Google Sheets |
| Google Authentication | Authentication for Google services |
| ChromaDB | Vector database experimentation and retrieval |
| Sentence Transformers | Text embedding generation |
| Retrieval-Augmented Generation (RAG) | Retrieving relevant information for AI responses |
| PyPDF | Extracting information from PDF documents |
| InMemorySaver | Maintaining LangGraph workflow state |
| Python-dotenv | Managing environment variables |
| Logging | Recording application activities and execution events |
| Jupyter Notebook | Interactive development and experimentation |
| VS Code | Code editing and application development |
| Git | Version control |
| GitHub | Repository hosting and project management |
| Linux / Kali Linux | Development and execution environment |
| Virtual Environment (venv) | Isolated Python dependency management |

*The technologies above cover the complete nine-day workshop and development journey. Some were used in earlier experiments and modules rather than the final Day 9 runtime.*

---

# 🏗️ Project Architecture

The application follows a modular multi-agent architecture.

### 1. Supervisor / Team Coordination
- Coordinates the agent workflow.
- Manages the routing of tasks.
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
- Ensures order execution is controlled.
- Prevents unapproved actions from proceeding.

### 5. Operations Agent
- Handles order-processing responsibilities.
- Coordinates order persistence.
- Supports business operations.

### 6. Bakery Tools and Integrations
- Connects agents with application functions.
- Handles order validation.
- Integrates external services.
- Supports order-saving and notification operations.

### Overall Order Workflow

```mermaid
flowchart TD
    A[Customer] --> B[AI Chatbot]
    B --> C[LLM - Groq]
    C --> D[Agent Team]
    D --> E[Sales and Support]
    E --> F[Collect Order Details]
    F --> G[Validate Required Information]
    G --> H{Complete Order?}
    H -->|No| I[Ask Follow-up Questions]
    I --> F
    H -->|Yes| J[Generate Order Summary]
    J --> K[Customer Confirmation]
    K --> L{YES / CONFIRM?}
    L -->|No| M[Do Not Save]
    L -->|Yes| N[Order Persistence]
    N --> O[Google Sheets]
    N --> P[Order Notification]
```

*Conceptual representation of the customer order-processing workflow.*

---

# 📚 Complete Development Journey – DAY 1 to DAY 9

This repository documents the progressive development of Agentic AI applications through nine stages.

## DAY 1 – LLM Fundamentals and Prompt Guardrails

**Technologies:** Python, Groq API, Prompt Engineering.

- Learned Large Language Model fundamentals.
- Connected Python with Groq API.
- Configured API authentication.
- Created the initial bakery chatbot.
- Designed system and user prompts.
- Implemented prompt guardrails.
- Explored LLM response generation.

**Outcome:** Built the foundation of an AI-powered bakery assistant.

## DAY 2 – Prompting, Memory and Agent Architecture

**Technologies:** Python, LangChain, Prompt Templates, Conversation Memory.

- Explored advanced prompt engineering.
- Created reusable prompt templates.
- Implemented conversation context.
- Explored memory management.
- Organized chatbot responsibilities.
- Developed structured agent architecture.

**Outcome:** Improved conversational consistency and application organization.

## DAY 3 – LCEL Chains and Evaluation

**Technologies:** LangChain, LCEL, Groq, Google Gemini, CSV.

- Explored LangChain Expression Language.
- Created composable LLM chains.
- Connected prompts, models and output components.
- Experimented with Google Gemini integration.
- Developed CSV evaluation datasets.
- Tested chatbot responses.
- Explored systematic evaluation and regression testing.

**Outcome:** Developed reusable LLM pipelines and response evaluation methods.

## DAY 4 – Tool Calling and Structured Outputs

**Technologies:** LangChain, Python, Pydantic, Google Sheets, CSV, Logging.

- Implemented Python functions as tools.
- Explored LangChain `@tool`.
- Created structured output schemas.
- Used Pydantic for data validation.
- Connected AI agents with external functions.
- Explored Google Sheets integration.
- Implemented execution logging and traces.

**Outcome:** Enabled AI agents to interact with external functions and structured information.

## DAY 5 – Memory, ChromaDB and RAG

**Technologies:** LangGraph, ChromaDB, Sentence Transformers, PyPDF.

- Explored conversation thread memory.
- Implemented LangGraph InMemorySaver.
- Generated text embeddings.
- Explored ChromaDB vector storage.
- Implemented semantic retrieval concepts.
- Extracted PDF content using PyPDF.
- Explored Retrieval-Augmented Generation.
- Tested retrieval using evaluation datasets.

**Outcome:** Learned how AI assistants can retrieve information from documents and vector databases.

## DAY 6 – LangGraph and Workflow Routing

**Technologies:** LangGraph, StateGraph, Python, Conditional Routing.

- Created graph-based workflows.
- Defined shared application state.
- Implemented StateGraph.
- Created specialist agent nodes.
- Implemented intent classification.
- Added conditional routing.
- Connected workflow nodes.
- Explored post-order review.

**Outcome:** Developed structured workflows for handling different customer requirements.

## DAY 7 – Human-in-the-Loop Approval

**Technologies:** LangGraph, Groq, Python, Pydantic, CSV.

- Developed structured order extraction.
- Implemented order validation.
- Explored LangGraph interrupts.
- Implemented human approval.
- Used thread IDs and workflow checkpointing.
- Added workflow interruption and resumption.
- Created owner approval functionality.
- Implemented approval-gated order persistence.

**Outcome:** Developed a controlled order-processing workflow requiring human authorization.

## DAY 8 – Multi-Agent AI Workforce

**Technologies:** Python, LangGraph, Groq, Multi-Agent Architecture.

- Developed an AI workforce with a supervisor.
- Created specialist agents.
- Implemented Sales, Marketing, Approval and Operations responsibilities.
- Designed shared agent state.
- Implemented supervisor routing.
- Connected agents with bakery tools.
- Integrated order-processing functionality.
- Developed modular application components.

**Outcome:** Built a coordinated multi-agent system with supervisor-based task management.

## DAY 9 – Reliable Bakery Ordering Application

**Technologies:** Python, Groq API, LangChain, LangGraph, Google Sheets, gspread, Pydantic, python-dotenv.

- Organized the application into separate modules.
- Developed the customer-facing chatbot.
- Integrated Groq for LLM access.
- Implemented agent responsibilities.
- Developed customer order collection.
- Added pickup and delivery selection.
- Implemented required-field validation.
- Added checks for ambiguous or invalid customer responses.
- Required explicitly quoted numeric order totals.
- Implemented order summary generation.
- Added explicit customer confirmation using `YES` or `CONFIRM`.
- Prevented incomplete and unapproved orders from being saved.
- Integrated Google Sheets for order persistence.
- Added checks for duplicate and previously recorded orders.
- Implemented order notification functionality.
- Added exception handling for saving and notification failures.
- Tested the chatbot using real conversational scenarios.

**Outcome:** Developed a bakery ordering assistant with structured order collection, validation, customer confirmation, external persistence and notification handling.

---

# 📂 Project Structure

```text
24B11CS275_DriveReady_OPC_2026/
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

# ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/harsha-medapati/24B11CS275_DriveReady_OPC_2026.git
```

### 2. Navigate to the Project Folder

```bash
cd 24B11CS275_DriveReady_OPC_2026
```

### 3. Create a Virtual Environment

```bash
python3 -m venv .venv
```

### 4. Activate the Virtual Environment

Linux / Kali Linux:

```bash
source .venv/bin/activate
```

Windows:

```bash
.venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r DAY9/requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file using the `.env.example` template.

Example:

```env
GROQ_API_KEY=your_groq_api_key
```

Configure any additional credentials required by the integrations enabled in your implementation.

### 7. Run the Application

```bash
cd DAY9
python bot.py
```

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

*Illustrative conversation based on the bakery ordering workflow.*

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
16. Git, GitHub and project version control.

---

# 👨‍💻 Developer

**Project:** Sweet Crumbs – Agentic AI Bakery Assistant

**Repository:** [24P31A0521_DriveReady_OPC_2026](https://github.com/harsha-medapati/24B11CS275_DriveReady_OPC_2026)

**Development:** Nine-day Agentic AI Workshop and Implementation Journey

---

⭐ This repository demonstrates the progression from basic LLM applications to structured, tool-enabled and multi-agent AI systems.

**From prompts to agents, from agents to workflows, and from workflows to real-world AI applications.**

© 2026 Sweet Crumbs – Agentic AI Bakery Assistant
