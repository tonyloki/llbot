from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .schemas import ChatRequest, ChatResponse
from .llm import query_llama
from .memory import add_message, get_history_messages, clear_history


app = FastAPI(title="LLaMA Chatbot")

app.add_middleware(
	CORSMiddleware,
	allow_origins=["*"],
	allow_credentials=True,
	allow_methods=["*"],
	allow_headers=["*"],
)


@app.get("/health")
async def health() -> dict[str, str]:
	return {"status": "ok"}


@app.post("/chat", response_model=ChatResponse)
async def chat(req: ChatRequest):
	add_message("user", req.message)
	reply = await query_llama(req.message)
	add_message("assistant", reply)
	return ChatResponse(reply=reply, history=get_history_messages())


@app.post("/reset")
async def reset() -> dict[str, str]:
	clear_history()
	return {"status": "cleared"}