from rest_framework import serializers
from . import models


class TestSysRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.TestSysRecord
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')