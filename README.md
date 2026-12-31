    # DSTI DevOps Project — User API

> Individual project by **Bilal BOUDJIDJ** 

![CI Status](https://github.com/Boudjidj-Bilal/dsti-devops-project/actions/workflows/ci.yml/badge.svg)

## 1. Overview & Features
Brief description of the project (FastAPI User CRUD API + Redis + full DevOps pipeline).

### Work Performed
- [x] **Web Application** (FastAPI, Redis, Health check, Swagger UI)
- [x] **Testing** (Unit, API, Configuration, Database connection)
- [x] **CI Pipeline** (GitHub Actions: lint, tests, Docker build & push)
- [ ] **IaC** (Vagrant + Ansible provisioning & health check)
- [ ] **Containerization** (Dockerfile, `.dockerignore`, Docker Hub, Docker Compose)
- [ ] **Orchestration** (Kubernetes / Minikube: Deployment, Service, PV, PVC)

### Bonus Tasks
- [x] Different programming language & framework (Python / FastAPI)
- [x] Automatic API documentation (Swagger UI on `/docs`)
- [ ] Docker Compose setup
- [ ] Monitoring (Prometheus / Grafana)
- [ ] Service Mesh / Traffic Shifting (Istio)

---

## 2. Repository Structure
![Repository Structure](./image/00_repo_structure.png)

## 3. Prerequisites
- Python 3.12+
- Docker & Docker Compose
- Vagrant & VirtualBox
- Ansible
- Minikube & kubectl

## 4. Installation & Usage

### 4.1 Local Run & Tests (Phase 1)

#### API Endpoints

| Method | Endpoint | Status Codes | Description |
| :--- | :--- | :--- | :--- |
| `GET` | `/health` | `200`, `503` | Checks API & Redis connectivity and returns app `version` |
| `POST` | `/users` | `201`, `422`, `503` | Creates a new user with a generated UUID |
| `GET` | `/users` | `200`, `503` | Lists all users |
| `GET` | `/users/{user_id}` | `200`, `404`, `503` | Retrieves a user by ID |
| `PUT` | `/users/{user_id}` | `200`, `404`, `503` | Updates an existing user (partial update supported) |
| `DELETE` | `/users/{user_id}` | `204`, `404`, `503` | Deletes a user |

#### Environment Variables (`app/.env.example`)

| Variable | Default | Description |
| :--- | :--- | :--- |
| `APP_NAME` | `DSTI User API` | Name displayed in Swagger UI |
| `APP_VERSION` | `1.0` | API version returned by `/health` |
| `REDIS_HOST` | `localhost` | Redis server hostname |
| `REDIS_PORT` | `6379` | Redis server port |
| `REDIS_DB` | `0` | Redis database index |

#### Installation & Local Run

```powershell
cd app
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn src.main:app --reload
```
Once running, open the interactive Swagger UI to view and test all routes:

    http://127.0.0.1:8000/docs

![Swagger UI](./image/01_swagger_ui.png)
![Swagger UI](./image/02_swagger_ui.png)


#### Run Tests (4 Levels + Coverage)

```powershell
cd app
.\.venv\Scripts\Activate.ps1
pytest -v --cov=src --cov-report=term-missing
```
Once the server is running:

- Interactive Swagger UI (all routes): http://127.0.0.1:8000/docs

- Health check endpoint: http://127.0.0.1:8000/health

(Optional — if Redis is not running locally, /health returns 503 Service Unavailable with "database": "disconnected" without crashing the API.)  

#### Linting & Testing (4 Levels + Coverage)

```powershell
cd app
.\.venv\Scripts\Activate.ps1
ruff check src test
pytest -v --cov=src --cov-report=term-missing
```

Test suite structure (app/pytest.ini configures pythonpath = .):

- app/test/test_config.py — Configuration tests (default values & environment variable overrides)

- app/test/test_unit.py — Unit tests (Pydantic validation, missing/invalid fields, partial updates)

- app/test/test_db_connection.py — Database connection tests (Redis ping success & ConnectionError handling)

- app/test/test_api.py — Functional/API tests (/health 200/503, full CRUD lifecycle, 404/422 cases via TestClient and fakeredis)
![Pytest Results](./image/03_pytest_results.png)

### 4.2 CI Pipeline (Phase 2)

A **GitHub Actions** workflow (`.github/workflows/ci.yml`) runs automatically on every `push` and `pull_request` targeting the `main` branch.

> **Note:** Per DSTI project instructions, no cloud deployment (AWS/Azure/GCP) is configured in this pipeline.

#### Pipeline Steps (`lint-and-test` job on `ubuntu-latest`)
1. Starts a temporary **`redis:7-alpine`** service container with a `redis-cli ping` health check on port `6379`.
2. Checks out the repository (`actions/checkout@v4`).
3. Sets up **Python 3.12** with `pip` caching (`actions/setup-python@v5`).
4. Installs dependencies from `app/requirements.txt`.
5. Runs **`ruff check src test`** for static code analysis.
6. Runs **`pytest -v --cov=src --cov-report=term-missing`** (all 4 test levels + coverage).
7. Executes a **real Redis smoke check** against the runner's Redis service container.

![GitHub Actions Pipeline](./image/04_github_actions_pipeline.png)

### 4.3 IaC — Vagrant & Ansible (Phase 3)
<!-- Commandes à ajouter en Phase 3 -->

### 4.4 Docker & Docker Compose (Phase 4)
- **Docker Hub Image:** `https://hub.docker.com/r/<ton-user>/userapi`
<!-- Commandes à ajouter en Phase 4 -->

### 4.5 Kubernetes — Minikube (Phase 5)
<!-- Commandes à ajouter en Phase 5 -->

## 5. Bonus Tasks Details (Phase 6)
<!-- Détails Monitoring / Istio -->

## 6. Links
- **GitHub Repository:** `https://github.com/Boudjidj-Bilal/dsti-devops-project.git`
- **Docker Hub:** `https://hub.docker.com/r/<ton-user>/userapi`

## 7. AI Usage Disclosure
In accordance with DSTI policy, AI assistance was used during this project for translating instructions, structuring the roadmap, and assisting with documentation and debugging. All code, configurations, and tests were reviewed, executed, and validated individually.
