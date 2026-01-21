"""Lightweight configuration constants for the chatbot backend."""

# Ollama chat endpoint (adjust if your host/port differs)
OLLAMA_URL = "http://localhost:11434/api/chat"

# Default model to query
MODEL_NAME = "llama3.2:1b"

# Maximum turns to retain in rolling chat history
MAX_HISTORY = 8

# System prompt sent with every chat request
SYSTEM_PROMPT = (
	"You are a helpful, clear, and accurate AI assistant. "
	"Answer normal questions concisely and honestly."
)