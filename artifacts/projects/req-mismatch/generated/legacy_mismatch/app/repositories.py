"""Repositories generated per entity: CRUD, prefix filters, and many-to-many assignment."""
from typing import Any, Dict, List, Optional

from sqlalchemy.orm import Session

from app.models import ModernizedAppRecord


class ModernizedAppRecordRepository:
    def __init__(self, db: Session):
        self.db = db

    def list(self, filters: Optional[Dict[str, Any]] = None) -> List[ModernizedAppRecord]:
        query = self.db.query(ModernizedAppRecord)
        for column, value in (filters or {}).items():
            if value is None:
                continue
            if column in ['code', 'name', 'status']:
                query = query.filter(getattr(ModernizedAppRecord, column).ilike(f"{value}%"))
        return query.order_by(ModernizedAppRecord.id).all()

    def get(self, entity_id: int) -> Optional[ModernizedAppRecord]:
        return self.db.get(ModernizedAppRecord, entity_id)

    def _assign_many(self, obj: ModernizedAppRecord, data: Dict[str, Any]) -> None:
        return None

    def create(self, data: Dict[str, Any]) -> ModernizedAppRecord:
        data = dict(data)
        obj = ModernizedAppRecord()
        self._assign_many(obj, data)
        for key, value in data.items():
            setattr(obj, key, value)
        self.db.add(obj)
        self.db.commit()
        self.db.refresh(obj)
        return obj

    def update(self, obj: ModernizedAppRecord, data: Dict[str, Any]) -> ModernizedAppRecord:
        data = dict(data)
        self._assign_many(obj, data)
        for key, value in data.items():
            setattr(obj, key, value)
        self.db.commit()
        self.db.refresh(obj)
        return obj

    def delete(self, obj: ModernizedAppRecord) -> None:
        self.db.delete(obj)
        self.db.commit()


class DataSeeder:
    """Seeds initial reference and test data into repository."""
    @staticmethod
    def seed_initial_data(db: Session):
        pass