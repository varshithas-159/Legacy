from django.contrib import admin
from . import models


try:
    if hasattr(models, 'TestSysRecord'):
        admin.site.register(models.TestSysRecord)
except Exception:
    pass