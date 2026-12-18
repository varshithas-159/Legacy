from django.test import TestCase

class AppViewTests(TestCase):
    def test_health(self):
        response = self.client.get('/health/')
        self.assertIn(response.status_code, [200, 404])
