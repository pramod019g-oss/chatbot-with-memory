import json
import os
import redis
from openai import OpenAI

client = OpenAI()

REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379")
redis_client = redis.from_url(REDIS_URL, decode_responses=True)

SYSTEM_PROMPT = """You are a helpful, friendly AI assistant with memory. 
You remember everything the user has told you in this conversation.
Use the conversation history to give personalized, contextual responses."""


def _redis_key(session_id: str) -> str:
    return f"chat_history:{session_id}"


def get_history(session_id: str, window: int = 10) -> list:
    """Get last N messages from Redis for this session."""
    key = _redis_key(session_id)
    raw = redis_client.lrange(key, -window * 2, -1)
    messages = [json.loads(m) for m in raw]
    return messages


def save_message(session_id: str, role: str, content: str):
    """Append a message to Redis history."""
    key = _redis_key(session_id)
    redis_client.rpush(key, json.dumps({"role": role, "content": content}))
    # Keep only last 100 messages to avoid unbounded growth
    redis_client.ltrim(key, -100, -1)


def clear_history(session_id: str):
    """Delete all history for this session."""
    redis_client.delete(_redis_key(session_id))


def get_response(user_message: str, session_id: str, window: int = 10) -> str:
    """Save user message, get AI response, save response."""
    # Save user message
    save_message(session_id, "user", user_message)

    # Build messages for GPT
    history = get_history(session_id, window)
    messages = [{"role": "system", "content": SYSTEM_PROMPT}] + history

    # Get response
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        temperature=0.7,
        max_tokens=1000
    )

    assistant_message = response.choices[0].message.content

    # Save assistant response
    save_message(session_id, "assistant", assistant_message)

    return assistant_message
