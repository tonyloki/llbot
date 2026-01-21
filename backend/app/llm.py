import httpx

from .config import OLLAMA_URL, MODEL_NAME, SYSTEM_PROMPT
from .memory import get_history


async def query_llama(user_message: str) -> str:
    # Construct chat messages with system prompt and recent history
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        *get_history(),
        {"role": "user", "content": user_message},
    ]

    payload = {
        "model": MODEL_NAME,
        "messages": messages,
        "stream": False,
        "options": {
            "temperature": 0.7,
            "top_p": 0.9,
            "repeat_penalty": 1.1,
        },
    }

    try:
        async with httpx.AsyncClient(timeout=60) as client:
            response = await client.post(OLLAMA_URL, json=payload)
            response.raise_for_status()
            data = response.json()
        return data["message"]["content"]
    except httpx.ConnectError:
        return (
            f" Could not connect to Ollama at {OLLAMA_URL}. "
            f"Please ensure Ollama is running with: 'ollama serve' "
            f"and the model '{MODEL_NAME}' is available."
        )
    except Exception as exc:
        return f"LLM error: {type(exc).__name__} - {exc}"