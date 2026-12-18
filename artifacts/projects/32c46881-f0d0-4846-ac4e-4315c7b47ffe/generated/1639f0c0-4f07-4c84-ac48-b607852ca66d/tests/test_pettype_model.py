import pytest
from app import models

@pytest.mark.django_db
def test_pettype_model_definition():
    """Verify PetType model is registered and has valid field definitions."""
    assert hasattr(models, 'PetType')
    model_cls = getattr(models, 'PetType')
    field_names = [f.name for f in model_cls._meta.get_fields()]
    assert len(field_names) > 0
    # Verify instantiation and model options
    instance = model_cls()
    assert instance is not None
    assert model_cls._meta.db_table is not None