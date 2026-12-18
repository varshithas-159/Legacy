from django.urls import path
from . import views
import re


urlpatterns = [
    path('', views.RootView.as_view(), name='GET_root'),
    path('oups', views.OupsView.as_view(), name='GET_oups'),
    path('owners', views.OwnersView.as_view(), name='GET_owners'),
    path('owners/find', views.OwnersFindView.as_view(), name='GET_owners_find'),
    path('owners/new', views.OwnersNewView.as_view(), name='GET_owners_new'),
    path('owners/<ownerId>/edit', views.OwnersOwnerIdEditView.as_view(), name='GET_owners_ownerId_edit'),
    path('owners/<ownerId>/pets/new', views.OwnersOwnerIdPetsNewView.as_view(), name='GET_owners_ownerId_pets_new'),
    path('owners/<ownerId>/pets/<petId>/edit', views.OwnersOwnerIdPetsPetIdEditView.as_view(), name='GET_owners_ownerId_pets_petId_edit'),
    path('owners/<ownerId>/pets/<petId>/visits/new', views.OwnersOwnerIdPetsPetIdVisitsNewView.as_view(), name='GET_owners_ownerId_pets_petId_visits_new'),
    path('owners/<ownerId>', views.OwnersOwnerIdView.as_view(), name='GET_owners_ownerId'),
    path('vets', views.VetsView.as_view(), name='GET_vets'),
    path('vets.html', views.VetsHtmlView.as_view(), name='GET_vets_html'),
]