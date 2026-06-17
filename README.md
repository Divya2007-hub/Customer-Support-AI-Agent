# 🤖 Customer Support AI Agent (ADK 2.0 + Agents CLI)

A lightweight AI-powered **customer support agent** built using **Google ADK 2.0** and **Agents CLI**, demonstrating workflow-based routing and LLM-driven classification.

---

## 🚀 Overview

This project implements a simple but scalable **AI agent workflow** that:

* Classifies user queries using an LLM
* Routes them based on intent
* Responds with appropriate customer support messages

It is built using **graph-based agent architecture (nodes + edges)** for modular and extensible design.

---

## 🧠 Key Features

* 🧩 LLM-based query classification
* 🔀 Intent-based routing (shipping vs unrelated queries)
* ⚡ Workflow-driven architecture (ADK 2.0)
* 🧾 Structured output using Pydantic models
* 🧪 Local testing with Agents CLI playground

---

## 🏗️ Architecture

```
User Query
   ↓
Classifier Agent (LLM)
   ↓
Routing Node
   ↓
 ┌────────────────────┐
 │ shipping           │ → Shipping Support Agent
 │ unrelated          │ → Polite Fallback Response
 └────────────────────┘
```

---

## 📁 Project Structure

```
customer-support-agent/
├── app/
│   └── agent.py        # Main agent workflow
│
├── tests/              # Unit & integration tests
├── pyproject.toml      # Dependencies
└── README.md
```

---

## ⚙️ Setup

### 1. Install dependencies

```
agents-cli install
```

### 2. Run the agent locally

```
agents-cli playground
```

### 3. Run lint checks (optional)

```
agents-cli lint
```

---

## 🧪 How it Works

1. User sends a message
2. LLM classifies intent (shipping / unrelated)
3. Workflow routes the request
4. Appropriate response is generated

---

## 🧠 What I Learned

* Building modular AI agents using ADK 2.0
* Designing graph-based workflows for LLM systems
* Using LLMs for intent classification
* Structuring scalable agent pipelines
* Testing agents locally with CLI tools

---

## 🔭 Future Improvements

* Add more intents (refunds, tracking, complaints)
* Integrate real shipping APIs
* Add memory / conversation history
* Deploy to cloud (optional future step)

---

## 📌 Tech Stack

* Python 🐍
* Google ADK 2.0
* Agents CLI
* Gemini LLM
* Pydantic

---

## ⭐ Status

* ✔ Working local agent
* ✔ Intent classification + routing
* ✔ Clean modular workflow
* ⚠ Cloud deployment not included (by design)

---

## 👤 Author

Built as part of a Google GenAI Agents learning journey.

---

# 💡 Why this version is better

✔ No heavy CLI noise
✔ No deployment confusion
✔ Clear architecture explanation
✔ Recruiter-friendly
✔ Focuses on *what you built*, not tooling complexity

---

