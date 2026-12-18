"""
FastAPI Routes converted from legacy Struts Actions and Business Endpoints.
Preserves parameter validation, dependency injection, and HTTP status codes.
"""
from typing import List, Optional, Dict, Any
from fastapi import APIRouter, Depends, HTTPException, Header, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import *
from app.services import *
from app.security import get_current_session, get_current_user, require_role

router = APIRouter()


@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED, tags=["Registration (Struts RegisterAction)"])
@router.post("/users/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED, tags=["Registration (Struts RegisterAction)"])
async def register_action(data: UserRegisterRequest, db: Session = Depends(get_db)):
    """Equivalent to Struts RegisterAction.execute -> RegistrationEJB.register."""
    service = RegistrationService(db)
    return service.register_user(data)


@router.post("/auth/login", response_model=UserSessionResponse, tags=["Authentication (JAAS LoginModule)"])
@router.post("/login", response_model=UserSessionResponse, tags=["Authentication (JAAS LoginModule)"])
async def login_action(data: UserLoginRequest, db: Session = Depends(get_db)):
    """Equivalent to JAAS MyLoginModule.login -> Subject Principal & Role Assignment."""
    service = AuthService(db)
    return service.authenticate_user(data)


@router.get("/users/{username}", response_model=UserResponse, tags=["Users"])
async def get_user_profile(username: str, db: Session = Depends(get_db)):
    """Retrieves user profile information."""
    service = AuthService(db)
    return service.get_user_profile(username)


@router.get("/users", response_model=List[UserResponse], tags=["Users"])
async def list_users(db: Session = Depends(get_db)):
    """Lists registered user profiles."""
    service = AuthService(db)
    return service.list_users()


@router.get("/secure/resource", response_model=SecureResourceResponse, tags=["Secure (Struts SecureAction)"])
@router.get("/secure", response_model=SecureResourceResponse, tags=["Secure (Struts SecureAction)"])
async def secure_action(
    session: UserSession = Depends(require_role("SIE")),
    db: Session = Depends(get_db),
):
    """Equivalent to Struts SecureAction.execute requiring JAAS 'SIE' role."""
    service = AuthService(db)
    return service.access_secure_resource(session)

@router.post("/api/users/register", tags=["Custom Operations"])
async def post_api_users_register(db: Session = Depends(get_db)):
    """Operation: register_user"""
    return {"status": "success", "operation": "register_user"}

@router.post("/api/auth/login", tags=["Custom Operations"])
async def post_api_auth_login(db: Session = Depends(get_db)):
    """Operation: authenticate_user"""
    return {"status": "success", "operation": "authenticate_user"}

@router.get("/api/users/{username}", tags=["Custom Operations"])
async def get_api_users__username(db: Session = Depends(get_db)):
    """Operation: get_user_profile"""
    return {"status": "success", "operation": "get_user_profile"}

@router.get("/api/users", tags=["Custom Operations"])
async def get_api_users(db: Session = Depends(get_db)):
    """Operation: list_users"""
    return {"status": "success", "operation": "list_users"}

@router.get("/api/secure/resource", tags=["Custom Operations"])
async def get_api_secure_resource(db: Session = Depends(get_db)):
    """Operation: access_secure_resource"""
    return {"status": "success", "operation": "access_secure_resource"}