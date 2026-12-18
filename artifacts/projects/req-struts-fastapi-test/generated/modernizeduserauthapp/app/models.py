"""
SQLAlchemy ORM Data Models.
Preserves legacy database schemas, tables, columns, constraints, and relationships.
"""
from datetime import datetime
from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    Numeric,
    Boolean,
    DateTime,
    Text,
    ForeignKey,
    Index,
)
from sqlalchemy.orm import relationship

from app.database import Base


class User(Base):
    """Core user account entity supporting registration and authentication."""
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
    password = Column(String(255), nullable=False)
    email = Column(String(100), nullable=True)
    roles = Column(String(100), default="SIE", nullable=False)
    status = Column(String(20), default="ACTIVE", nullable=False)
    created_at = Column(String(20), default=lambda: datetime.utcnow().strftime("%Y%m%d%H%M%S"))
    last_login = Column(String(20), nullable=True)


class UserSession(Base):
    """Active authenticated security context representing security principal & roles."""
    __tablename__ = "user_sessions"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    session_token = Column(String(64), unique=True, nullable=False, index=True)
    username = Column(String(50), nullable=False)
    principal_name = Column(String(50), nullable=False)
    roles = Column(String(100), default="SIE", nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(String(20), default=lambda: datetime.utcnow().strftime("%Y%m%d%H%M%S"))