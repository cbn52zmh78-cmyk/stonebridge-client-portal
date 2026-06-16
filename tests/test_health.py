"""Smoke tests."""

from fastapi.testclient import TestClient

from stonebridge_client_portal.main import app

client = TestClient(app)


def test_root():
    r = client.get("/")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "healthy"


def test_create_client():
    r = client.post(
        "/api/v1/clients",
        json={
            "company_name": "Acme Security",
            "contact_name": "Jane Doe",
            "contact_email": "jane@acme.example",
        },
    )
    assert r.status_code == 201
    data = r.json()
    assert data["company_name"] == "Acme Security"
    assert data["status"] == "intake"
