# Day 25 - CI Pipeline Implementation

## Objective

Implement Continuous Integration using GitHub Actions
for the Day 24 FastAPI AI application.

## Application

The application uses:

- Python 3.11
- FastAPI
- Ollama Llama 3.2
- Docker
- Pytest

## CI Platform

GitHub Actions

## Workflow Location

.github/workflows/ci.yml

## CI Triggers

- Push to main
- Push to develop
- Pull requests targeting main
- Pull requests targeting develop
- Manual execution

## CI Jobs

### 1. Code Quality

Ruff validates Python code.

### 2. Automated Testing

Pytest validates FastAPI endpoints and
application configuration.

Ollama responses are mocked.

### 3. Dependency Security

pip-audit checks installed dependencies
for known vulnerabilities.

### 4. Docker Build

Docker builds the FastAPI application image.

### 5. Quality Gate

All validation jobs must succeed.

## Failure Validation

Introduce a deliberately failing assertion
in the CI test suite.

Verify that GitHub Actions reports failure.

Restore the correct assertion.

Verify that the workflow passes.

## Expected Deliverables

- GitHub Actions workflow
- Ruff results
- Pytest results
- Dependency audit results
- Docker build results
- Pull request validation
- Successful green CI run

## Limitations

CI does not run a real Ollama model.

Mocked responses are used for automated tests.

Real LLM integration tests should run
separately in an appropriate environment.

Dependency scanning requires access to
current vulnerability information.

A successful CI run does not guarantee
production readiness.