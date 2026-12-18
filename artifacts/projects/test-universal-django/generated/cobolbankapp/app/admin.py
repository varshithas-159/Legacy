from django.contrib import admin
from . import models


try:
    if hasattr(models, 'CustomerRecord'):
        admin.site.register(models.CustomerRecord)
except Exception:
    pass
try:
    if hasattr(models, 'TransactionLog'):
        admin.site.register(models.TransactionLog)
except Exception:
    pass
try:
    if hasattr(models, 'AccountMaster'):
        admin.site.register(models.AccountMaster)
except Exception:
    pass
try:
    if hasattr(models, 'Customer'):
        admin.site.register(models.Customer)
except Exception:
    pass
try:
    if hasattr(models, 'Account'):
        admin.site.register(models.Account)
except Exception:
    pass
try:
    if hasattr(models, 'Transaction'):
        admin.site.register(models.Transaction)
except Exception:
    pass