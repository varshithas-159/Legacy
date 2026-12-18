"""
Pydantic Schemas for Request/Response Validation.
Direct conversion of legacy FormBeans, ActionForms, and Data Transfer Objects.
"""
from typing import Optional, List, Dict, Any
from datetime import datetime
from pydantic import BaseModel, Field


class CustomerBase(BaseModel):
    cif_id: str = Field(..., description="Customer Information File ID")
    last_name: str = Field(..., description="Last name or corporate entity name")
    first_name: Optional[str] = Field(None, description="First name")
    middle_initial: Optional[str] = Field(None, description="Middle initial")
    tax_id: Optional[str] = Field(None, description="Masked Tax ID")
    tax_id_type: Optional[str] = Field(default="S", description="Tax ID Type: S=SSN, E=EIN, I=ITIN")
    email: Optional[str] = Field(None, description="Customer email address")
    phone_primary: Optional[str] = Field(None, description="Primary phone number")
    addr_line1: Optional[str] = Field(None, description="Address line 1")
    city: Optional[str] = Field(None, description="City")
    state: Optional[str] = Field(None, description="State code")
    zip: Optional[str] = Field(None, description="ZIP code")
    country: str = Field(default="USA", description="Country code")
    kyc_status: str = Field(default="V", description="KYC Status: V=Verified, P=Pending, X=Expired")
    aml_risk: str = Field(default="L", description="AML Risk Rating: L=Low, M=Medium, H=High, P=Prohibited")
    segment: str = Field(default="RT", description="Segment: RT=Retail, PB=Private, WM=Wealth, CB=Commercial")
    status: str = Field(default="AC", description="Status: AC=Active, IN=Inactive, DC=Deceased")


class CustomerCreate(CustomerBase):
    pass


class CustomerResponse(CustomerBase):
    id: Optional[int] = None
    open_date: Optional[str] = None
    maint_date: Optional[str] = None
    maint_user: Optional[str] = "SYSTEM"

    class Config:
        from_attributes = True


class AccountBase(BaseModel):
    acct_num: str = Field(..., description="16-digit Account Number")
    cif_id: str = Field(..., description="Associated Customer CIF ID")
    prod_code: str = Field(..., description="Product Code (DDA1, DDA2, SAV1, MMA1, CD01, COM1)")
    prod_desc: Optional[str] = Field(None, description="Product description")
    status: str = Field(default="AC", description="Status: AC=Active, DO=Dormant, CL=Closed, FZ=Frozen")
    currency: str = Field(default="USD", description="Currency code")
    od_limit: float = Field(default=0.0, description="Overdraft limit")
    credit_limit: float = Field(default=0.0, description="Credit limit")
    int_rate: float = Field(default=0.0, description="Interest rate")
    restrict_cd: Optional[str] = Field(default="", description="Restriction code: ND=No Debit, NC=No Credit")


class AccountCreate(AccountBase):
    initial_deposit: float = Field(default=0.0, ge=0.0, description="Initial deposit amount")


class AccountResponse(AccountBase):
    id: Optional[int] = None
    ledger_bal: float = Field(default=0.0, description="Ledger balance")
    avail_bal: float = Field(default=0.0, description="Available balance")
    hold_bal: float = Field(default=0.0, description="Hold balance")
    regd_ctr: int = Field(default=0, description="Regulation D withdrawal counter")
    last_activity_dt: Optional[str] = None

    class Config:
        from_attributes = True


class DepositRequest(BaseModel):
    """Deposit operation input schema."""
    amount: float = Field(..., gt=0, description="Deposit amount (must be positive)")
    channel: str = Field(default="ONL", description="Transaction channel (ONL, BRN, ATM, ACH)")
    description: Optional[str] = Field(default="ONLINE DEPOSIT", description="Transaction description")


class WithdrawRequest(BaseModel):
    """Withdrawal operation input schema."""
    amount: float = Field(..., gt=0, description="Withdrawal amount (must be positive)")
    channel: str = Field(default="ONL", description="Transaction channel (ONL, BRN, ATM, ACH)")
    description: Optional[str] = Field(default="ONLINE WITHDRAWAL", description="Transaction description")


class TransferRequest(BaseModel):
    """Account-to-account transfer input schema."""
    from_account: str = Field(..., min_length=1, description="Source account number")
    to_account: str = Field(..., min_length=1, description="Destination account number")
    amount: float = Field(..., gt=0, description="Transfer amount (must be positive)")


class MonthlyFeeRequest(BaseModel):
    """Batch fee sweep request."""
    fee_amount: float = Field(default=12.50, gt=0, description="Monthly fee amount")


class TransactionResponse(BaseModel):
    """Transaction journal entry response."""
    id: Optional[int] = None
    txn_id: str
    seq_num: str
    acct_num: str
    cif_id: Optional[str] = None
    post_dt: str
    txn_type: str
    dr_cr: str
    amount: float
    run_bal: float
    channel: Optional[str] = "ONL"
    description: str
    status: str = "P"

    class Config:
        from_attributes = True
class CustomerRecordBase(BaseModel):
    pass


class CustomerRecordCreate(CustomerRecordBase):
    pass


class CustomerRecordResponse(CustomerRecordBase):
    id: int
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class TransactionLogBase(BaseModel):
    pass


class TransactionLogCreate(TransactionLogBase):
    pass


class TransactionLogResponse(TransactionLogBase):
    id: int
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class AccountMasterBase(BaseModel):
    pass


class AccountMasterCreate(AccountMasterBase):
    pass


class AccountMasterResponse(AccountMasterBase):
    id: int
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True