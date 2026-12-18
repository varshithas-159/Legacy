from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import action

from .models import *
from .serializers import *
from .services import *


class BankBalanceView(APIView):
    """API View for /bank/balance"""

    def get(self, request, *args, **kwargs):
        """Handle HTTPMethod.GET /bank/balance"""
        try:
            return Response({'status': 'success', 'data': request.data if request.method in ['POST', 'PUT'] else {}}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

class BankDepositView(APIView):
    """API View for /bank/deposit"""

    def post(self, request, *args, **kwargs):
        """Handle HTTPMethod.POST /bank/deposit"""
        try:
            return Response({'status': 'success', 'data': request.data if request.method in ['POST', 'PUT'] else {}}, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

class BankWithdrawView(APIView):
    """API View for /bank/withdraw"""

    def post(self, request, *args, **kwargs):
        """Handle HTTPMethod.POST /bank/withdraw"""
        try:
            return Response({'status': 'success', 'data': request.data if request.method in ['POST', 'PUT'] else {}}, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

class BankTransferView(APIView):
    """API View for /bank/transfer"""

    def post(self, request, *args, **kwargs):
        """Handle HTTPMethod.POST /bank/transfer"""
        try:
            return Response({'status': 'success', 'data': request.data if request.method in ['POST', 'PUT'] else {}}, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)