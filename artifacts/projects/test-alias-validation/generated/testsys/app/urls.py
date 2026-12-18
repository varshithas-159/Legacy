from django.urls import path
from . import views
import re


urlpatterns = [
    path('api/testsys_records', views.ApiTestsysRecordsView.as_view(), name='list_testsys_records'),
    path('api/testsys_records/<code>', views.ApiTestsysRecordsCodeView.as_view(), name='get_testsysrecord'),
]