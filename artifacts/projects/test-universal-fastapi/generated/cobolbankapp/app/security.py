"""
Security and Authentication Dependencies.
Modernized implementation of legacy JAAS Principals, Subject credentials, and Role verification.
"""
from typing import Optional
from fastapi import Depends, Header, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import User, UserSession
from app.repositories import UserSessionRepository, UserRepository


async def get_current_session(
    authorization: Optional[str] = Header(None, alias="Authorization"),
    session_token: Optional[str] = Header(None, alias="X-Session-Token"),
    db: Session = Depends(get_db),
) -> UserSession:
    """Validates session token from Authorization Header or X-Session-Token."""
    token = None
    if authorization:
        if authorization.startswith("Bearer ") or authorization.startswith("Token "):
            token = authorization.split(" ")[1]
        else:
            token = authorization
    elif session_token:
        token = session_token

    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing authentication credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )

    session_repo = UserSessionRepository(db)
    session = session_repo.get_by_token(token)
    if not session or not session.is_active:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired session token",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return session


async def get_current_user(
    session: UserSession = Depends(get_current_session),
    db: Session = Depends(get_db),
) -> User:
    """Retrieves authenticated User record from active session."""
    user_repo = UserRepository(db)
    user = user_repo.get_by_username(session.username)
    if not user or user.status != "ACTIVE":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authenticated user account is inactive or not found",
        )
    return user


def require_role(required_role: str = "SIE"):
    """Dependency verifying the caller possesses the specified legacy security role."""
    async def role_checker(session: UserSession = Depends(get_current_session)) -> UserSession:
        user_roles = [r.strip() for r in (session.roles or "").split(",") if r.strip()]
        if required_role not in user_roles and "Admin" not in user_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Access denied: Required role '{required_role}' not assigned to principal '{session.principal_name}'",
            )
        return session
    return role_checker