from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import action

from .models import *
from .serializers import *
from .services import *


class OwnersNewView(APIView):
    """API View for /owners/new"""

    def get(self, request, *args, **kwargs):
        """Handle HTTPMethod.GET /owners/new"""
        try:
            pk = kwargs.get('id') or kwargs.get('pk') or next((v for k, v in kwargs.items() if k.lower().endswith('id') or k.lower() == 'pk'), None) or request.query_params.get('id')
            if pk:
                obj = Owner.objects.filter(pk=pk).first()
                if not obj:
                    return Response({'error': 'Not found'}, status=status.HTTP_404_NOT_FOUND)
                return Response(OwnerSerializer(obj).data, status=status.HTTP_200_OK)
            items = Owner.objects.all()[:100]
            return Response(OwnerSerializer(items, many=True).data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

    def post(self, request, *args, **kwargs):
        """Handle HTTPMethod.POST /owners/new"""
        try:
            serializer = OwnerSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

class OwnersFindView(APIView):
    """API View for /owners/find"""

    def get(self, request, *args, **kwargs):
        """Handle HTTPMethod.GET /owners/find"""
        try:
            pk = kwargs.get('id') or kwargs.get('pk') or next((v for k, v in kwargs.items() if k.lower().endswith('id') or k.lower() == 'pk'), None) or request.query_params.get('id')
            if pk:
                obj = Owner.objects.filter(pk=pk).first()
                if not obj:
                    return Response({'error': 'Not found'}, status=status.HTTP_404_NOT_FOUND)
                return Response(OwnerSerializer(obj).data, status=status.HTTP_200_OK)
            items = Owner.objects.all()[:100]
            return Response(OwnerSerializer(items, many=True).data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

class OwnersView(APIView):
    """API View for /owners"""

    def get(self, request, *args, **kwargs):
        """Handle HTTPMethod.GET /owners"""
        try:
            pk = kwargs.get('id') or kwargs.get('pk') or next((v for k, v in kwargs.items() if k.lower().endswith('id') or k.lower() == 'pk'), None) or request.query_params.get('id')
            if pk:
                obj = Owner.objects.filter(pk=pk).first()
                if not obj:
                    return Response({'error': 'Not found'}, status=status.HTTP_404_NOT_FOUND)
                return Response(OwnerSerializer(obj).data, status=status.HTTP_200_OK)
            items = Owner.objects.all()[:100]
            return Response(OwnerSerializer(items, many=True).data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

class OwnersOwnerIdEditView(APIView):
    """API View for /owners/{ownerId}/edit"""

    def get(self, request, *args, **kwargs):
        """Handle HTTPMethod.GET /owners/{ownerId}/edit"""
        try:
            pk = kwargs.get('id') or kwargs.get('pk') or next((v for k, v in kwargs.items() if k.lower().endswith('id') or k.lower() == 'pk'), None) or request.query_params.get('id')
            if pk:
                obj = Owner.objects.filter(pk=pk).first()
                if not obj:
                    return Response({'error': 'Not found'}, status=status.HTTP_404_NOT_FOUND)
                return Response(OwnerSerializer(obj).data, status=status.HTTP_200_OK)
            items = Owner.objects.all()[:100]
            return Response(OwnerSerializer(items, many=True).data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

    def post(self, request, *args, **kwargs):
        """Handle HTTPMethod.POST /owners/{ownerId}/edit"""
        try:
            serializer = OwnerSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

class OwnersOwnerIdView(APIView):
    """API View for /owners/{ownerId}"""

    def get(self, request, *args, **kwargs):
        """Handle HTTPMethod.GET /owners/{ownerId}"""
        try:
            pk = kwargs.get('id') or kwargs.get('pk') or next((v for k, v in kwargs.items() if k.lower().endswith('id') or k.lower() == 'pk'), None) or request.query_params.get('id')
            if pk:
                obj = Owner.objects.filter(pk=pk).first()
                if not obj:
                    return Response({'error': 'Not found'}, status=status.HTTP_404_NOT_FOUND)
                return Response(OwnerSerializer(obj).data, status=status.HTTP_200_OK)
            items = Owner.objects.all()[:100]
            return Response(OwnerSerializer(items, many=True).data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

class OwnersOwnerIdPetsNewView(APIView):
    """API View for /owners/{ownerId}/pets/new"""

    def get(self, request, *args, **kwargs):
        """Handle HTTPMethod.GET /owners/{ownerId}/pets/new"""
        try:
            pk = kwargs.get('id') or kwargs.get('pk') or next((v for k, v in kwargs.items() if k.lower().endswith('id') or k.lower() == 'pk'), None) or request.query_params.get('id')
            if pk:
                obj = Pet.objects.filter(pk=pk).first()
                if not obj:
                    return Response({'error': 'Not found'}, status=status.HTTP_404_NOT_FOUND)
                return Response(PetSerializer(obj).data, status=status.HTTP_200_OK)
            items = Pet.objects.all()[:100]
            return Response(PetSerializer(items, many=True).data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

    def post(self, request, *args, **kwargs):
        """Handle HTTPMethod.POST /owners/{ownerId}/pets/new"""
        try:
            serializer = PetSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

class OwnersOwnerIdPetsPetIdEditView(APIView):
    """API View for /owners/{ownerId}/pets/{petId}/edit"""

    def get(self, request, *args, **kwargs):
        """Handle HTTPMethod.GET /owners/{ownerId}/pets/{petId}/edit"""
        try:
            pk = kwargs.get('id') or kwargs.get('pk') or next((v for k, v in kwargs.items() if k.lower().endswith('id') or k.lower() == 'pk'), None) or request.query_params.get('id')
            if pk:
                obj = Pet.objects.filter(pk=pk).first()
                if not obj:
                    return Response({'error': 'Not found'}, status=status.HTTP_404_NOT_FOUND)
                return Response(PetSerializer(obj).data, status=status.HTTP_200_OK)
            items = Pet.objects.all()[:100]
            return Response(PetSerializer(items, many=True).data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

    def post(self, request, *args, **kwargs):
        """Handle HTTPMethod.POST /owners/{ownerId}/pets/{petId}/edit"""
        try:
            serializer = PetSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

class OwnersOwnerIdPetsPetIdVisitsNewView(APIView):
    """API View for /owners/{ownerId}/pets/{petId}/visits/new"""

    def get(self, request, *args, **kwargs):
        """Handle HTTPMethod.GET /owners/{ownerId}/pets/{petId}/visits/new"""
        try:
            pk = kwargs.get('id') or kwargs.get('pk') or next((v for k, v in kwargs.items() if k.lower().endswith('id') or k.lower() == 'pk'), None) or request.query_params.get('id')
            if pk:
                obj = Visit.objects.filter(pk=pk).first()
                if not obj:
                    return Response({'error': 'Not found'}, status=status.HTTP_404_NOT_FOUND)
                return Response(VisitSerializer(obj).data, status=status.HTTP_200_OK)
            items = Visit.objects.all()[:100]
            return Response(VisitSerializer(items, many=True).data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

    def post(self, request, *args, **kwargs):
        """Handle HTTPMethod.POST /owners/{ownerId}/pets/{petId}/visits/new"""
        try:
            serializer = VisitSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

class OupsView(APIView):
    """API View for /oups"""

    def get(self, request, *args, **kwargs):
        """Handle HTTPMethod.GET /oups"""
        try:
            return Response({'status': 'success', 'data': request.data if request.method in ['POST', 'PUT'] else {}}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

class RootView(APIView):
    """API View for /"""

    def get(self, request, *args, **kwargs):
        """Handle HTTPMethod.GET /"""
        try:
            return Response({'status': 'success', 'data': request.data if request.method in ['POST', 'PUT'] else {}}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

class VetsHtmlView(APIView):
    """API View for /vets.html"""

    def get(self, request, *args, **kwargs):
        """Handle HTTPMethod.GET /vets.html"""
        try:
            pk = kwargs.get('id') or kwargs.get('pk') or next((v for k, v in kwargs.items() if k.lower().endswith('id') or k.lower() == 'pk'), None) or request.query_params.get('id')
            if pk:
                obj = Vet.objects.filter(pk=pk).first()
                if not obj:
                    return Response({'error': 'Not found'}, status=status.HTTP_404_NOT_FOUND)
                return Response(VetSerializer(obj).data, status=status.HTTP_200_OK)
            items = Vet.objects.all()[:100]
            return Response(VetSerializer(items, many=True).data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

class VetsView(APIView):
    """API View for /vets"""

    def get(self, request, *args, **kwargs):
        """Handle HTTPMethod.GET /vets"""
        try:
            pk = kwargs.get('id') or kwargs.get('pk') or next((v for k, v in kwargs.items() if k.lower().endswith('id') or k.lower() == 'pk'), None) or request.query_params.get('id')
            if pk:
                obj = Vet.objects.filter(pk=pk).first()
                if not obj:
                    return Response({'error': 'Not found'}, status=status.HTTP_404_NOT_FOUND)
                return Response(VetSerializer(obj).data, status=status.HTTP_200_OK)
            items = Vet.objects.all()[:100]
            return Response(VetSerializer(items, many=True).data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)