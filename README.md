# LLaMA Chatbot

FastAPI backend with a lightweight HTML/JS frontend that chats with a local Ollama model. Runs fully on your machine.

---

## Highlights
- Local-first: all inference goes to your local Ollama server.
- Minimal stack: FastAPI + httpx on the backend; vanilla HTML/JS on the frontend.
- Rolling memory: keeps the last N turns in conversation history.
- One-click start: Windows batch scripts to launch backend and open the UI.

---

## Prerequisites
- Windows 10/11 (scripts are Windows-oriented; Linux/macOS can use the uvicorn command shown below).
- Python 3.10+ with `pip`.
- Ollama installed and running on `http://localhost:11434`.

Verify Ollama:
```powershell
curl http://localhost:11434
```
Expected: a short JSON status response.

Install a model (small and quick):
```powershell
& "$env:LOCALAPPDATA\Programs\Ollama\ollama.exe" pull llama3.2:1b
# or, if ollama is on PATH:
ollama pull llama3.2:1b
```

---

## Quickstart (Windows)
1) Clone or open this repo at `C:\Users\Logesh\Documents\New folder\llama-chatbot`.

2) Create a virtual environment and install backend deps:
```powershell
cd "C:\Users\Logesh\Documents\New folder\llama-chatbot"
python -m venv .venv
.\.venv\Scripts\activate
pip install -r backend\requirements.txt
```

3) Start the backend (FastAPI + Uvicorn):
```powershell
.\START_BACKEND.bat
```
The server listens on http://localhost:8000 and exposes a health check at /health.

4) Open the frontend:
```powershell
.\START_FRONTEND.bat
```
This opens frontend/index.html in your default browser, pointing at the local backend.

5) Chat: type a prompt and press Enter. If the model is downloaded and Ollama is running, you should see responses immediately.

---

## Manual backend start (alternative)
Useful on non-Windows shells or if you prefer to control the interpreter.

```bash
cd /path/to/llama-chatbot
python -m uvicorn backend.app.main:app --host 0.0.0.0 --port 8000
```

---

## Configuration
Edit backend/app/config.py to adjust behavior, then restart the backend.

- `OLLAMA_URL`: Ollama chat endpoint (default http://localhost:11434/api/chat).
- `MODEL_NAME`: target model tag, e.g., `llama3.2:1b`, `mistral`, `llama2`.
- `MAX_HISTORY`: number of recent turns kept in rolling memory.
- `SYSTEM_PROMPT`: system message prepended to every chat request.

---

## API Endpoints
- `GET /health`: basic readiness probe.
- `POST /chat`: body `{"message": "hi"}`; returns `{"reply": "...", "history": [...]}`.
- `POST /reset`: clears in-memory history.

Example call:
```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello"}'
```

---

## Project Layout
```
llama-chatbot/
├── backend/
│   ├── app/
│   │   ├── main.py      # FastAPI app and routes
│   │   ├── llm.py       # Ollama client
│   │   ├── memory.py    # Rolling chat history
│   │   ├── schemas.py   # Pydantic models
│   │   └── config.py    # App config
│   ├── requirements.txt # Python deps
│   └── START_BACKEND.bat
└── frontend/
    └── index.html       # Chat UI
```

---

## Troubleshooting
- Backend not reachable: ensure the server shows "Uvicorn running" and that port 8000 is free.
- Ollama connection errors: run `ollama list`; start the service with `ollama serve`; confirm http://localhost:11434 responds.
- Model missing: run `ollama pull <model>`; confirm the tag matches `MODEL_NAME` in config.
- Stale processes: the START_BACKEND script force-stops python.exe before launch. If you need to avoid that, run the manual uvicorn command instead.

---

## Notes
- The frontend is a static HTML file and works over `file://` by default; you can also serve it from any static server if you prefer.
- Conversation history is in-memory only; restart clears it.
