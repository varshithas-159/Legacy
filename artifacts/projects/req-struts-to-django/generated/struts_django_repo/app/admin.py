from django.contrib import admin
from . import models


try:
    if hasattr(models, 'TRANSFERS'):
        admin.site.register(models.TRANSFERS)
except Exception:
    pass
try:
    if hasattr(models, 'ACCOUNTS'):
        admin.site.register(models.ACCOUNTS)
except Exception:
    pass
try:
    if hasattr(models, 'ModernizedAppRecord'):
        admin.site.register(models.ModernizedAppRecord)
except Exception:
    pass