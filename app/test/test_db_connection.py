from unittest.mock import MagicMock

import fakeredis
from redis.exceptions import ConnectionError as RedisConnectionError

from src.database import check_redis_connection


def test_redis_ping_success():
    """check_redis_connection should return True when Redis responds."""
    fake_client = fakeredis.FakeRedis(decode_responses=True)

    assert check_redis_connection(fake_client) is True


def test_redis_ping_failure():
    """check_redis_connection should return False instead of crashing when DB is down."""
    mock_client = MagicMock()
    mock_client.ping.side_effect = RedisConnectionError("Connection refused")

    assert check_redis_connection(mock_client) is False