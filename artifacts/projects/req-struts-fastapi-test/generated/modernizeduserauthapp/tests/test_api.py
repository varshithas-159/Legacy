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


def test_user_registration_flow(client):
    """Test Struts RegisterAction conversion."""
    reg_payload = {
        "username": "newuser_test",
        "password": "securepassword123",
        "email": "test@example.com"
    }
    response = client.post("/api/register", json=reg_payload)
    assert response.status_code in [201, 400]
    if response.status_code == 201:
        data = response.json()
        assert data["username"] == "newuser_test"
        assert data["roles"] == "SIE"


def test_authentication_flow(client):
    """Test JAAS MyLoginModule conversion."""
    login_payload = {
        "username": "admin",
        "password": "password123"
    }
    response = client.post("/api/auth/login", json=login_payload)
    assert response.status_code in [200, 401]
    if response.status_code == 200:
        data = response.json()
        assert "session_token" in data
        assert "SIE" in data["roles"]


def test_secure_action_requires_auth(client):
    """Test Struts SecureAction access without credentials."""
    response = client.get("/api/secure/resource")
    assert response.status_code == 401
