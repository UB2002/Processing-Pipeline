# Medical Claim Processing AI Agent

A sophisticated multi-agent backend system built with **FastAPI**, **LangGraph**, and **Google Gemini** for automated medical claim document processing. This system performs end-to-end OCR, page-level classification, and structured data extraction from complex medical claim PDFs.

## 🚀 Overview

This application automates the tedious process of extracting data from medical claim documents. It uses a graph-based multi-agent architecture to:
1.  **OCR & Splitting**: Extract raw text from multi-page PDFs using Gemini's native PDF understanding.
2.  **Intelligent Segregation**: Classify each page into categories like Identity Documents, Discharge Summaries, and Itemized Bills.
3.  **Parallel Extraction**: Run specialized agents in parallel to extract structured JSON data from each category.
4.  **Aggregation**: Combine all findings into a single, comprehensive response.

## 🛠️ Tech Stack

-   **Web Framework**: [FastAPI](https://fastapi.tiangolo.com/)
-   **Agent Orchestration**: [LangGraph](https://langchain-ai.github.io/langgraph/)
-   **LLM Provider**: [Google Gemini](https://ai.google.dev/) (Gemini 2.0 Flash & Gemini Flash-lite)
-   **AI Framework**: [LangChain](https://www.langchain.com/)
-   **OCR**: Gemini-native PDF processing

## 📁 Project Structure

```text
backend_assignment/
├── app/
│   ├── agents/            # Specialized AI agents
│   │   ├── segregator.py  # Categorizes pages
│   │   ├── id_agent.py    # Extracts ID info
│   │   ├── discharge.py   # Extracts discharge data
│   │   ├── bill_agent.py  # Extracts billing items
│   │   └── llm.py         # LLM configuration
│   ├── utils/             # Helper functions
│   │   ├── pdf_utils.py   # Gemini OCR & page logic
│   │   └── clean.py       # JSON cleaning utilities
│   ├── graph.py           # LangGraph workflow definition
│   ├── config.py          # Environment & config management
│   └── main.py            # FastAPI entry point
├── .env                   # Configuration secrets
└── requirements.txt       # Project dependencies
```

## ⚙️ Setup & Installation

### 1. Clone the repository
```bash
git clone <repository-url>
cd backend_assignment
```

### 2. Set up Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install fastapi uvicorn langgraph langchain-google-genai google-genai python-dotenv
```

### 4. Configure Environment Variables
Create a `.env` file in the root directory:
```env
GOOGLE_API_KEY=your_gemini_api_key_here
```

## 🚦 Running the Application

Start the FastAPI server:
```bash
uvicorn app.main:app --reload
```
The server will be available at `http://127.0.0.1:8000`.

## 📡 API Endpoints

### Process Claim
-   **URL**: `/api/process`
-   **Method**: `POST`
-   **Payload**: `multipart/form-data`
    -   `claim_id`: String
    -   `file`: PDF File
-   **Response**: Structured JSON containing extracted ID, Discharge, and Bill data.

## 🧠 Workflow Logic

```mermaid
graph TD
    A[Upload PDF] --> B(Gemini OCR)
    B --> C{Segregator Agent}
    C -->|ID Pages| D[ID Agent]
    C -->|Discharge Pages| E[Discharge Agent]
    C -->|Bill Pages| F[Bill Agent]
    D --> G(Aggregator)
    E --> G
    F --> G
    G --> H[Final JSON Output]
```

## ✨ Key Features

-   **Gemini-Native OCR**: High-accuracy text extraction that preserves document structure.
-   **Parallel Processing**: Agents for ID, Discharge, and Billing run concurrently for maximum performance.
-   **Robust Error Handling**: Gracefully handles scanned images, missing pages, and LLM rate limits.
-   **Clean JSON Output**: Automatically cleans and validates LLM outputs for reliable downstream use.
