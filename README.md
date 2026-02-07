# Company RAG Chatbot

A **RAG (Retrieval-Augmented Generation)** chatbot that answers questions using your company documents. You upload PDF/DOCX files, and the app finds relevant chunks and uses Google Gemini to generate answers.

**Stack:** React (Vite) frontend + FastAPI (Python) backend + ChromaDB + sentence-transformers + Google Gemini.

---

## Table of Contents

1. [Prerequisites](#1-prerequisites)
2. [How to Run the Project](#2-how-to-run-the-project)
3. [Issues We Faced & How We Fixed Them](#3-issues-we-faced--how-we-fixed-them)
4. [Libraries & How They Work Together](#4-libraries--how-they-work-together)
5. [Key Concepts for Learning](#5-key-concepts-for-learning)
6. [Project Structure](#6-project-structure)
7. [Troubleshooting](#7-troubleshooting)

---

## 1. Prerequisites

Before running anything, you need:

| What | Why |
|------|-----|
| **Node.js** (e.g. v18+) | To run the frontend (React + Vite). Install from [nodejs.org](https://nodejs.org). |
| **Python 3.10+** | To run the backend (FastAPI, embeddings, Gemini). |
| **Google Gemini API key** | The LLM that generates answers. Get a free key at [Google AI Studio](https://aistudio.google.com/app/apikey). |

---

## 2. How to Run the Project

You must run **both** the backend and the frontend. Order does not matter, but the backend must be running when you use the chatbot.

### Step 1: Backend (API + RAG + Gemini)

1. Open a terminal and go to the backend folder:
   ```bash
   cd backend
   ```

2. Create and activate a virtual environment (first time only):
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
   On macOS/Linux use: `source venv/bin/activate`

3. Install dependencies (first time only):
   ```bash
   pip install -r requirements.txt
   ```

4. Add your Gemini API key in `backend/.env`:
   ```env
   GOOGLE_API_KEY=your_actual_key_here
   ```
   No quotes around the key. Get the key from [Google AI Studio](https://aistudio.google.com/app/apikey).

5. Start the backend server:
   ```bash
   uvicorn app.main:app --reload
   ```
   You should see something like: `Uvicorn running on http://127.0.0.1:8000`

**Important:** Run this from inside the `backend` folder so that `uvicorn` and `app` are found. If you use a venv, activate it first so `uvicorn` is available.

---

### Step 2: Frontend (React UI)

1. Open **another** terminal and go to the frontend folder:
   ```bash
   cd frontend
   ```

2. Install dependencies (first time only):
   ```bash
   npm install
   ```

3. Start the frontend dev server:
   ```bash
   npm run dev
   ```
   Or:
   ```bash
   npm start
   ```
   You should see something like: `Local: http://localhost:5173/`

4. Open **http://localhost:5173** in your browser. Upload documents from the admin area, then use the chat to ask questions.

---

### Summary of Commands

| Where | Command | Purpose |
|-------|---------|--------|
| `backend/` | `venv\Scripts\activate` | Activate Python venv (Windows) |
| `backend/` | `uvicorn app.main:app --reload` | Start API on port 8000 |
| `frontend/` | `npm install` | Install Node dependencies (first time) |
| `frontend/` | `npm run dev` or `npm start` | Start UI on port 5173 |

Backend = **http://localhost:8000**  
Frontend = **http://localhost:5173**

---

## 3. Issues We Faced & How We Fixed Them

This section explains the real problems we hit and how we fixed them, so you understand *why* the code and setup look the way they do.

---

### Issue 1: “API key not valid” / “Please pass a valid API key”

**What you saw:** When you asked a question in the chatbot, the response was something like:

```text
Error communicating with LLM: 400 API key not valid. Please pass a valid API key.
[reason: "API_KEY_INVALID" domain: "googleapis.com" ...]
```

**Two different causes and fixes:**

#### Cause A: The backend was not loading your `.env` file (key was empty)

**Why it happened:** The code used `load_dotenv()` without a path. That makes `python-dotenv` look for a file named `.env` in the **current working directory (CWD)**.  
If you started the server from the **project root** (e.g. `D:\My Projects\Company RAG chatbot 01`) instead of from `backend`, the CWD had no `.env`, so `GOOGLE_API_KEY` was never set. The Gemini SDK then sent requests with no key (or an empty one), and Google responded with “API key not valid”.

**What we changed:** In `backend/app/core/config.py` we now load `.env` from the **backend folder** using an absolute path derived from the config file location, so it does not depend on where you run the command:

```python
_BACKEND_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
load_dotenv(dotenv_path=os.path.join(_BACKEND_DIR, ".env"))
```

So even if you run `uvicorn` from the project root, the backend still loads `backend/.env` and gets `GOOGLE_API_KEY`.

**Takeaway:** When you use `load_dotenv()`, decide *which* `.env` you want (e.g. `backend/.env`) and pass `dotenv_path` so it always loads that file regardless of CWD.

---

#### Cause B: The key was loaded but Google rejected it (invalid/restricted key)

**Why it happened:** The key in `.env` was being read correctly (server started, no “missing key” error), but the **key itself** was invalid for the Gemini API. Common reasons:

- Key was created in the wrong place or project.
- Generative Language API was not enabled for that key/project.
- Key had restrictions (e.g. HTTP referrer, IP, or API restrictions) that blocked the request.
- Key was revoked or expired (e.g. after being exposed publicly).

**What we did:** We used a **new API key** from [Google AI Studio](https://aistudio.google.com/app/apikey). Keys from AI Studio are meant for the Gemini API and usually work without extra Google Cloud setup. We put that key in `backend/.env` as `GOOGLE_API_KEY=...` (no quotes) and restarted the backend.

**Takeaway:** “API key not valid” can mean either “no key was sent” (fix: load `.env` correctly) or “key was sent but Google rejected it” (fix: use a valid key from AI Studio and avoid exposing it).

---

### Issue 2: Where to store the API key and how to format it

**Where:** The key must live in **`backend/.env`**, not in the frontend or in source code. The backend reads it via `config.py` and passes it to the Gemini SDK. The frontend never sees the key.

**Format in `.env`:**

- Prefer **no quotes**: `GOOGLE_API_KEY=your_key_here`
- If you use quotes, the code strips them: `GOOGLE_API_KEY="your_key_here"` is also handled.

We strip whitespace and optional quotes in config so that copy-paste or extra spaces do not break the key:

```python
_raw_key = (os.getenv("GOOGLE_API_KEY") or "").strip()
GOOGLE_API_KEY = _raw_key.strip('"').strip("'") if _raw_key else ""
```

**Takeaway:** Never commit real API keys to Git. Keep them in `.env` and add `.env` to `.gitignore`. Use one key per environment (e.g. one for learning, one for production).

---

### Issue 3: `uvicorn` not recognized when running from project root

**What you saw:** Something like:

```text
uvicorn : The term 'uvicorn' is not recognized as the name of a cmdlet, function, script file, or operable program.
```

**Why it happened:** `uvicorn` was installed **inside the backend’s virtual environment** (`backend/venv`). When you run a command, the shell looks for programs in the PATH and in the current directory. If the venv is not activated, the shell does not see `uvicorn`.

**What we did:** We made sure to:

1. `cd backend`
2. `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (macOS/Linux)
3. Then run `uvicorn app.main:app --reload`

After activation, the shell uses the venv’s Python and packages, so `uvicorn` is found.

**Takeaway:** For Python projects, activate the venv in the terminal where you run `uvicorn`, `pip`, etc. The same idea applies to other tools: they must be on your PATH or run via the right environment (e.g. `python -m uvicorn app.main:app --reload` if needed).

---

## 4. Libraries & How They Work Together

Understanding what each part does helps when something breaks or when you want to change behavior.

### Backend (Python)

| Library | Role |
|--------|------|
| **FastAPI** | Web framework: defines routes (e.g. `/api/chat/`, `/api/admin/upload`), request/response models, and CORS. |
| **Uvicorn** | ASGI server that runs the FastAPI app. You run `uvicorn app.main:app` so the API is reachable at `http://localhost:8000`. |
| **python-dotenv** | Loads variables from `.env` into `os.environ` so we can use `GOOGLE_API_KEY` without hardcoding it. |
| **google-generativeai** | Official (legacy) SDK for Gemini. We use it to call `genai.GenerativeModel(...).generate_content(prompt)` with the API key from config. |
| **sentence-transformers** | Turns text into **embeddings** (vectors). We use a small model like `all-MiniLM-L6-v2` so we can compare “question” and “document chunks” by similarity. |
| **chromadb** | Vector database. We store embeddings of document chunks and run similarity search to get the chunks that match the user’s question (RAG retrieval). |
| **pypdf / python-docx** | Read PDF and Word files when you upload documents so we can chunk and index their text. |

**Flow:** Uploaded file → loader (PyPDF/Docx) → chunker → embedder (sentence-transformers) → ChromaDB. When the user sends a message → embed query → ChromaDB similarity search → top chunks + Gemini → answer.

### Frontend (JavaScript / React)

| Library | Role |
|--------|------|
| **React** | UI components (chat, admin, document list). |
| **Vite** | Build tool and dev server. Runs the app at `http://localhost:5173` and supports fast refresh. |
| **axios** | HTTP client. The frontend uses it to call `http://localhost:8000/api/chat/` and `/api/admin/...`. |
| **react-router-dom** | Client-side routing (e.g. `/` for chat, `/admin` for uploads). |

The frontend does **not** contain the API key; it only sends messages to the backend. The backend talks to Gemini.

### How they connect

- Frontend (port 5173) sends requests to backend (port 8000) using the base URL `http://localhost:8000/api` in `frontend/src/services/api.js`.
- Backend allows those requests from the browser thanks to **CORS** (see below). So when you click “Send” in the chat, the flow is: React → Axios → FastAPI `/api/chat/` → retriever + Gemini → response back to React.

---

## 5. Key Concepts for Learning

### What is RAG (Retrieval-Augmented Generation)?

- **Retrieval:** For each user question, we search our **own** documents (PDFs/DOCX) and get the most relevant text chunks (using embeddings + ChromaDB).
- **Augmented:** We put those chunks into a **prompt** as “context” for the LLM.
- **Generation:** The LLM (Gemini) reads the context + question and generates an answer.

So the model does not only use its training data; it uses **your** company content. That reduces hallucination and keeps answers grounded in your files.

### What is `.env` and why we use it

- `.env` is a file that holds **environment variables** (e.g. `GOOGLE_API_KEY=...`). It lives next to your app (here, in `backend/`).
- We use it so that **secrets are not in source code**. Code reads them via `os.getenv("GOOGLE_API_KEY")` after `load_dotenv()`.
- `.env` should be in `.gitignore` so you never commit keys to Git. Everyone has their own `.env` locally (or per environment).

### CORS (Cross-Origin Resource Sharing)

- The frontend runs on `http://localhost:5173` and the API on `http://localhost:8000`. That’s two different **origins** (different ports).
- Browsers block frontend JavaScript from calling another origin unless the server says it’s allowed. That rule is **CORS**.
- In `backend/app/main.py` we add `CORSMiddleware` with `allow_origins=["*"]` so the browser allows our React app to call the FastAPI backend. For production you would restrict `allow_origins` to your real frontend URL.

### API keys and security

- The **backend** holds the Gemini API key. The **frontend** never sees it. Only the server calls Gemini.
- If the key is leaked (e.g. in a chat or in Git), regenerate it in Google AI Studio and update `.env`. Never log or send the key to the client.

---

## 6. Project Structure

```text
Company RAG chatbot 01/
├── backend/
│   ├── .env                    # GOOGLE_API_KEY (do not commit)
│   ├── requirements.txt       # Python dependencies
│   ├── app/
│   │   ├── main.py             # FastAPI app, CORS, routes
│   │   ├── api/                # Routes: chat, admin
│   │   ├── core/               # config, prompt templates
│   │   ├── ingestion/          # Load PDF/DOCX, chunk, embed, index
│   │   ├── retrieval/          # Query embedding + ChromaDB search
│   │   ├── llm/                # gemini.py – calls Gemini API
│   │   ├── schemas/            # Request/response models
│   │   └── utils/
│   ├── data/                   # Uploaded files (raw, processed)
│   └── vector_store/           # ChromaDB data
└── frontend/
    ├── package.json            # npm scripts: dev, start, build
    ├── vite.config.js          # Dev server, port 5173, proxy
    └── src/
        ├── App.jsx
        ├── services/api.js     # Axios calls to backend /api
        ├── components/        # Chat, Admin UI
        └── hooks/
```

---

## 7. Troubleshooting

| Problem | What to check |
|--------|----------------|
| “API key not valid” | 1) `backend/.env` exists and has `GOOGLE_API_KEY=...`. 2) Backend was restarted after editing `.env`. 3) Key is from [Google AI Studio](https://aistudio.google.com/app/apikey) and not restricted/revoked. |
| “uvicorn not recognized” | Activate the backend venv: `cd backend` then `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (macOS/Linux), then run `uvicorn app.main:app --reload`. |
| Frontend can’t reach backend | Backend must be running on port 8000. Check `http://localhost:8000` in the browser (you should see `{"status":"ok",...}`). |
| No documents / empty chat | Upload at least one PDF or DOCX from the Admin page. Wait for processing, then try the chat again. |
| Port already in use | Another process is using 8000 or 5173. Stop it or change the port in `vite.config.js` (frontend) or in the `uvicorn` command (backend). |

---

## Quick reference: run everything

**Terminal 1 – Backend:**

```bash
cd backend
venv\Scripts\activate
uvicorn app.main:app --reload
```

**Terminal 2 – Frontend:**

```bash
cd frontend
npm run dev
```

Then open **http://localhost:5173**, upload documents, and use the chat.
