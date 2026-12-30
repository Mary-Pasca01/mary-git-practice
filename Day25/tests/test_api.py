"""
Day 25 - FastAPI Automated Tests
"""

import pytest

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_home():

    response = client.get("/")

    assert response.status_code == 200

    assert response.json()["status"] == "running"


def test_health():

    response = client.get("/health")

    assert response.status_code == 200

    assert response.json()["status"] == "healthy"


def test_healthy_agent():

    response = client.post(
        "/analyze",
        json={
            "agent_name": "researcher",
            "latency_ms": 1000,
            "retries": 0,
            "status": "success"
        }
    )

    assert response.status_code == 200

    assert response.json()["health"] == "healthy"


def test_high_latency():

    response = client.post(
        "/analyze",
        json={
            "agent_name": "researcher",
            "latency_ms": 8000,
            "retries": 0,
            "status": "success"
        }
    )

    assert response.status_code == 200

    assert (
        "High latency detected"
        in response.json()["issues"]
    )


def test_excessive_retries():

    response = client.post(
        "/analyze",
        json={
            "agent_name": "analyst",
            "latency_ms": 1000,
            "retries": 4,
            "status": "success"
        }
    )

    assert response.status_code == 200

    assert (
        "Excessive retries detected"
        in response.json()["issues"]
    )


def test_failed_agent():

    response = client.post(
        "/analyze",
        json={
            "agent_name": "writer",
            "latency_ms": 1000,
            "retries": 1,
            "status": "failed"
        }
    )

    assert response.status_code == 200

    assert response.json()["health"] == "critical"


def test_fallback_agent():

    response = client.post(
        "/analyze",
        json={
            "agent_name": "writer",
            "latency_ms": 1000,
            "retries": 3,
            "status": "fallback"
        }
    )

    assert response.status_code == 200

    assert response.json()["health"] == "warning"


def test_negative_latency():

    response = client.post(
        "/analyze",
        json={
            "agent_name": "researcher",
            "latency_ms": -100,
            "retries": 0,
            "status": "success"
        }
    )

    assert response.status_code == 422


def test_negative_retries():

    response = client.post(
        "/analyze",
        json={
            "agent_name": "researcher",
            "latency_ms": 1000,
            "retries": -1,
            "status": "success"
        }
    )

    assert response.status_code == 422


def test_missing_agent_name():

    response = client.post(
        "/analyze",
        json={
            "latency_ms": 1000,
            "retries": 0,
            "status": "success"
        }
    )

    assert response.status_code == 422


def test_extra_field():

    response = client.post(
        "/analyze",
        json={
            "agent_name": "researcher",
            "latency_ms": 1000,
            "retries": 0,
            "status": "success",
            "admin": True
        }
    )

    assert response.status_code == 422


@pytest.mark.parametrize(
    "status",
    [
        "success",
        "failed",
        "fallback"
    ]
)
def test_supported_statuses(status):

    response = client.post(
        "/analyze",
        json={
            "agent_name": "researcher",
            "latency_ms": 1000,
            "retries": 0,
            "status": status
        }
    )

    assert response.status_code == 200