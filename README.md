# 🤖 Multi-Agent RAG with Search Fallback

A sophisticated Retrieval-Augmented Generation (RAG) system built with **LangGraph**, **LangChain**, and **Groq**. This project implements a multi-agent workflow that intelligently routes queries between a local knowledge base and the web (DuckDuckGo Search) to ensure high-quality and up-to-date answers.

---

## 🚀 Overview

This application manages complex information retrieval tasks by:
1.  **Refining** the user query for better semantic matching.
2.  **Searching** a local PDF-based knowledge base.
3.  **Evaluating** the sufficiency of the local information.
4.  **Falling back** to real-time web search if the knowledge base lacks the answer.

## 🏗️ Architecture

The system uses a directed graph (LangGraph) to manage the state and transitions between different nodes (agents):

```mermaid
graph TD
    START((Start)) --> Ingest[Query Optimization]
    Ingest --> Refine[Local Retrieval]
    Refine --> Decider{Context Sufficient?}
    Decider -- No --> Retrieve[Web Search]
    Decider -- Yes --> END((End))
    Retrieve --> END
```

### Key Components:
-   **LangGraph**: Orchestrates the workflow and state management.
-   **Groq (LLM)**: Powers query refinement and answer generation using the `moonshotai/kimi-k2-instruct-0905` model.
-   **ChromaDB**: Acts as the vector database for local document storage.
-   **HuggingFace Embeddings**: `all-MiniLM-L6-v2` for generating vector representations.
-   **DuckDuckGo Search**: Provides real-time information as a fallback.

---

## 🛠️ Setup & Installation

### 1. Prerequisites
-   Python 3.10+
-   A Groq API Key

### 2. Clone and Initialize
```bash
# Install dependencies
pip install -r requirements.txt
```

### 3. Environment Variables
Create a `.env` file in the root directory:
```env
GROQ_API_KEY=your_groq_api_key_here
```

### 4. Prepare Data
Place your PDF files in the `data/` folder. The system will automatically process and index them into `chroma_db/`.

---

## 💻 Usage

### Choice 1: Streamlit UI (Recommended)
Run the interactive web interface:
```bash
streamlit run final.py
```

### Choice 2: CLI Basic Pipeline
Run the core graph logic in the terminal:
```bash
python graph.py
```

### Choice 3: Human-in-the-loop Variant
To test the version with human feedback capability:
```bash
python graph_h.py
```

### Project Structure
-   `app.py`: Handles document loading, splitting, and vector store initialization.
-   `agents.py`: Contains individual node implementations (retrieval, search, optimization).
-   `graph.py`: Defines the primary LangGraph workflow.
-   `graph_h.py`: An extended graph with human-in-the-loop feedback mechanisms.
-   `final.py`: Streamlit application for a user-friendly interface.
-   `data/`: Directory for input PDF documents.
-   `chroma_db/`: Persistent storage for vectorized documents.


---

## ✨ Features
-   **Query Rewriting**: Transforms vague user input into clear, searchable queries.
-   **Semantic Search**: Uses state-of-the-art embeddings for precise document retrieval.
-   **Intelligent Fallback**: Never says "I don't know" if the answer is on the web.
-   **Extensible Architecture**: Easily add more agents or tools to the graph.

---

*Developed with ❤️ using LangChain & Groq.*
