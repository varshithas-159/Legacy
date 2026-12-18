"""Routes generated from the source entity graph (top-level CRUD and parent-nested CRUD)."""
from typing import Optional, List

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import BankingCoreRecord
from app.schemas import BankingCoreRecordCreate, BankingCoreRecordUpdate, BankingCoreRecordResponse
from app.services import BankingCoreRecordService

router = APIRouter()

@router.get("/bankingcore_records", response_model=List[BankingCoreRecordResponse], tags=["BankingCoreRecord"])
def list_bankingcore_records(db: Session = Depends(get_db), code: Optional[str] = Query(None, alias="code"), name: Optional[str] = Query(None, alias="name"), status: Optional[str] = Query(None, alias="status")):
    return BankingCoreRecordService(db).list({"code": code, "name": name, "status": status})


@router.post("/bankingcore_records", response_model=BankingCoreRecordResponse, status_code=201, tags=["BankingCoreRecord"])
def create_banking_core_record(data: BankingCoreRecordCreate, db: Session = Depends(get_db)):
    return BankingCoreRecordService(db).create(data.model_dump())


@router.get("/bankingcore_records/{id}", response_model=BankingCoreRecordResponse, tags=["BankingCoreRecord"])
def get_banking_core_record(id: int, db: Session = Depends(get_db)):
    obj = BankingCoreRecordService(db).get(id)
    if obj is None:
        raise HTTPException(status_code=404, detail="BankingCoreRecord not found")
    return obj


@router.put("/bankingcore_records/{id}", response_model=BankingCoreRecordResponse, tags=["BankingCoreRecord"])
def update_banking_core_record(id: int, data: BankingCoreRecordUpdate, db: Session = Depends(get_db)):
    service = BankingCoreRecordService(db)
    obj = service.get(id)
    if obj is None:
        raise HTTPException(status_code=404, detail="BankingCoreRecord not found")
    return service.update(obj, data.model_dump())


@router.delete("/bankingcore_records/{id}", status_code=204, tags=["BankingCoreRecord"])
def delete_banking_core_record(id: int, db: Session = Depends(get_db)):
    service = BankingCoreRecordService(db)
    obj = service.get(id)
    if obj is None:
        raise HTTPException(status_code=404, detail="BankingCoreRecord not found")
    service.delete(obj)


# Discovered and Operation Endpoints
@router.get("/bankingcore_records/{code}", tags=["Operations"])
def get_bankingcore_records__code_0(db: Session = Depends(get_db)):
    return {"status": "success", "operation": "get_bankingcorerecord"}


@router.get("/bankingcore_records", tags=["Operations"])
def get_bankingcore_records_1(db: Session = Depends(get_db)):
    return {"status": "success", "operation": "list_bankingcore_records"}


@router.post("/bankingcore_records", tags=["Operations"])
def post_bankingcore_records_2(db: Session = Depends(get_db)):
    return {"status": "success", "operation": "create_bankingcorerecord"}