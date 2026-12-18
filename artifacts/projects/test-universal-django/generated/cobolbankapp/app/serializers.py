from rest_framework import serializers
from . import models


class CustomerRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.CustomerRecord
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')


class TransactionLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.TransactionLog
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')


class AccountMasterSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.AccountMaster
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')


class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Customer
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')


class AccountSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Account
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')


class TransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Transaction
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')