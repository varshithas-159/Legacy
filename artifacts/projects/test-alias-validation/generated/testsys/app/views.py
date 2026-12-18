from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import action

from .models import *
from .serializers import *
from .services import *


class ApiTestsysRecordsCodeView(APIView):
    """API View for /api/testsys_records/{code}"""

    def get(self, request, *args, **kwargs):
        """Handle HTTPMethod.GET /api/testsys_records/{code}"""
        try:
            return Response({'status': 'success', 'data': request.data if request.method in ['POST', 'PUT'] else {}}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

class ApiTestsysRecordsView(APIView):
    """API View for /api/testsys_records"""

    def get(self, request, *args, **kwargs):
        """Handle HTTPMethod.GET /api/testsys_records"""
        try:
            return Response({'status': 'success', 'data': request.data if request.method in ['POST', 'PUT'] else {}}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

    def post(self, request, *args, **kwargs):
        """Handle HTTPMethod.POST /api/testsys_records"""
        try:
            return Response({'status': 'success', 'data': request.data if request.method in ['POST', 'PUT'] else {}}, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)