from django import forms
from . import models


class CustomerRecordForm(forms.ModelForm):
    class Meta:
        model = models.CustomerRecord
        fields = '__all__'


class TransactionLogForm(forms.ModelForm):
    class Meta:
        model = models.TransactionLog
        fields = '__all__'


class AccountMasterForm(forms.ModelForm):
    class Meta:
        model = models.AccountMaster
        fields = '__all__'


class CustomerForm(forms.ModelForm):
    class Meta:
        model = models.Customer
        fields = '__all__'


class AccountForm(forms.ModelForm):
    class Meta:
        model = models.Account
        fields = '__all__'


class TransactionForm(forms.ModelForm):
    class Meta:
        model = models.Transaction
        fields = '__all__'