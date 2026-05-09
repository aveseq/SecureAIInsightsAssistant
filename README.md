# Secure AI Insights Assistant

## Project Overview

Secure AI Insights Assistant is a locally running AI-powered analytics platform designed to answer business-related questions using multiple private data sources.

The project combines:
- Structured business data from CSV files and SQLite
- Unstructured information from internal PDF reports
- Local AI reasoning using Ollama and Mistral

The goal of the project is to simulate how an internal entertainment company could use AI securely to generate insights without exposing raw data directly to the model.

This project was built completely using local and free tools without relying on OpenAI or any paid APIs.

---

# Key Features

## Backend
- FastAPI backend server
- SQLite database integration
- CSV data ingestion pipeline
- PDF content retrieval
- AI orchestration layer
- REST APIs for frontend communication
- Multi-source business insights generation

## Frontend
- React-based chat interface
- Clean and responsive UI
- AI response display
- Backend API integration

## AI Layer
- Local LLM inference using Ollama
- Mistral model integration
- Tool-based retrieval system
- Context-aware business reasoning

---

# Technologies Used

| Component | Technology |
|---|---|
| Frontend | React + Vite |
| Backend | FastAPI |
| Database | SQLite |
| AI Model | Ollama |
| LLM | Mistral |
| PDF Parsing | PyPDF |
| Data Processing | Pandas |
| HTTP Requests | Axios |

---

# How the System Works

The overall workflow is designed around a secure tool-based architecture.

When a user asks a question from the frontend:

1. The question is sent to the FastAPI backend.
2. The backend orchestrator processes the query.
3. Structured data is fetched from SQLite.
4. Relevant information is retrieved from PDF documents.
5. Both results are combined into a single prompt.
6. The prompt is sent to the local Mistral model running through Ollama.
7. The AI generates business insights.
8. The response is returned to the frontend and displayed to the user.

The AI model never gets unrestricted access to raw files or databases directly.

# Datasets Used

The project uses randomly generated entertainment business datasets.

## Structured Data

### movies.csv
Contains movie information such as:
- title
- genre
- release year
- ratings

### viewers.csv
Contains:
- viewer demographics
- city information
- subscription type

### watch_activity.csv
Tracks:
- viewing duration
- watch completion
- engagement activity

### reviews.csv
Contains:
- user reviews
- sentiment labels

### marketing_spend.csv
Contains:
- marketing budget details
- campaign spending

### regional_performance.csv
Contains:
- city-wise engagement metrics

---

# PDF Reports

The system also retrieves information from internal-style PDF reports.

These include:
- quarterly_report.pdf
- campaign_summary.pdf
- audience_behavior.pdf
- content_roadmap.pdf
- policy_guidelines.pdf

These reports simulate internal company documents and strategic reports.

---

# Backend Setup

## Step 1: Go to backend folder

```bash
cd backend
```

---

## Step 2: Create virtual environment

### Windows

```bash
python -m venv venv
```

Activate it:

```bash
.\venv\Scripts\activate
```

---

## Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

---

## Step 4: Generate CSV datasets

```bash
python generate_data.py
```

---

## Step 5: Load data into SQLite

```bash
python db_loader.py
```

This creates:

```text
movies.db
```

---

## Step 6: Install Ollama

Download and install Ollama from:

https://ollama.com

---

## Step 7: Pull the Mistral model

```bash
ollama pull mistral
```

---

## Step 8: Start backend server

```bash
uvicorn app.main:app --reload
```

Backend runs at:

```text
http://127.0.0.1:8000
```

Swagger API docs:

```text
http://127.0.0.1:8000/docs
```

---

# Frontend Setup

## Step 1: Go to frontend folder

```bash
cd frontend
```

---

## Step 2: Install frontend dependencies

```bash
npm install
```

---

## Step 3: Run frontend

```bash
npm run dev
```

Frontend runs at:

```text
http://localhost:5173
```

---

# API Endpoints

## GET /

Basic health check endpoint.

### Response

```json
{
  "message": "Backend Running"
}
```

---

## POST /chat

Main AI query endpoint.

### Request

```json
{
  "question": "Why is Stellar Run trending?"
}
```

### Response

```json
{
  "response": "AI generated business insights..."
}
```

---

# Example Questions

Some example business questions supported by the system:

- Which movies performed best in 2025?
- Why is Stellar Run trending recently?
- Compare Dark Orbit vs Last Kingdom.
- Which city had the strongest engagement?
- Why is comedy underperforming?
- What recommendations should leadership consider?

---

# Security Approach

One of the major goals of this project was to follow a safer AI architecture design.

Instead of giving the AI unrestricted access to all company data:
- database access is handled through backend functions
- PDF retrieval is controlled
- the orchestration layer decides what information is sent to the model

This helps simulate how internal enterprise AI systems can be designed more securely.

The entire system also runs locally using Ollama, which avoids sending sensitive data to external APIs.

---

# Design Decisions

## Why SQLite?

SQLite was chosen because it is lightweight, easy to set up, and perfect for local prototype development.

## Why Ollama?

Ollama allows local LLM inference without requiring paid APIs or internet-based AI providers.

## Why FastAPI?

FastAPI provides clean API development with minimal setup and excellent developer experience.

## Why a Tool-Based Architecture?

This structure helps separate:
- data retrieval
- orchestration
- AI reasoning

which makes the system easier to secure and maintain.

---

# Challenges Faced

During development, there were several compatibility issues related to:
- LangChain versions
- vector embedding libraries
- Torch DLL errors on Windows

To make the project more stable and easier to run locally, a lightweight PDF retrieval system was implemented instead of using heavy vector embedding pipelines.

This improved:
- setup reliability
- Windows compatibility
- local performance

---

# Future Improvements

Some improvements that can be added in future versions:

- JWT authentication
- Role-based access control
- Better PDF semantic retrieval
- Streaming AI responses
- Dashboard analytics
- Docker deployment
- Query history tracking
- Better frontend UI
- Real-time charts and insights
- Production-grade logging

---

# Screenshots

Add screenshots here:
- frontend UI
- Swagger documentation
- AI responses
- architecture diagram

---

# Author

Abhishek Kumar

---

# License

This project was built for educational and assessment purposes.