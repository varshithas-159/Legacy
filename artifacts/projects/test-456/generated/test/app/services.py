"""Service layer per entity. Delegates to repositories; holds the place for source business rules."""
from typing import Any, Dict, List, Optional

from sqlalchemy.orm import Session

from app.models import ModernizedAppRecord
from app.repositories import ModernizedAppRecordRepository

"""
Preserved Legacy Business Rules:
- {'rule': 'Process orders', 'implementation': 'OrderService'}
- Process orders
"""

class ModernizedAppRecordService:
    def __init__(self, db: Session):
        self.repo = ModernizedAppRecordRepository(db)

    def list(self, filters: Optional[Dict[str, Any]] = None) -> List[ModernizedAppRecord]:
        return self.repo.list(filters)

    def get(self, entity_id: int) -> Optional[ModernizedAppRecord]:
        return self.repo.get(entity_id)

    def create(self, data: Dict[str, Any]) -> ModernizedAppRecord:
        return self.repo.create(data)

    def update(self, obj: ModernizedAppRecord, data: Dict[str, Any]) -> ModernizedAppRecord:
        return self.repo.update(obj, data)

    def delete(self, obj: ModernizedAppRecord) -> None:
        self.repo.delete(obj)