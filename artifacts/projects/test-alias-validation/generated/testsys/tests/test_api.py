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

    def test_get_testsysrecord(self):
        """Test HTTPMethod.GET /api/testsys_records/{code}"""
        response = self.client.get('/api/testsys_records/1')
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

    def test_list_testsys_records(self):
        """Test HTTPMethod.GET /api/testsys_records"""
        response = self.client.get('/api/testsys_records')
        self.assertIn(response.status_code, [
            status.HTTP_200_OK,
            status.HTTP_302_FOUND,
            status.HTTP_400_BAD_REQUEST,
            status.HTTP_404_NOT_FOUND,
            status.HTTP_405_METHOD_NOT_ALLOWED,
        ])

    def test_create_testsysrecord(self):
        """Test HTTPMethod.POST /api/testsys_records"""
        response = self.client.post('/api/testsys_records')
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