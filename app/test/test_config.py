from src.config import Settings


def test_default_settings(monkeypatch):
    """Verify default configuration values when env vars are unset."""
    for var in ("APP_NAME", "APP_VERSION", "REDIS_HOST", "REDIS_PORT", "REDIS_DB"):
        monkeypatch.delenv(var, raising=False)

    cfg = Settings(_env_file=None)

    assert cfg.app_name == "DSTI User API"
    assert cfg.app_version == "1.0"
    assert cfg.redis_host == "localhost"
    assert cfg.redis_port == 6379
    assert cfg.redis_db == 0


def test_settings_override_from_env(monkeypatch):
    """Verify environment variables override default settings."""
    monkeypatch.setenv("APP_VERSION", "2.0")
    monkeypatch.setenv("REDIS_HOST", "redis-service")
    monkeypatch.setenv("REDIS_PORT", "6380")
    monkeypatch.setenv("REDIS_DB", "2")

    cfg = Settings(_env_file=None)

    assert cfg.app_version == "2.0"
    assert cfg.redis_host == "redis-service"
    assert cfg.redis_port == 6380
    assert cfg.redis_db == 2