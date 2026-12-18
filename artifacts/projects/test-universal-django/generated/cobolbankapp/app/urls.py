from django.urls import path
from . import views
import re


urlpatterns = [
    path('bank/balance', views.BankBalanceView.as_view(), name='GET_bank_balance'),
    path('bank/deposit', views.BankDepositView.as_view(), name='POST_bank_deposit'),
    path('bank/transfer', views.BankTransferView.as_view(), name='POST_bank_transfer'),
    path('bank/withdraw', views.BankWithdrawView.as_view(), name='POST_bank_withdraw'),
]