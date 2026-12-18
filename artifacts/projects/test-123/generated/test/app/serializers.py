from rest_framework import serializers
from . import models


class ModernizedAppRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.ModernizedAppRecord
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')