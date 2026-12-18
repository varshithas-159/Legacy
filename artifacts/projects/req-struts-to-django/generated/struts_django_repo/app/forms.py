from django import forms
from . import models


class TRANSFERSForm(forms.ModelForm):
    class Meta:
        model = models.TRANSFERS
        fields = '__all__'


class ACCOUNTSForm(forms.ModelForm):
    class Meta:
        model = models.ACCOUNTS
        fields = '__all__'


class ModernizedAppRecordForm(forms.ModelForm):
    class Meta:
        model = models.ModernizedAppRecord
        fields = '__all__'