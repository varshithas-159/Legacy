"""Service layer per entity. Delegates to repositories; holds the place for source business rules."""
from typing import Any, Dict, List, Optional

from sqlalchemy.orm import Session

from app.models import BankingCoreRecord
from app.repositories import BankingCoreRecordRepository

"""
Preserved Legacy Business Rules:
- {'id': 'BR_01', 'description': 'Calculate interest'}
- [BR_01] Calculate interest
"""

class BankingCoreRecordService:
    def __init__(self, db: Session):
        self.repo = BankingCoreRecordRepository(db)

    def list(self, filters: Optional[Dict[str, Any]] = None) -> List[BankingCoreRecord]:
        return self.repo.list(filters)

    def get(self, entity_id: int) -> Optional[BankingCoreRecord]:
        return self.repo.get(entity_id)

    def create(self, data: Dict[str, Any]) -> BankingCoreRecord:
        return self.repo.create(data)

    def update(self, obj: BankingCoreRecord, data: Dict[str, Any]) -> BankingCoreRecord:
        return self.repo.update(obj, data)

    def delete(self, obj: BankingCoreRecord) -> None:
        self.repo.delete(obj)