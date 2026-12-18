"""Pydantic request and response schemas generated from the source entities."""
from datetime import date as Date, datetime as DateTime
from typing import List, Optional

from pydantic import BaseModel, ConfigDict, Field

class BankingCoreRecordBase(BaseModel):
    code: str = Field(..., max_length=50)
    name: str = Field(..., max_length=150)
    status: Optional[str] = Field(None, max_length=30)


class BankingCoreRecordCreate(BankingCoreRecordBase):
    pass


class BankingCoreRecordUpdate(BankingCoreRecordBase):
    pass


class BankingCoreRecordResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    code: Optional[str] = None
    name: Optional[str] = None
    status: Optional[str] = None