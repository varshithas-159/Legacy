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


class Customer(Base):
    """Customer Master Record (CUSTMSTR)."""
    __tablename__ = "custmstr"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    cif_id = Column(String(10), unique=True, nullable=False, index=True)
    tax_id_type = Column(String(1), default="S")
    tax_id = Column(String(11), nullable=True)
    last_name = Column(String(25), nullable=False)
    first_name = Column(String(20), nullable=True)
    middle_initial = Column(String(1), nullable=True)
    suffix = Column(String(4), nullable=True)
    addr_line1 = Column(String(30), nullable=True)
    addr_line2 = Column(String(30), nullable=True)
    city = Column(String(20), nullable=True)
    state = Column(String(2), nullable=True)
    zip = Column(String(5), nullable=True)
    zip4 = Column(String(4), nullable=True)
    country = Column(String(3), default="USA")
    phone_primary = Column(String(12), nullable=True)
    phone_alt = Column(String(12), nullable=True)
    email = Column(String(40), nullable=True)
    kyc_status = Column(String(1), default="V")
    kyc_date = Column(String(8), nullable=True)
    aml_risk = Column(String(1), default="L")
    cra_code = Column(String(2), nullable=True)
    rel_officer = Column(String(6), nullable=True)
    segment = Column(String(2), default="RT")
    status = Column(String(2), default="AC")
    open_date = Column(String(8), nullable=True)
    maint_date = Column(String(8), nullable=True)
    maint_user = Column(String(8), default="SYSTEM")


class Account(Base):
    """Account Master Record (ACCTMSTR)."""
    __tablename__ = "acctmstr"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    acct_num = Column(String(16), unique=True, nullable=False, index=True)
    cif_id = Column(String(10), ForeignKey("custmstr.cif_id"), nullable=False, index=True)
    prod_code = Column(String(4), nullable=False)
    prod_desc = Column(String(20), nullable=True)
    status = Column(String(2), default="AC")
    open_dt = Column(String(8), nullable=True)
    close_dt = Column(String(8), nullable=True)
    ledger_bal = Column(Float, default=0.0)
    avail_bal = Column(Float, default=0.0)
    hold_bal = Column(Float, default=0.0)
    uncoll_bal = Column(Float, default=0.0)
    od_limit = Column(Float, default=0.0)
    credit_limit = Column(Float, default=0.0)
    int_rate = Column(Float, default=0.0)
    int_accrued = Column(Float, default=0.0)
    int_ytd = Column(Float, default=0.0)
    int_prior_yr = Column(Float, default=0.0)
    int_last_calc = Column(String(8), nullable=True)
    maturity_dt = Column(String(8), nullable=True)
    cost_center = Column(String(6), nullable=True)
    gl_acct = Column(String(10), nullable=True)
    officer = Column(String(6), nullable=True)
    currency = Column(String(3), default="USD")
    stmt_cycle = Column(String(2), default="MO")
    stmt_last_dt = Column(String(8), nullable=True)
    restrict_cd = Column(String(2), default="")
    regd_ctr = Column(Integer, default=0)
    tax_rptg = Column(String(1), default="Y")
    branch = Column(String(6), nullable=True)
    last_activity_dt = Column(String(8), nullable=True)
    maint_dt = Column(String(8), nullable=True)
    maint_user = Column(String(8), default="SYSTEM")


class Transaction(Base):
    """Transaction Journal Record (TXNJRNL)."""
    __tablename__ = "txnjrnl"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    txn_id = Column(String(64), unique=True, nullable=False, index=True)
    seq_num = Column(String(12), nullable=False)
    acct_num = Column(String(16), ForeignKey("acctmstr.acct_num"), nullable=False, index=True)
    cif_id = Column(String(10), nullable=True)
    eff_dt = Column(String(8), nullable=True)
    post_dt = Column(String(8), nullable=False)
    post_time = Column(String(6), nullable=True)
    txn_type = Column(String(3), nullable=False)
    dr_cr = Column(String(1), nullable=False)
    amount = Column(Float, nullable=False)
    run_bal = Column(Float, nullable=False)
    channel = Column(String(3), default="ONL")
    teller_id = Column(String(6), nullable=True)
    terminal_id = Column(String(8), nullable=True)
    auth_code = Column(String(6), nullable=True)
    ref_num = Column(String(20), nullable=True)
    description = Column(String(40), nullable=False)
    batch_num = Column(String(8), nullable=True)
    cycle_num = Column(String(4), nullable=True)
    gl_dr_acct = Column(String(10), nullable=True)
    gl_cr_acct = Column(String(10), nullable=True)
    rev_flag = Column(String(1), nullable=True)
    rev_orig_seq = Column(String(12), nullable=True)
    status = Column(String(1), default="P")
class CustomerRecord(Base):
    __tablename__ = "customer_record"
    __table_args__ = {'extend_existing': True}

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class TransactionLog(Base):
    __tablename__ = "transaction_log"
    __table_args__ = {'extend_existing': True}

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class AccountMaster(Base):
    __tablename__ = "account_master"
    __table_args__ = {'extend_existing': True}

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)