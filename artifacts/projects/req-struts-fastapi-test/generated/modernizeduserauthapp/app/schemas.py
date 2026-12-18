"""
Pydantic Schemas for Request/Response Validation.
Direct conversion of legacy FormBeans, ActionForms, and Data Transfer Objects.
"""
from typing import Optional, List, Dict, Any
from datetime import datetime
from pydantic import BaseModel, Field


class UserRegisterRequest(BaseModel):
    """Converted from RegisterAction FormBean (RegistrationBean)."""
    username: str = Field(..., min_length=1, max_length=50, description="Unique login name")
    password: str = Field(..., min_length=1, max_length=100, description="User password")
    email: Optional[str] = Field(None, max_length=100, description="Email address")


class UserLoginRequest(BaseModel):
    """Converted from JAAS LoginForm / CallbackHandler."""
    username: str = Field(..., min_length=1, description="Username")
    password: str = Field(..., min_length=1, description="Password")


class UserResponse(BaseModel):
    """User profile response model."""
    id: int
    username: str
    email: Optional[str] = None
    roles: str = "SIE"
    status: str = "ACTIVE"
    created_at: Optional[str] = None
    last_login: Optional[str] = None

    class Config:
        from_attributes = True


class UserSessionResponse(BaseModel):
    """Authenticated JAAS Security Context response."""
    id: Optional[int] = None
    session_token: str
    username: str
    principal_name: str
    roles: str = "SIE"
    is_active: bool = True
    created_at: Optional[str] = None

    class Config:
        from_attributes = True


class SecureResourceResponse(BaseModel):
    """Response from protected enterprise resource (SecureAction)."""
    status: str
    message: str
    principal: str
    roles: str
    access_time: Optional[str] = None
class UsersBase(BaseModel):
    pass


class UsersCreate(UsersBase):
    pass


class UsersResponse(UsersBase):
    id: int
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class UserSessionsBase(BaseModel):
    pass


class UserSessionsCreate(UserSessionsBase):
    pass


class UserSessionsResponse(UserSessionsBase):
    id: int
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True