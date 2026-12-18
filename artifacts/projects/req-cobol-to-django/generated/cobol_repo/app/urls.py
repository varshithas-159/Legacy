from django.urls import path
from . import views
import re


urlpatterns = [
    path('api/modernizedapp_records', views.ApiModernizedappRecordsView.as_view(), name='list_modernizedapp_records'),
    path('api/modernizedapp_records/<code>', views.ApiModernizedappRecordsCodeView.as_view(), name='get_modernizedapprecord'),
    path('api/v1/accounts/calculate-interest', views.ApiV1AccountsCalculateInterestView.as_view(), name='POST_api_v1_accounts_calculate_interest'),
    path('api/v1/accounts/post-transaction', views.ApiV1AccountsPostTransactionView.as_view(), name='POST_api_v1_accounts_post_transaction'),
]