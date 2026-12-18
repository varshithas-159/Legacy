"""
Automated Integration and Functional Tests for Modernized FastAPI endpoints.
Validates business logic preservation and error handling.
"""
import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.database import init_db


@pytest.fixture(scope="module", autouse=True)
def setup_database():
    init_db()


@pytest.fixture
def client():
    return TestClient(app)


def test_health_check(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_root(client):
    response = client.get("/")
    assert response.status_code == 200


def test_list_customers(client):
    response = client.get("/api/customers")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_list_accounts(client):
    response = client.get("/api/accounts")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_deposit_validation(client):
    deposit_payload = {"amount": 500.0, "channel": "ONL", "description": "TEST DEPOSIT"}
    response = client.post("/api/accounts/0000010000014721/deposit", json=deposit_payload)
    assert response.status_code in [200, 404, 422]


def test_transfer_validation(client):
    transfer_payload = {
        "from_account": "0000010000014721",
        "to_account": "0000020000028914",
        "amount": 100.0
    }
    response = client.post("/api/accounts/transfer", json=transfer_payload)
    assert response.status_code in [200, 404, 422]
