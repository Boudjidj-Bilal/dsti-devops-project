    # DSTI DevOps Project — User API

> Individual project by **Bilal BOUDJIDJ** 

![CI Status](https://github.com/Boudjidj-Bilal/dsti-devops-project/actions/workflows/ci.yml/badge.svg)

## 1. Overview & Features
Brief description of the project (FastAPI User CRUD API + Redis + full DevOps pipeline).

### Work Performed
- [x] **Web Application** (FastAPI, Redis, Health check, Swagger UI)
- [x] **Testing** (Unit, API, Configuration, Database connection)
- [x] **CI Pipeline** (GitHub Actions: lint, tests, Docker build & push)
- [x] **IaC** (Vagrant + Ansible provisioning & health check)
- [x] **Containerization** (Dockerfile, `.dockerignore`, Docker Hub, Docker Compose)
- [x] **Orchestration** (Kubernetes / Minikube: Deployment, Service, PV, PVC)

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

#### Installing VirtualBox & Vagrant on Windows

If `winget` is not available, download and run the official installers (default options):
1. **VirtualBox:** Download the **Windows hosts** installer (`.exe`) from [virtualbox.org](https://www.virtualbox.org/wiki/Downloads).
2. **Vagrant:** Download the **Windows AMD64** installer (`.msi`) from [developer.hashicorp.com/vagrant/install](https://developer.hashicorp.com/vagrant/install).

After installation, **restart your computer** (or reopen PowerShell/VS Code) and verify both tools:

```powershell
vagrant --version
& "C:\Program Files\Oracle\VirtualBox\VBoxManage.exe" --version
```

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

![README CI Badge](./image/05_readme_ci_badge.png)

### 4.3 IaC — Vagrant & Ansible (Phase 3)

The API and its Redis database are provisioned automatically in a reproducible **Ubuntu 22.04 LTS** virtual machine (`ubuntu/jammy64`) using **Vagrant** (VirtualBox provider) and **Ansible** (`ansible_local` provisioner).

#### Installing VirtualBox & Vagrant on Windows

If `winget` is not available, download and run the official installers (default options):
1. **VirtualBox:** Download the **Windows hosts** installer (`.exe`) from [virtualbox.org](https://www.virtualbox.org/wiki/Downloads).

2. **Vagrant:** Download the **Windows AMD64** installer (`.msi`) from [developer.hashicorp.com/vagrant/install](https://developer.hashicorp.com/vagrant/install).

After installation, **restart your computer** (or reopen PowerShell/VS Code) and verify both tools:

```powershell
vagrant --version
& "C:\Program Files\Oracle\VirtualBox\VBoxManage.exe" --version
```

#### Architecture & Provisioning Details

- VM Configuration (iac/Vagrantfile):

    - Box: ubuntu/jammy64 (1024 MB RAM, 2 vCPUs, hostname userapi-vm).

    - Port forwarding: host localhost:8000 → guest 8000 (with auto_correct: true).

    - Synced folder: ../app (host) → /opt/userapi (guest).

    - Provisioner: ansible_local running playbooks/site.yml directly inside the VM (recommended on Windows hosts).

- Ansible Playbook (iac/playbooks/site.yml):

    1. Updates apt cache and installs python3, python3-pip, python3-venv, and redis-server.

    2. Starts and enables the redis-server service.

    3. Creates an isolated Python virtual environment at /opt/userapi-venv (outside the VirtualBox synced folder to avoid symlink/permission issues) and installs /opt/userapi/requirements.txt.

    4. Deploys the systemd unit (iac/playbooks/userapi.service.j2 → /etc/systemd/system/userapi.service) running uvicorn src.main:app --host 0.0.0.0 --port 8000 with Restart=always and Redis environment variables.

    5. Reloads systemd, starts and enables userapi.

    6. Runs an idempotent health check (ansible.builtin.uri) on http://localhost:8000/health expecting HTTP 200.

#### Vagrant Commands

Run these commands from the iac/ directory:

| Command | Description |
| :--- | :--- |
| `vagrant up` | Creates, boots, and provisions the VM with Ansible |
| `vagrant provision` | Re-runs the Ansible playbook on the running VM (verifies idempotency) |
| `vagrant ssh` | Opens an SSH session inside the Ubuntu VM |
| `vagrant halt` | Gracefully stops the VM (frees port `8000` on the host) |
| `vagrant destroy` | Permanently deletes the VM to reclaim disk space |

#### Results & Verification

Once vagrant up completes with failed=0:

- Health check (from Windows host): http://localhost:8000/health

- Swagger UI (from Windows host): http://localhost:8000/docs

![Vagrant Up & Ansible Provisioning](./image/06_vagrant_up_ansible.png)

![VM Health Check Response](./image/07_vm_healthcheck.png)

### 4.4 Docker, Docker Hub & Docker Compose (Phase 4)

The FastAPI application is containerized using a production-ready **multi-stage `Dockerfile`**, published to **Docker Hub**, and orchestrated locally alongside Redis via **Docker Compose**.

#### Docker Hub Repository

- **Public Image URL:** [https://hub.docker.com/r/bilalboudjidj/userapi](https://hub.docker.com/r/bilalboudjidj/userapi)
- **Available Tags:** `bilalboudjidj/userapi:v1.0` and `bilalboudjidj/userapi:v2.0`

#### Dockerfile & Security Highlights (`app/Dockerfile`)

- **Base image:** `python:3.12-slim` (lightweight footprint).
- **Multi-stage build:** separates dependency installation (`builder`) from the minimal runtime image (`runner`).
- **`.dockerignore`:** excludes `.git`, `__pycache__`, `.venv`, `.env`, `test/`, and `*.md` to keep the build context clean and prevent secret leaks.
- **Non-root user:** runs the application as a dedicated `appuser` (`appgroup`).
- **Integrated `HEALTHCHECK`:** periodically checks `http://localhost:8000/health` using Python's standard library (`urllib.request`).

#### Docker & Docker Compose Commands

| Command | Description |
| :--- | :--- |
| `docker build -t bilalboudjidj/userapi:v1.0 ./app` | Builds the `v1.0` Docker image from `app/` |
| `docker push bilalboudjidj/userapi:v1.0` | Pushes the image to Docker Hub (after `docker login`) |
| `docker compose up -d` | Starts `api` and `db` (Redis) in detached mode |
| `docker compose ps` | Checks running services and `healthy` status |
| `docker compose down` | Stops and removes containers and the bridge network (frees port `8000`) |

#### Docker Compose Architecture (`docker-compose.yaml`)

- **`db` (`redis:7-alpine`):** uses a named persistent volume (`redis_data:/data`) and a `redis-cli ping` health check.
- **`api` (`bilalboudjidj/userapi:v1.0`):** exposes port `8000:8000`, injects `REDIS_HOST=db`, `REDIS_PORT=6379`, and waits for `db` to be `service_healthy` (`depends_on`).

#### Results & Verification

![Docker Hub Public Repository](./image/08_dockerhub_image.png)

![Docker Compose Healthy Services](./image/09_docker_compose_up.png)

### 4.5 Kubernetes — Minikube (Phase 5)
<!-- Commandes à ajouter en Phase 5 -->

## 5. Bonus Tasks Details (Phase 6)
<!-- Détails Monitoring / Istio -->

## 6. Links
- **GitHub Repository:** `https://github.com/Boudjidj-Bilal/dsti-devops-project.git`
- **Docker Hub:** `https://hub.docker.com/r/<ton-user>/userapi`

## 7. AI Usage Disclosure
In accordance with DSTI policy, AI assistance was used during this project for translating instructions, structuring the roadmap, and assisting with documentation and debugging. All code, configurations, and tests were reviewed, executed, and validated individually.
