from rest_framework import serializers
from . import models


class TRANSFERSSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.TRANSFERS
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')


class ACCOUNTSSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.ACCOUNTS
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')


class ModernizedAppRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.ModernizedAppRecord
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')