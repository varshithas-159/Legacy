from django import forms
from . import models


class ACCOUNTMASTERForm(forms.ModelForm):
    class Meta:
        model = models.ACCOUNTMASTER
        fields = '__all__'


class TRANSACTIONLOGForm(forms.ModelForm):
    class Meta:
        model = models.TRANSACTIONLOG
        fields = '__all__'


class ModernizedAppRecordForm(forms.ModelForm):
    class Meta:
        model = models.ModernizedAppRecord
        fields = '__all__'