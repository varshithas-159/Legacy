from django.urls import path
from . import views
import re


urlpatterns = [
    path('api/modernizedapp_records', views.ApiModernizedappRecordsView.as_view(), name='list_modernizedapp_records'),
    path('api/modernizedapp_records/<code>', views.ApiModernizedappRecordsCodeView.as_view(), name='get_modernizedapprecord'),
]