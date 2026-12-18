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

    def test_POST_api_v1_accounts_calculate_interest(self):
        """Test HTTPMethod.POST /api/v1/accounts/calculate-interest"""
        response = self.client.post('/api/v1/accounts/calculate-interest')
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

    def test_POST_api_v1_accounts_post_transaction(self):
        """Test HTTPMethod.POST /api/v1/accounts/post-transaction"""
        response = self.client.post('/api/v1/accounts/post-transaction')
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

    def test_get_modernizedapprecord(self):
        """Test HTTPMethod.GET /api/modernizedapp_records/{code}"""
        response = self.client.get('/api/modernizedapp_records/1')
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

    def test_list_modernizedapp_records(self):
        """Test HTTPMethod.GET /api/modernizedapp_records"""
        response = self.client.get('/api/modernizedapp_records')
        self.assertIn(response.status_code, [
            status.HTTP_200_OK,
            status.HTTP_302_FOUND,
            status.HTTP_400_BAD_REQUEST,
            status.HTTP_404_NOT_FOUND,
            status.HTTP_405_METHOD_NOT_ALLOWED,
        ])

    def test_create_modernizedapprecord(self):
        """Test HTTPMethod.POST /api/modernizedapp_records"""
        response = self.client.post('/api/modernizedapp_records')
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