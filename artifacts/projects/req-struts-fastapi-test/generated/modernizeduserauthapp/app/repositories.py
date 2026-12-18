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
class GenericRepository:
    """Generic repository for entity persistence."""

    def __init__(self, db: Session, model_class):
        self.db = db
        self.model_class = model_class

    def get_by_id(self, entity_id: int):
        return self.db.query(self.model_class).filter(self.model_class.id == entity_id).first()

    def list_all(self):
        return self.db.query(self.model_class).all()

    def create(self, data: dict):
        entity = self.model_class(**data)
        self.db.add(entity)
        self.db.commit()
        self.db.refresh(entity)
        return entity


class DataSeeder:
    @staticmethod
    def seed_initial_data(db: Session):
        pass