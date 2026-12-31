import redis
from redis.exceptions import RedisError

from src.config import settings


def get_redis_client() -> redis.Redis:
    """Create and return a Redis client using application settings."""
    return redis.Redis(
        host=settings.redis_host,
        port=settings.redis_port,
        db=settings.redis_db,
        decode_responses=True,
        socket_connect_timeout=2,
    )


def check_redis_connection(client: redis.Redis | None = None) -> bool:
    """Ping Redis to verify connectivity without raising on failure."""
    redis_client = client if client is not None else get_redis_client()
    try:
        return bool(redis_client.ping())
    except RedisError:
        return False