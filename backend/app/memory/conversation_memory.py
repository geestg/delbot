import json

from app.memory.session_manager import redis_client

MEMORY_LIMIT = 6


def save_message(
    session_id: str,
    role: str,
    content: str
):

    key = f"chat:{session_id}"

    message = {
        "role": role,
        "content": content
    }

    redis_client.rpush(
        key,
        json.dumps(message)
    )

    redis_client.ltrim(
        key,
        -MEMORY_LIMIT,
        -1
    )


def load_memory(
    session_id: str
):

    key = f"chat:{session_id}"

    messages = redis_client.lrange(
        key,
        0,
        -1
    )

    parsed = []

    for msg in messages:
        parsed.append(
            json.loads(msg)
        )

    return parsed