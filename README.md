# 🤖 RAG-Based Company Knowledge Chatbot

A Full-Stack AI Chatbot that allows users to chat with their own PDF/TXT documents.  
Built using **FastAPI**, **React**, **Google Gemini (LLM)**, and **ChromaDB**.

---

## 🚀 Features

- **Document Ingestion:** Upload PDF, DOCX, or TXT files via an Admin Panel.
- **RAG Pipeline:** Automatically cleans, chunks, embeds, and indexes documents.
- **Vector Search:** Uses ChromaDB to find the most relevant context for every query.
- **AI-Powered Answers:** Generates accurate responses using Google's **Gemini 2.5 Flash**.
- **Source Citations:** The bot tells you exactly which document the answer came from.
- **Interactive UI:** A floating chat widget built with React.

---

## 🛠️ Tech Stack

### **Backend**
- **Python 3.10+**
- **FastAPI** (API Framework)
- **Google Gemini API** (LLM)
- **Sentence-Transformers** (Embeddings)
- **ChromaDB** (Vector Store)
- **PyPDF & Python-Docx** (File Parsing)

### **Frontend**
- **React.js** (Vite/CRA)
- **Axios** (API Requests)
- **CSS Modules** (Styling)

---

## 📂 Project Structure & File Responsibilities

### 🟢 Backend (`/backend`)

| File / Folder | Description |
| :--- | :--- |
| **`app/main.py`** | Application entry point. Initializes FastAPI and CORS. |
| **`app/core/config.py`** | Central configuration. Loads API keys and creates data folders. |
| **`app/core/prompt.py`** | Stores the System Prompt to prevent hallucinations. |
| **`app/api/chat.py`** | Endpoint that receives user questions and returns answers. |
| **`app/api/admin.py`** | Endpoint to handle document uploads and deletion. |
| **`app/ingestion/loader.py`** | Reads raw text from PDF, DOCX, and TXT files. |
| **`app/ingestion/chunker.py`** | Splits long text into smaller, overlapping chunks. |
| **`app/ingestion/embedder.py`** | Converts text chunks into vector embeddings. |
| **`app/ingestion/indexer.py`** | Saves vectors into ChromaDB for searching. |
| **`app/ingestion/manager.py`** | Orchestrator that runs the whole upload -> index process. |
| **`app/llm/gemini.py`** | Connects to Google Gemini API (Model: `gemini-2.5-flash`). |
| **`app/retrieval/retriever.py`** | Performs semantic search to find relevant context. |
| **`requirements.txt`** | List of Python dependencies. |

### 🔵 Frontend (`/frontend`)

| File / Folder | Description |
| :--- | :--- |
| **`src/App.jsx`** | Main React component handling routing between Home and Admin. |
| **`src/services/api.js`** | Centralized Axios calls to the Backend API. |
| **`src/hooks/useChat.js`** | Custom hook managing chat state, loading, and messages. |
| **`src/components/ChatWidget/`** | Contains the floating chat UI (`ChatWindow`, `Input`, `Messages`). |
| **`src/components/Admin/`** | UI for uploading docs (`UploadDocs.jsx`) and listing files (`DocumentList.jsx`). |
| **`src/pages/admin.jsx`** | The Admin Dashboard page. |

---

## ⚡ Installation & Setup Guide

### 1️⃣ Backend Setup

1.  **Navigate to the backend folder:**
    ```bash
    cd backend
    ```

2.  **Create a Virtual Environment:**
    ```bash
    python -m venv venv
    # Windows:
    venv\Scripts\activate
    # Mac/Linux:
    source venv/bin/activate
    ```

3.  **Install Dependencies:**
    *Note: If you are on Windows, use this command to avoid build errors:*
    ```bash
    pip install -r requirements.txt --prefer-binary --only-binary=:all:
    ```

4.  **Set up Environment Variables:**
    Create a file named `.env` inside `backend/` and add your key:
    ```ini
    GOOGLE_API_KEY="your_gemini_api_key_here"
    ```

5.  **Run the Server:**
    ```bash
    uvicorn app.main:app --reload
    ```
    *Server will start at `http://localhost:8000`*

### 2️⃣ Frontend Setup

1.  **Open a new terminal and navigate to frontend:**
    ```bash
    cd frontend
    ```

2.  **Install Node Modules:**
    ```bash
    npm install
    ```

3.  **Start the React App:**
    ```bash
    npm start
    ```
    *App will open at `http://localhost:3000`*

---

## 📖 How to Use

1.  **Upload Knowledge:**
    *   Go to `http://localhost:3000/admin`
    *   Upload your company documents (PDF/TXT).
    *   Wait for the "Upload Successful" message.

2.  **Chat:**
    *   Go to `http://localhost:3000/`
    *   Click the **Chat Bubble 💬** in the bottom right.
    *   Ask a question based on the documents you uploaded.

---

## 🔧 Troubleshooting Common Issues

**1. `metadata-generation-failed` during pip install:**
This happens on Windows if C++ compilers are missing.
*   **Fix:** Run `pip install -r requirements.txt --prefer-binary --only-binary=:all:`

**2. `404 Model Not Found` (Gemini):**
Google updates model names frequently.
*   **Fix:** Check `backend/app/llm/gemini.py` and ensure the model name matches what your API key supports (e.g., `gemini-2.5-flash` or `gemini-1.5-flash`).

**3. "Uvicorn not recognized":**
*   **Fix:** Ensure you activated your virtual environment (`venv`) before running the command.

---

## 🛡️ License
This project is for educational purposes.