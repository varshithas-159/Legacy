from django.contrib import admin
from . import models


try:
    if hasattr(models, 'Owner'):
        admin.site.register(models.Owner)
except Exception:
    pass
try:
    if hasattr(models, 'Pet'):
        admin.site.register(models.Pet)
except Exception:
    pass
try:
    if hasattr(models, 'PetType'):
        admin.site.register(models.PetType)
except Exception:
    pass
try:
    if hasattr(models, 'Visit'):
        admin.site.register(models.Visit)
except Exception:
    pass
try:
    if hasattr(models, 'Specialty'):
        admin.site.register(models.Specialty)
except Exception:
    pass
try:
    if hasattr(models, 'Vet'):
        admin.site.register(models.Vet)
except Exception:
    pass