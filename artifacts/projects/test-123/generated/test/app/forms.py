from django import forms
from . import models


class ModernizedAppRecordForm(forms.ModelForm):
    class Meta:
        model = models.ModernizedAppRecord
        fields = '__all__'