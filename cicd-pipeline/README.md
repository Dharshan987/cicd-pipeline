# 🚀 CI/CD Automation Pipeline

![CI/CD Pipeline](https://github.com/Dharshan987/cicd-pipeline/actions/workflows/ci-cd.yml/badge.svg)
![Docker](https://img.shields.io/badge/Docker-Multi--Stage-blue?logo=docker)
![Python](https://img.shields.io/badge/Python-3.11-yellow?logo=python)
![License](https://img.shields.io/badge/License-MIT-green)

An end-to-end CI/CD pipeline built with **GitHub Actions** and **Docker** (multi-stage builds) that automates linting, testing, image building, and deployment — triggered on every push or pull request.

---

## 📐 Architecture

```
Developer Push / PR
        │
        ▼
┌───────────────────────────────────────────────────┐
│              GitHub Actions Pipeline               │
│                                                   │
│  ┌──────────┐   ┌──────────┐   ┌──────────────┐  │
│  │  Lint    │──▶│  Test    │──▶│  Docker      │  │
│  │ (flake8) │   │ (pytest) │   │  Build       │  │
│  │  black   │   │coverage  │   │  + Push GHCR │  │
│  └──────────┘   └──────────┘   └──────┬───────┘  │
│                                        │          │
│                          ┌─────────────┴──────┐   │
│                          ▼                    ▼   │
│                   ┌─────────────┐   ┌──────────┐  │
│                   │   Staging   │   │   Prod   │  │
│                   │  (develop)  │   │  (main)  │  │
│                   └─────────────┘   └──────────┘  │
└───────────────────────────────────────────────────┘
```

---

## 🐳 Multi-Stage Docker Build

The `Dockerfile` uses **3 stages** to minimize the final image size:

| Stage        | Purpose                              | Included in final? |
|--------------|--------------------------------------|--------------------|
| `builder`    | Install pip dependencies             | ❌ (layer only)     |
| `tester`     | Run pytest inside Docker             | ❌                  |
| `production` | Lean runtime image with non-root user | ✅                  |

> Result: ~40% smaller image compared to single-stage builds.

---

## ⚙️ Pipeline Jobs

| Job                | Trigger              | What it does                              |
|--------------------|----------------------|-------------------------------------------|
| 🔍 Lint            | Every push / PR      | flake8 + black formatting check           |
| 🧪 Test            | After lint passes    | pytest with ≥80% coverage gate            |
| 🐳 Build           | After tests pass     | Multi-stage Docker build + push to GHCR   |
| 🚀 Deploy Staging  | Push to `develop`    | Deploy to staging + smoke test            |
| 🏁 Deploy Prod     | Push to `main`       | Deploy to production                      |

---

## 🚀 Getting Started

### Prerequisites
- Docker & Docker Compose
- Python 3.11+

### Run Locally

```bash
# Clone the repo
git clone https://github.com/Dharshan987/cicd-pipeline.git
cd cicd-pipeline

# Run with Docker Compose
docker compose up --build

# App available at:
curl http://localhost:5000/health
```

### Run Tests

```bash
# Locally
pip install -r app/requirements.txt
pytest tests/ -v --cov=app

# Inside Docker
docker compose --profile test up test
```

### Run Lint

```bash
pip install flake8 black
flake8 app/ --max-line-length=100
black --check app/
```

---

## 📁 Project Structure

```
cicd-pipeline/
├── .github/
│   └── workflows/
│       └── ci-cd.yml        # GitHub Actions pipeline
├── app/
│   ├── app.py               # Flask application
│   └── requirements.txt     # Python dependencies
├── tests/
│   └── test_app.py          # Pytest unit tests
├── scripts/                 # Helper scripts
├── Dockerfile               # Multi-stage Docker build
├── docker-compose.yml       # Local development setup
└── README.md
```

---

## 🔑 API Endpoints

| Method | Endpoint    | Description              |
|--------|-------------|--------------------------|
| GET    | `/`         | App info and version     |
| GET    | `/health`   | Health check (used by Docker & LB) |
| GET    | `/api/info` | Environment details      |

---

## 👤 Author

**Dharshan R** — DevOps & Cloud Engineer  
📧 ramesh.r88442202@gmail.com  
🔗 [LinkedIn](https://linkedin.com/in/dharshan-r) · [GitHub](https://github.com/Dharshan987)
