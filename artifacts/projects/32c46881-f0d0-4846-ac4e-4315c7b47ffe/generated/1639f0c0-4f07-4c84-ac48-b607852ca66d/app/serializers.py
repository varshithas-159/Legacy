from rest_framework import serializers
from . import models


class OwnerSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Owner
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')


class PetSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Pet
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')


class PetTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.PetType
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')


class VisitSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Visit
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')


class SpecialtySerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Specialty
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')


class VetSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Vet
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')