from django import forms
from . import models


class OwnerForm(forms.ModelForm):
    class Meta:
        model = models.Owner
        fields = '__all__'


class PetForm(forms.ModelForm):
    class Meta:
        model = models.Pet
        fields = '__all__'


class PetTypeForm(forms.ModelForm):
    class Meta:
        model = models.PetType
        fields = '__all__'


class VisitForm(forms.ModelForm):
    class Meta:
        model = models.Visit
        fields = '__all__'


class SpecialtyForm(forms.ModelForm):
    class Meta:
        model = models.Specialty
        fields = '__all__'


class VetForm(forms.ModelForm):
    class Meta:
        model = models.Vet
        fields = '__all__'