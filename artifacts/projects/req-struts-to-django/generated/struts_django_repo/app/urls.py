from django.urls import path
from . import views
import re


urlpatterns = [
    path('account/balance', views.AccountBalanceView.as_view(), name='GET_account_balance'),
    path('account/transfer', views.AccountTransferView.as_view(), name='POST_account_transfer'),
    path('api/modernizedapp_records', views.ApiModernizedappRecordsView.as_view(), name='list_modernizedapp_records'),
    path('api/modernizedapp_records/<code>', views.ApiModernizedappRecordsCodeView.as_view(), name='get_modernizedapprecord'),
]