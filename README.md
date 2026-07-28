# DevOps Showcase API

A small Flask API built to demonstrate a complete, automated DevOps workflow:
**code → automated tests → containerization → automated image build & publish**, all triggered by a simple `git push`.

![CI/CD Pipeline](https://github.com/kejiya2002/devops-showcase/actions/workflows/ci-cd.yml/badge.svg)

## What this project demonstrates

- **Containerization** — the app is packaged with Docker, including a `HEALTHCHECK` so orchestrators (Docker, Kubernetes, etc.) can verify it's actually working, not just running.
- **Automated testing** — every push runs a test suite (`pytest`) before anything is built or shipped.
- **CI/CD pipeline** — a GitHub Actions workflow that:
  1. Installs dependencies and runs tests
  2. If tests pass **and** the push is to `main`, builds a Docker image
  3. Publishes that image to GitHub Container Registry (GHCR), tagged both `latest` and with the commit SHA (so every build is traceable back to exact source code)
- **Health checks** — a dedicated `/health` endpoint, the kind used by load balancers, uptime monitors, and container orchestrators to know if a service is alive.

## Architecture

```
 Developer pushes code
         │
         ▼
 GitHub Actions triggered
         │
         ├── Run automated tests (pytest)
         │        │
         │        ▼ (only if tests pass)
         ├── Build Docker image
         │        │
         │        ▼
         └── Push image to GitHub Container Registry
                  (ghcr.io/kejiya2002/devops-showcase)
```

No manual steps — a developer never has to remember to "build and deploy," the pipeline does it consistently every time.

## Endpoints

| Route | Description |
|---|---|
| `GET /` | Basic welcome/status message |
| `GET /health` | Health check (status + timestamp) |
| `GET /version` | Current app version |

## Running locally

```bash
pip install -r requirements.txt
python app.py
```
Visit `http://localhost:8000`.

## Running with Docker

```bash
docker build -t devops-showcase .
docker run -p 8000:8000 devops-showcase
```

## Running tests

```bash
pip install pytest
pytest -v
```

## Tech stack

- **App**: Python, Flask, Gunicorn
- **Containerization**: Docker
- **CI/CD**: GitHub Actions
- **Registry**: GitHub Container Registry (GHCR)
# devops-showcase
