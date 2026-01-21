from collections import deque
from typing import Deque, List

from .schemas import ChatMessage
from .config import MAX_HISTORY


# In-memory rolling chat history used by the API and LLM calls
_messages: Deque[ChatMessage] = deque(maxlen=MAX_HISTORY)


def add_message(role: str, content: str) -> None:
    _messages.append(ChatMessage(role=role, content=content))


def get_history() -> list[dict[str, str]]:
    """Return history as dicts for the LLM payload."""
    return [msg.model_dump() for msg in _messages]


def get_history_messages() -> List[ChatMessage]:
    """Return history as typed models for responses."""
    return list(_messages)


def clear_history() -> None:
    _messages.clear()
