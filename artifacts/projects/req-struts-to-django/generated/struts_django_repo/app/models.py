from django.db import models
from django.core.exceptions import ValidationError


class TRANSFERS(models.Model):
    id = models.BigAutoField(primary_key=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        db_table = 'transfers'

    def __str__(self):
        return str(self.pk)


class ACCOUNTS(models.Model):
    id = models.BigAutoField(primary_key=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        db_table = 'accounts'

    def __str__(self):
        return str(self.pk)


class ModernizedAppRecord(models.Model):
    id = models.BigAutoField(primary_key=True)
    code = models.CharField(unique=True, max_length=50)
    name = models.CharField(max_length=150)
    status = models.CharField(null=True, blank=True, max_length=30)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        db_table = 'modernizedapprecord'

    def __str__(self):
        return str(self.pk)


# Model class name compatibility aliases
accounts = ACCOUNTS
Accounts = ACCOUNTS
modernizedapprecord = ModernizedAppRecord
Modernizedapprecord = ModernizedAppRecord
transfers = TRANSFERS
Transfers = TRANSFERS