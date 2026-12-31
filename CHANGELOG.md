# Changelog

All notable changes to this project will be documented in this file.

## [1.0.0] - 2026-12-31
### Added
- FastAPI User CRUD REST API (`POST`, `GET`, `PUT`, `DELETE` on `/users`).
- Redis integration for persistent user storage (`app/src/database.py`).
- Health check endpoint (`GET /health`) reporting API status, Redis connectivity, and `version`.
- Environment-based configuration with Pydantic Settings and `app/.env.example`.
- Automatic interactive Swagger UI documentation on `/docs`.
- 4-level `pytest` suite (`test_config.py`, `test_unit.py`, `test_db_connection.py`, `test_api.py`) with coverage reporting and `app/pytest.ini`.
- Initial Phase 1 documentation and screenshots in `README.md`.