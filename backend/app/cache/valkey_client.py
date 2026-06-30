import redis
from backend.app.core.config import settings

def get_client():
    return redis.Redis(
        host=settings.valkey_host,
        port=settings.valkey_port,
        password=settings.valkey_password or None,
        decode_responses=True,
    )

def get_cached_answer(key: str):
    client = get_client()
    return client.get(key)

def set_cached_answer(key: str, value: str, ttl_seconds: int = 3600):
    client = get_client()
    client.set(key, value, ex=ttl_seconds)
