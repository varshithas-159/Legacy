from django.contrib import admin
from . import models


try:
    if hasattr(models, 'ModernizedAppRecord'):
        admin.site.register(models.ModernizedAppRecord)
except Exception:
    pass