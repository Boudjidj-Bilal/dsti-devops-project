# Changelog

All notable changes to this project will be documented in this file.

## [1.2.0] - 2026-12-31
### Added
- Vagrant configuration (`iac/Vagrantfile`) using `ubuntu/jammy64` with VirtualBox, port forwarding (`8000:8000`), synced folder (`app/` → `/opt/userapi`), and `ansible_local` provisioner.
- Idempotent Ansible playbook (`iac/playbooks/site.yml`) installing Python, venv, and Redis, configuring an isolated `/opt/userapi-venv`, deploying a `systemd` service, and validating `GET /health` via `ansible.builtin.uri`.
- `systemd` service template (`iac/playbooks/userapi.service.j2`) for running FastAPI in the background with automatic restart.
- Phase 3 documentation (including Windows installation without `winget`, Vagrant commands, and screenshots) in `README.md`.

## [1.1.0] - 2026-12-31
### Added
- GitHub Actions CI workflow (`.github/workflows/ci.yml`) triggered on `push` and `pull_request` to `main`.
- `redis:7-alpine` service container with health check in CI runner.
- Automated `ruff` linting, `pytest` with coverage, and live Redis connectivity smoke check.
- CI status badge and Phase 2 documentation in `README.md`.

### Fixed
- Replaced `Depends()` parameter defaults with `Annotated` dependency alias (`DbDep`) in `app/src/main.py` to satisfy Ruff rule `B008`.

## [1.0.0] - 2026-12-31
### Added
- FastAPI User CRUD REST API (`POST`, `GET`, `PUT`, `DELETE` on `/users`).
- Redis integration for persistent user storage (`app/src/database.py`).
- Health check endpoint (`GET /health`) reporting API status, Redis connectivity, and `version`.
- Environment-based configuration with Pydantic Settings and `app/.env.example`.
- Automatic interactive Swagger UI documentation on `/docs`.
- 4-level `pytest` suite (`test_config.py`, `test_unit.py`, `test_db_connection.py`, `test_api.py`) with coverage reporting and `app/pytest.ini`.
- Initial Phase 1 documentation and screenshots in `README.md`.