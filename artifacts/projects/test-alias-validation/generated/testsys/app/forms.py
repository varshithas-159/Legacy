from django import forms
from . import models


class TestSysRecordForm(forms.ModelForm):
    class Meta:
        model = models.TestSysRecord
        fields = '__all__'