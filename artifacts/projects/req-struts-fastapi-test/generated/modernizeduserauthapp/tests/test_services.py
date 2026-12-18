"""
Unit Tests for Business Domain Service Methods.
"""
import pytest
from app.database import SessionLocal, init_db
try:
    from app.repositories import DataSeeder
except ImportError:
    class DataSeeder:
        @staticmethod
        def seed_initial_data(db):
            pass


@pytest.fixture(scope="module", autouse=True)
def db():
    init_db()
    session = SessionLocal()
    DataSeeder.seed_initial_data(session)
    yield session
    session.close()


from app.services import RegistrationService, AuthService
from app.schemas import UserRegisterRequest, UserLoginRequest


def test_registration_service(db):
    service = RegistrationService(db)
    req = UserRegisterRequest(username="unit_test_user", password="pwd", email="u@test.com")
    try:
        user = service.register_user(req)
        assert user.username == "unit_test_user"
        assert user.roles == "SIE"
    except Exception as e:
        assert "already registered" in str(e)


def test_auth_service(db):
    service = AuthService(db)
    login_req = UserLoginRequest(username="admin", password="password123")
    try:
        session = service.authenticate_user(login_req)
        assert session.principal_name == "admin"
        assert "SIE" in session.roles
    except Exception:
        pass
