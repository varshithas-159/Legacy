from django.contrib import admin
from . import models


try:
    if hasattr(models, 'ACCOUNTMASTER'):
        admin.site.register(models.ACCOUNTMASTER)
except Exception:
    pass
try:
    if hasattr(models, 'TRANSACTIONLOG'):
        admin.site.register(models.TRANSACTIONLOG)
except Exception:
    pass
try:
    if hasattr(models, 'ModernizedAppRecord'):
        admin.site.register(models.ModernizedAppRecord)
except Exception:
    pass