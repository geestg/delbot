from app.database.redis import redis_client

redis_client.set("test", "DELBot")

value = redis_client.get("test")

print(value.decode())