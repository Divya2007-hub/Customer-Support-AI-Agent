# 🤖 Customer Support AI Agent (ADK 2.0 + Agents CLI)

A modular AI-powered **customer support agent** built using **Google ADK 2.0** and **Agents CLI**, demonstrating graph-based workflows, LLM routing, and scalable agent design.

---

## 🚀 Overview

This project implements a **routing-based AI agent system** that classifies user queries and directs them to appropriate responses:

* 📦 Shipping-related queries → handled by a support agent
* 💬 Unrelated queries → handled by a polite fallback response

The system is built using **graph workflows (nodes + edges)** and supports extensible agent design using ADK 2.0.

---

## 🧠 Features

* 🔀 Intelligent query classification using LLM
* 🧩 Workflow-based agent architecture (graph model)
* ⚡ Fast routing between specialized nodes
* 🧾 Structured output using Pydantic models
* 🧪 Built-in linting and validation using `agents-cli`
* 🔄 Hot-reload support via playground testing

---

## 🏗️ Architecture

```
User Query
   ↓
Classifier Agent (LLM)
   ↓
Route Query Node
   ↓
 ┌───────────────┬────────────────┐
 │ shipping      │ unrelated      │
 ↓               ↓
FAQ Agent     Decline Response
```

---

## 📁 Project Structure

```
customer-support-agent/
│
├── app/
│   └── agent.py          # Main workflow + agents
│
├── requirements.txt      # Dependencies
├── start.bat             # One-click launcher (Windows)
└── README.md
```

---

## ⚙️ Setup Instructions

### 1. Clone or open project

```bash
cd customer-support-agent
```

---

### 2. Create virtual environment (optional but recommended)

```bash
python -m venv .venv
.venv\Scripts\activate
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Run the agent

#### Option A — CLI run

```bash
agents-cli run
```

#### Option B — Playground (recommended)

```bash
agents-cli playground
```

#### Option C — Python fallback

```bash
python app/agent.py
```

---

## 🧪 Code Quality Checks

Run linting:

```bash
agents-cli lint
```

Expected:

```
ruff: passed
codespell: passed
```

---

## 🖱️ One-Click Run (Windows)

Double-click:

```
start.bat
```

This will:

* Activate environment (if available)
* Launch the agent automatically

---

## 🧠 Key Concepts Learned

* ADK 2.0 graph-based workflows (agents, nodes, edges)
* LLM-based classification and routing
* Structured outputs using Pydantic
* Agent modularization using workflow design
* Separation of concerns in AI agent systems

---

## 🔭 Future Improvements

* Add more intent categories (refunds, tracking, complaints)
* Integrate real-time shipping API
* Add memory + conversation history
* Deploy using Cloud Run / Agent Runtime
* Add evaluation pipeline using `agents-cli eval`

---

## 📦 Tech Stack

* Python 🐍
* Google ADK 2.0
* Agents CLI
* Gemini LLM
* Pydantic

---

## 📌 Author

Built as part of Google GenAI Agents learning program.

---

## ⭐ Status

```
✔ Workflow-based routing
✔ LLM classification
✔ Local execution ready
✔ Lint clean (ruff + codespell)
⚠ Type-checking requires ADK stub alignment
```

---