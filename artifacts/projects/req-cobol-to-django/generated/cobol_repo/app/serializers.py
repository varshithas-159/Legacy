from rest_framework import serializers
from . import models


class ACCOUNTMASTERSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.ACCOUNTMASTER
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')


class TRANSACTIONLOGSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.TRANSACTIONLOG
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')


class ModernizedAppRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.ModernizedAppRecord
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')