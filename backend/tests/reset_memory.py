from app.memory.session_manager import redis_client

redis_client.flushall()

print("MEMORY RESET")