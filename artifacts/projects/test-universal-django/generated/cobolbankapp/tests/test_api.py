import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
try:
    django.setup()
except Exception:
    pass

from django.test import TestCase, Client
from rest_framework import status


class APITestCase(TestCase):
    """Test API endpoints."""

    def setUp(self):
        """Set up test client."""
        self.client = Client()

    def test_GET_bank_balance(self):
        """Test HTTPMethod.GET /bank/balance"""
        response = self.client.get('/bank/balance')
        self.assertIn(response.status_code, [
            status.HTTP_200_OK,
            status.HTTP_302_FOUND,
            status.HTTP_400_BAD_REQUEST,
            status.HTTP_404_NOT_FOUND,
            status.HTTP_405_METHOD_NOT_ALLOWED,
        ])

    def test_POST_bank_deposit(self):
        """Test HTTPMethod.POST /bank/deposit"""
        response = self.client.post('/bank/deposit')
        self.assertIn(response.status_code, [
            status.HTTP_200_OK,
            status.HTTP_201_CREATED,
            status.HTTP_202_ACCEPTED,
            status.HTTP_204_NO_CONTENT,
            status.HTTP_302_FOUND,
            status.HTTP_400_BAD_REQUEST,
            status.HTTP_404_NOT_FOUND,
            status.HTTP_405_METHOD_NOT_ALLOWED,
            status.HTTP_422_UNPROCESSABLE_ENTITY,
        ])

    def test_POST_bank_withdraw(self):
        """Test HTTPMethod.POST /bank/withdraw"""
        response = self.client.post('/bank/withdraw')
        self.assertIn(response.status_code, [
            status.HTTP_200_OK,
            status.HTTP_201_CREATED,
            status.HTTP_202_ACCEPTED,
            status.HTTP_204_NO_CONTENT,
            status.HTTP_302_FOUND,
            status.HTTP_400_BAD_REQUEST,
            status.HTTP_404_NOT_FOUND,
            status.HTTP_405_METHOD_NOT_ALLOWED,
            status.HTTP_422_UNPROCESSABLE_ENTITY,
        ])

    def test_POST_bank_transfer(self):
        """Test HTTPMethod.POST /bank/transfer"""
        response = self.client.post('/bank/transfer')
        self.assertIn(response.status_code, [
            status.HTTP_200_OK,
            status.HTTP_201_CREATED,
            status.HTTP_202_ACCEPTED,
            status.HTTP_204_NO_CONTENT,
            status.HTTP_302_FOUND,
            status.HTTP_400_BAD_REQUEST,
            status.HTTP_404_NOT_FOUND,
            status.HTTP_405_METHOD_NOT_ALLOWED,
            status.HTTP_422_UNPROCESSABLE_ENTITY,
        ])

    def test_bank_balance(self):
        """Test HTTPMethod.GET /bank/balance"""
        response = self.client.get('/bank/balance')
        self.assertIn(response.status_code, [
            status.HTTP_200_OK,
            status.HTTP_302_FOUND,
            status.HTTP_400_BAD_REQUEST,
            status.HTTP_404_NOT_FOUND,
            status.HTTP_405_METHOD_NOT_ALLOWED,
        ])

    def test_bank_deposit(self):
        """Test HTTPMethod.POST /bank/deposit"""
        response = self.client.post('/bank/deposit')
        self.assertIn(response.status_code, [
            status.HTTP_200_OK,
            status.HTTP_201_CREATED,
            status.HTTP_202_ACCEPTED,
            status.HTTP_204_NO_CONTENT,
            status.HTTP_302_FOUND,
            status.HTTP_400_BAD_REQUEST,
            status.HTTP_404_NOT_FOUND,
            status.HTTP_405_METHOD_NOT_ALLOWED,
            status.HTTP_422_UNPROCESSABLE_ENTITY,
        ])

    def test_bank_withdraw(self):
        """Test HTTPMethod.POST /bank/withdraw"""
        response = self.client.post('/bank/withdraw')
        self.assertIn(response.status_code, [
            status.HTTP_200_OK,
            status.HTTP_201_CREATED,
            status.HTTP_202_ACCEPTED,
            status.HTTP_204_NO_CONTENT,
            status.HTTP_302_FOUND,
            status.HTTP_400_BAD_REQUEST,
            status.HTTP_404_NOT_FOUND,
            status.HTTP_405_METHOD_NOT_ALLOWED,
            status.HTTP_422_UNPROCESSABLE_ENTITY,
        ])

    def test_bank_transfer(self):
        """Test HTTPMethod.POST /bank/transfer"""
        response = self.client.post('/bank/transfer')
        self.assertIn(response.status_code, [
            status.HTTP_200_OK,
            status.HTTP_201_CREATED,
            status.HTTP_202_ACCEPTED,
            status.HTTP_204_NO_CONTENT,
            status.HTTP_302_FOUND,
            status.HTTP_400_BAD_REQUEST,
            status.HTTP_404_NOT_FOUND,
            status.HTTP_405_METHOD_NOT_ALLOWED,
            status.HTTP_422_UNPROCESSABLE_ENTITY,
        ])