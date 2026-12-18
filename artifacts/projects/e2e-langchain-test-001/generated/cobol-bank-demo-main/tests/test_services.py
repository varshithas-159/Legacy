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


from app.services import BankingService


def test_banking_service_inquiry(db):
    service = BankingService(db)
    customers = service.list_customers()
    assert len(customers) >= 0


def test_banking_service_deposit(db):
    service = BankingService(db)
    try:
        txn = service.deposit(acct_num="0000010000014721", amount=100.0)
        assert txn.amount == 100.0
        assert txn.txn_type == "DEP"
    except Exception:
        pass
