# Day 25 - GitHub Actions CI Pipeline

## Objective

Implement automated CI validation for a
FastAPI-based AI agent reliability application.

## Technologies

- Python 3.11
- FastAPI
- Pytest
- Ruff
- pip-audit
- Docker
- GitHub Actions

## Application

The application analyzes AI agent execution
metrics and identifies reliability concerns.

## API Endpoints

GET /

GET /health

POST /analyze

## Local Setup

Install dependencies:

python -m pip install -r requirements.txt

## Run Application

python -m uvicorn app.main:app --reload

## Run Tests

python -m pytest -v tests

## Run Linting

python -m ruff check app tests

## Run Dependency Audit

python -m pip_audit

## Docker Build

docker build -t day25-agent-api .

## Docker Run

docker run --rm -p 8000:8000 day25-agent-api

## CI Workflow

Location:

.github/workflows/day25-ci.yml

## CI Jobs

1. Ruff Linting
2. Pytest Automation
3. Dependency Security
4. Docker Build
5. Final Quality Gate

## Failure Validation

Temporarily change a passing assertion
to an incorrect expected value.

Push the change to a feature branch.

Verify that the CI test job fails.

Restore the correct assertion.

Push again and verify a green CI run.

## Limitations

This application uses deterministic
agent execution metrics.

It does not call Ollama or perform
live LLM inference.

The objective is to demonstrate
automated CI validation.