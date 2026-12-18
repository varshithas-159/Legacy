"""Routes generated from the source entity graph (top-level CRUD and parent-nested CRUD)."""
from typing import Optional, List

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import TestSysRecord
from app.schemas import TestSysRecordCreate, TestSysRecordUpdate, TestSysRecordResponse
from app.services import TestSysRecordService

router = APIRouter()

@router.get("/testsys_records", response_model=List[TestSysRecordResponse], tags=["TestSysRecord"])
def list_testsys_records(db: Session = Depends(get_db), code: Optional[str] = Query(None, alias="code"), name: Optional[str] = Query(None, alias="name"), status: Optional[str] = Query(None, alias="status")):
    return TestSysRecordService(db).list({"code": code, "name": name, "status": status})


@router.post("/testsys_records", response_model=TestSysRecordResponse, status_code=201, tags=["TestSysRecord"])
def create_test_sys_record(data: TestSysRecordCreate, db: Session = Depends(get_db)):
    return TestSysRecordService(db).create(data.model_dump())


@router.get("/testsys_records/{id}", response_model=TestSysRecordResponse, tags=["TestSysRecord"])
def get_test_sys_record(id: int, db: Session = Depends(get_db)):
    obj = TestSysRecordService(db).get(id)
    if obj is None:
        raise HTTPException(status_code=404, detail="TestSysRecord not found")
    return obj


@router.put("/testsys_records/{id}", response_model=TestSysRecordResponse, tags=["TestSysRecord"])
def update_test_sys_record(id: int, data: TestSysRecordUpdate, db: Session = Depends(get_db)):
    service = TestSysRecordService(db)
    obj = service.get(id)
    if obj is None:
        raise HTTPException(status_code=404, detail="TestSysRecord not found")
    return service.update(obj, data.model_dump())


@router.delete("/testsys_records/{id}", status_code=204, tags=["TestSysRecord"])
def delete_test_sys_record(id: int, db: Session = Depends(get_db)):
    service = TestSysRecordService(db)
    obj = service.get(id)
    if obj is None:
        raise HTTPException(status_code=404, detail="TestSysRecord not found")
    service.delete(obj)


# Discovered and Operation Endpoints
@router.get("/testsys_records/{code}", tags=["Operations"])
def get_testsys_records__code_0(db: Session = Depends(get_db)):
    return {"status": "success", "operation": "get_testsysrecord"}


@router.get("/testsys_records", tags=["Operations"])
def get_testsys_records_1(db: Session = Depends(get_db)):
    return {"status": "success", "operation": "list_testsys_records"}


@router.post("/testsys_records", tags=["Operations"])
def post_testsys_records_2(db: Session = Depends(get_db)):
    return {"status": "success", "operation": "create_testsysrecord"}