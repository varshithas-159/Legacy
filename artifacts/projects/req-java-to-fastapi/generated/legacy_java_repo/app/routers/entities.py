"""Routes generated from the source entity graph (top-level CRUD and parent-nested CRUD)."""
from typing import Optional, List

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import ModernizedAppRecord
from app.schemas import ModernizedAppRecordCreate, ModernizedAppRecordUpdate, ModernizedAppRecordResponse
from app.services import ModernizedAppRecordService

router = APIRouter()

@router.get("/modernizedapp_records", response_model=List[ModernizedAppRecordResponse], tags=["ModernizedAppRecord"])
def list_modernizedapp_records(db: Session = Depends(get_db), code: Optional[str] = Query(None, alias="code"), name: Optional[str] = Query(None, alias="name"), status: Optional[str] = Query(None, alias="status")):
    return ModernizedAppRecordService(db).list({"code": code, "name": name, "status": status})


@router.post("/modernizedapp_records", response_model=ModernizedAppRecordResponse, status_code=201, tags=["ModernizedAppRecord"])
def create_modernized_app_record(data: ModernizedAppRecordCreate, db: Session = Depends(get_db)):
    return ModernizedAppRecordService(db).create(data.model_dump())


@router.get("/modernizedapp_records/{id}", response_model=ModernizedAppRecordResponse, tags=["ModernizedAppRecord"])
def get_modernized_app_record(id: int, db: Session = Depends(get_db)):
    obj = ModernizedAppRecordService(db).get(id)
    if obj is None:
        raise HTTPException(status_code=404, detail="ModernizedAppRecord not found")
    return obj


@router.put("/modernizedapp_records/{id}", response_model=ModernizedAppRecordResponse, tags=["ModernizedAppRecord"])
def update_modernized_app_record(id: int, data: ModernizedAppRecordUpdate, db: Session = Depends(get_db)):
    service = ModernizedAppRecordService(db)
    obj = service.get(id)
    if obj is None:
        raise HTTPException(status_code=404, detail="ModernizedAppRecord not found")
    return service.update(obj, data.model_dump())


@router.delete("/modernizedapp_records/{id}", status_code=204, tags=["ModernizedAppRecord"])
def delete_modernized_app_record(id: int, db: Session = Depends(get_db)):
    service = ModernizedAppRecordService(db)
    obj = service.get(id)
    if obj is None:
        raise HTTPException(status_code=404, detail="ModernizedAppRecord not found")
    service.delete(obj)


# Discovered and Operation Endpoints
@router.get("/modernizedapp_records/{code}", tags=["Operations"])
def get_modernizedapp_records__code_0(db: Session = Depends(get_db)):
    return {"status": "success", "operation": "get_modernizedapprecord"}


@router.get("/modernizedapp_records", tags=["Operations"])
def get_modernizedapp_records_1(db: Session = Depends(get_db)):
    return {"status": "success", "operation": "list_modernizedapp_records"}


@router.post("/modernizedapp_records", tags=["Operations"])
def post_modernizedapp_records_2(db: Session = Depends(get_db)):
    return {"status": "success", "operation": "create_modernizedapprecord"}