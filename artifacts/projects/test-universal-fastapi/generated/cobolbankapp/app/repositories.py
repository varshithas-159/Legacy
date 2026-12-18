"""
SQLAlchemy Repositories converting legacy DAOs & data store interactions.
Provides transaction management, querying, and pre-seeded production sample data.
"""
import uuid
from typing import List, Optional, Dict, Any
from datetime import datetime
from sqlalchemy.orm import Session

from app.models import *


class UserRepository:
    """Repository managing User records (converting legacy User DAO)."""

    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, user_id: int) -> Optional[User]:
        return self.db.query(User).filter(User.id == user_id).first()

    def get_by_username(self, username: str) -> Optional[User]:
        return self.db.query(User).filter(User.username == username).first()

    def list_all(self) -> List[User]:
        return self.db.query(User).filter(User.status == "ACTIVE").all()

    def create_user(self, username: str, password: str, email: Optional[str] = None, roles: str = "SIE") -> User:
        user = User(
            username=username,
            password=password,
            email=email,
            roles=roles,
            status="ACTIVE",
            created_at=datetime.utcnow().strftime("%Y%m%d%H%M%S"),
        )
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user


class UserSessionRepository:
    """Repository managing JAAS security sessions."""

    def __init__(self, db: Session):
        self.db = db

    def create_session(self, username: str, principal_name: str, roles: str = "SIE") -> UserSession:
        token = f"sess_{uuid.uuid4().hex}"
        session = UserSession(
            session_token=token,
            username=username,
            principal_name=principal_name,
            roles=roles,
            is_active=True,
            created_at=datetime.utcnow().strftime("%Y%m%d%H%M%S"),
        )
        self.db.add(session)
        self.db.commit()
        self.db.refresh(session)
        return session

    def get_by_token(self, token: str) -> Optional[UserSession]:
        return self.db.query(UserSession).filter(
            UserSession.session_token == token,
            UserSession.is_active == True
        ).first()

    def invalidate_session(self, token: str) -> bool:
        session = self.get_by_token(token)
        if session:
            session.is_active = False
            self.db.commit()
            return True
        return False


class DataSeeder:
    """Seeds initial reference and test data into repository."""

    @staticmethod
    def seed_initial_data(db: Session):
        if db.query(User).count() == 0:
            admin_user = User(
                username="admin",
                password="password123",
                email="admin@example.com",
                roles="SIE,Admin",
                status="ACTIVE",
                created_at="20240101000000",
            )
            standard_user = User(
                username="user1",
                password="userpass123",
                email="user1@example.com",
                roles="SIE",
                status="ACTIVE",
                created_at="20240215120000",
            )
            db.add_all([admin_user, standard_user])
            db.commit()
class CustomerRepository:
    """Repository for Customer Master Record (CUSTMSTR)."""

    def __init__(self, db: Session):
        self.db = db

    def get_by_cif_id(self, cif_id: str) -> Optional[Customer]:
        return self.db.query(Customer).filter(Customer.cif_id == cif_id).first()

    def list_all(self) -> List[Customer]:
        return self.db.query(Customer).filter(Customer.status == "AC").all()

    def create(self, customer_data: dict) -> Customer:
        customer = Customer(**customer_data)
        self.db.add(customer)
        self.db.commit()
        self.db.refresh(customer)
        return customer


class AccountRepository:
    """Repository for Account Master Record (ACCTMSTR)."""

    def __init__(self, db: Session):
        self.db = db

    def get_by_acct_num(self, acct_num: str) -> Optional[Account]:
        return self.db.query(Account).filter(Account.acct_num == acct_num).first()

    def list_all(self) -> List[Account]:
        return self.db.query(Account).filter(Account.status == "AC").all()

    def create(self, account_data: dict) -> Account:
        account = Account(**account_data)
        self.db.add(account)
        self.db.commit()
        self.db.refresh(account)
        return account


class TransactionRepository:
    """Repository for Transaction Journal Record (TXNJRNL)."""

    def __init__(self, db: Session):
        self.db = db

    def create_transaction(self, txn_data: dict) -> Transaction:
        txn = Transaction(**txn_data)
        self.db.add(txn)
        self.db.commit()
        self.db.refresh(txn)
        return txn

    def get_by_account(self, acct_num: str) -> List[Transaction]:
        return self.db.query(Transaction).filter(Transaction.acct_num == acct_num).order_by(Transaction.id.desc()).all()

    def list_all(self) -> List[Transaction]:
        return self.db.query(Transaction).order_by(Transaction.id.desc()).all()


class DataSeeder:
    """Seeds initial reference and core banking sample data."""

    @staticmethod
    def seed_initial_data(db: Session):
        if db.query(Customer).count() == 0:
            c1 = Customer(
                cif_id="0000000001",
                tax_id_type="S",
                tax_id="***-**-4821",
                last_name="JOHNSON",
                first_name="ROBERT",
                middle_initial="M",
                city="SPRINGFIELD",
                state="IL",
                zip="62704",
                country="USA",
                phone_primary="217-555-0143",
                email="r.johnson@email.com",
                kyc_status="V",
                aml_risk="L",
                segment="RT",
                status="AC",
                open_date="20150320",
                maint_date="20240110",
                maint_user="BATCH01",
            )
            c2 = Customer(
                cif_id="0000000002",
                tax_id_type="S",
                tax_id="***-**-7739",
                last_name="WILLIAMS",
                first_name="PATRICIA",
                middle_initial="A",
                city="CHICAGO",
                state="IL",
                zip="60601",
                country="USA",
                phone_primary="312-555-0287",
                email="pwilliams@chicago.net",
                kyc_status="V",
                aml_risk="L",
                segment="PB",
                status="AC",
                open_date="20180614",
                maint_date="20240201",
                maint_user="BATCH01",
            )
            db.add_all([c1, c2])
            db.commit()

        if db.query(Account).count() == 0:
            a1 = Account(
                acct_num="0000010000014721",
                cif_id="0000000001",
                prod_code="DDA1",
                prod_desc="PREMIER CHECKING",
                status="AC",
                open_dt="20150320",
                ledger_bal=14520.75,
                avail_bal=14520.75,
                od_limit=1000.0,
                int_rate=0.0005,
                restrict_cd="",
                currency="USD",
                last_activity_dt="20240315",
            )
            a2 = Account(
                acct_num="0000020000028914",
                cif_id="0000000002",
                prod_code="SAV1",
                prod_desc="HIGH YIELD SAVINGS",
                status="AC",
                open_dt="20180614",
                ledger_bal=52340.50,
                avail_bal=52340.50,
                od_limit=0.0,
                int_rate=0.0425,
                restrict_cd="",
                currency="USD",
                last_activity_dt="20240310",
            )
            db.add_all([a1, a2])
            db.commit()