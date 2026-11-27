# 🤖 Autonomous Research & Outreach Agent (LangGraph)

🔗 **Live Demo:** [https://7kzcbsigcv3mflin9f36pc.streamlit.app/](https://7kzcbsigcv3mflin9f36pc.streamlit.app/)  
📖 **Visual Walkthrough:** [View DEMO.md](DEMO.md)

## Overview
A multi-step **Agentic AI workflow** built with **LangGraph**, **Google Gemini**, and **FastAPI**. Given a target company and decision-maker role, the agent autonomously searches the web, synthesizes key business intelligence, runs a Pydantic self-reflection fact-check (looping back to gather deeper data if needed), logs runs to a relational database, and drafts a personalized B2B outreach email.

## Architecture
```mermaid
graph LR
    A[User Input: Company + Role] --> B[Research Node: DuckDuckGo Search]
    B --> C[Fact-Check Node: Pydantic Reflection]
    C -->|Insufficient Data| B
    C -->|Verified| D[Writer Node: Personalized Email]
    D --> E[(SQLite Database Log)]
    D --> F[Streamlit UI]
```

## Key Features
* **Stateful Graph Execution:** Built with LangGraph conditional edges and automated self-correction loops.
* **Live Tool Calling:** Uses DuckDuckGo Search tools to gather real-time company news and product updates.
* **Structured Quality Gate:** Uses Pydantic models to verify research depth before generating outreach copy.
* **Persistent Run History:** Logs every execution to a database with one-click history inspection in the UI.
* **Full-Stack & Containerized:** FastAPI REST backend, Streamlit UI, and Docker Compose orchestration.

## Quick Start (Docker)
1. Clone the repository and create your environment file:
   ```bash
   cp .env.example .env
   ```
2. Add your `GOOGLE_API_KEY` inside `.env`.
3. Run with Docker Compose:
   ```bash
   docker-compose up --build
   ```
4. Open `http://localhost:8501` for the UI and `http://localhost:8000/docs` for Swagger API docs.
