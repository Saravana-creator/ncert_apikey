# NCERT Doubt Solver: Project Workflow & Documentation

This document explains the entire workflow of the NCERT Doubt Solver AI system, including folder structure, data ingestion, question-answering logic, and model details.

---

## 1. Folder Structure Overview

The project is organized to separate processing logic, storage, and the API layer.

```text
d:/ncert_initial_apikey/ncert_initial/backend/ai_model_training/
├── main.py              # Main API entry point (FastAPI)
├── ingest.py            # Orchestrates file processing and storage
├── ocr.py               # Extracts text from PDFs and Images (PaddleOCR)
├── rag.py               # Handles Vector Storage and Semantic Retrieval
├── llm.py               # Connects to Gemini for Answer Generation
├── gemini.env           # Stores API Key and Environment Variables
├── requirements.txt     # Python dependencies
├── start_ai.bat         # Batch script to run the AI service
└── venv/                # Virtual environment for the project
```

---

## 2. Project Workflow

The system operates in two main phases: **Ingestion** and **Querying**.

### A. Data Ingestion (How to provide PDF/Image)
To provide a new book chapter or image to the AI, you use the `/ingest` endpoint.

1.  **Input**: You provide a local file path to the system.
2.  **Processing**:
    *   **PDFs**: The system attempts direct text extraction first.
    *   **Images/Scanned PDFs**: The system uses **PaddleOCR** (with Hindi & English support) to "read" the text from pixels.
3.  **Storage**: 
    *   Text is split into optimal chunks.
    *   Each chunk is converted into a mathematical vector (Embedding).
    *   These vectors are stored in the system's "memory" for later retrieval.

### B. Asking Questions (How to ask)
When a student asks a question via the `/ask` endpoint:

1.  **Retrieval**: The system converts the question into a vector and searches its "memory" for the top 5 most relevant text chunks from the NCERT books.
2.  **Reasoning**: The system combines the question with these chunks and sends them to the Gemini model.
3.  **Generation**: The AI follows a **Chain-of-Thought** process:
    *   **Step 1**: Extract direct evidence from the sources.
    *   **Step 2**: Formulate a classroom-ready answer.
4.  **Citations**: The system provides the source filename and page number for transparency.

---

## 3. Technology Stack & Models

- **LLM Model**: [Google Gemini](https://ai.google.dev/models/gemini) (Dynamically selects the latest Flash model available, e.g., `gemini-1.5-flash` or `gemini-2.0-flash`).
- **Embedding Model**: `text-embedding-004` (via Google Generative AI).
- **OCR Engine**: [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) (Specialized for high-accuracy Devanagari/Hindi and English text detection).
- **Vector Search**: Semantic similarity using cosine distance.
- **Backend Framework**: [FastAPI](https://fastapi.tiangolo.com/).

---

## 4. API Endpoints

### `POST /ingest`
**Request Body**:
```json
{
  "file_path": "C:/path/to/your/chapter.pdf"
}
```

### `POST /ask`
**Request Body**:
```json
{
  "question": "What is photosynthesis?"
}
```

---

## 5. Persistence
The system stores its learned "memory" in the local environment, allowing it to remember uploaded chapters even after a restart, provided the storage files (metadata and index) are preserved.
