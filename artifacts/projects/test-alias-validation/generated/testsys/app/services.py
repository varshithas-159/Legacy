from decimal import Decimal, ROUND_HALF_UP
from typing import Any, Dict, List, Optional
from django.core.exceptions import ValidationError
from django.db import transaction

from .models import *


"""
Preserved Legacy Business Rules:
- {'id': 'BR_1', 'description': 'Validate account'}
- [BR_1] Validate account
"""

class CustomDomainServiceService:
    """
    CUSTOM_DOMAIN business service
    """

    def __init__(self):
        pass

    def get_testsysrecord(self, **kwargs):
        """
        Retrieve TestSysRecord details by code
        """
        pk = kwargs.get('id') or kwargs.get('pk')
        if pk:
            return TestSysRecord.objects.filter(pk=pk).first()
        return list(TestSysRecord.objects.all()[:100])

    def list_testsys_records(self, **kwargs):
        """
        List all TestSysRecord records
        """
        return {"status": "success", "operation": "list_testsys_records", "params": kwargs}

    def create_testsysrecord(self, **kwargs):
        """
        Create a new TestSysRecord record
        """
        instance = TestSysRecord(**kwargs)
        instance.save()
        return instance


class TestSysRecordService:
    """
    Business operations and persistence service for TestSysRecord.
    Preserves data validation, lookup rules, and transactional workflows.
    """

    def list(self, limit: int = 100, offset: int = 0, **filters) -> List[TestSysRecord]:
        """Retrieve a paginated list of TestSysRecord instances."""
        clean_filters = {k: v for k, v in filters.items() if v is not None}
        return list(TestSysRecord.objects.filter(**clean_filters)[offset:offset + limit])

    def get_by_id(self, pk: Any) -> Optional[TestSysRecord]:
        """Retrieve TestSysRecord by primary key."""
        return TestSysRecord.objects.filter(pk=pk).first()

    @transaction.atomic
    def create(self, **data) -> TestSysRecord:
        """Create a new TestSysRecord instance with validation."""
        instance = TestSysRecord(**data)
        instance.full_clean()
        instance.save()
        return instance

    @transaction.atomic
    def update(self, pk: Any, **data) -> Optional[TestSysRecord]:
        """Update an existing TestSysRecord instance."""
        instance = self.get_by_id(pk)
        if not instance:
            return None
        for key, value in data.items():
            if hasattr(instance, key):
                setattr(instance, key, value)
        instance.full_clean()
        instance.save()
        return instance

    @transaction.atomic
    def delete(self, pk: Any) -> bool:
        """Delete an existing TestSysRecord instance."""
        instance = self.get_by_id(pk)
        if instance:
            instance.delete()
            return True
        return False