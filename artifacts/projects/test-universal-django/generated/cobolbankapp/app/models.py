from django.db import models
from django.core.exceptions import ValidationError


class CustomerRecord(models.Model):
    id = models.BigAutoField(primary_key=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        db_table = 'customer_record'

    def __str__(self):
        return str(self.pk)


class TransactionLog(models.Model):
    id = models.BigAutoField(primary_key=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        db_table = 'transaction_log'

    def __str__(self):
        return str(self.pk)


class AccountMaster(models.Model):
    id = models.BigAutoField(primary_key=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        db_table = 'account_master'

    def __str__(self):
        return str(self.pk)


class Customer(models.Model):
    id = models.BigAutoField(primary_key=True)
    cif_id = models.CharField(unique=True, max_length=10)
    tax_id_type = models.CharField(null=True, blank=True, max_length=1)
    tax_id = models.CharField(null=True, blank=True, max_length=11)
    last_name = models.CharField(max_length=25)
    first_name = models.CharField(null=True, blank=True, max_length=20)
    middle_initial = models.CharField(null=True, blank=True, max_length=1)
    suffix = models.CharField(null=True, blank=True, max_length=4)
    addr_line1 = models.CharField(null=True, blank=True, max_length=30)
    addr_line2 = models.CharField(null=True, blank=True, max_length=30)
    city = models.CharField(null=True, blank=True, max_length=20)
    state = models.CharField(null=True, blank=True, max_length=2)
    zip = models.CharField(null=True, blank=True, max_length=5)
    zip4 = models.CharField(null=True, blank=True, max_length=4)
    country = models.CharField(null=True, blank=True, max_length=3)
    phone_primary = models.CharField(null=True, blank=True, max_length=12)
    phone_alt = models.CharField(null=True, blank=True, max_length=12)
    email = models.CharField(null=True, blank=True, max_length=40)
    kyc_status = models.CharField(null=True, blank=True, max_length=1)
    kyc_date = models.CharField(null=True, blank=True, max_length=8)
    aml_risk = models.CharField(null=True, blank=True, max_length=1)
    cra_code = models.CharField(null=True, blank=True, max_length=2)
    rel_officer = models.CharField(null=True, blank=True, max_length=6)
    segment = models.CharField(null=True, blank=True, max_length=2)
    status = models.CharField(null=True, blank=True, max_length=2)
    open_date = models.CharField(null=True, blank=True, max_length=8)
    maint_date = models.CharField(null=True, blank=True, max_length=8)
    maint_user = models.CharField(null=True, blank=True, max_length=8)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        db_table = 'customer'

    def __str__(self):
        return str(self.pk)


class Account(models.Model):
    id = models.BigAutoField(primary_key=True)
    acct_num = models.CharField(unique=True, max_length=16)
    cif_id = models.CharField(max_length=10)
    prod_code = models.CharField(max_length=4)
    prod_desc = models.CharField(null=True, blank=True, max_length=20)
    status = models.CharField(null=True, blank=True, max_length=2)
    open_dt = models.CharField(null=True, blank=True, max_length=8)
    close_dt = models.CharField(null=True, blank=True, max_length=8)
    ledger_bal = models.DecimalField(max_digits=19, decimal_places=2, null=True, blank=True)
    avail_bal = models.DecimalField(max_digits=19, decimal_places=2, null=True, blank=True)
    hold_bal = models.DecimalField(max_digits=19, decimal_places=2, null=True, blank=True)
    uncoll_bal = models.DecimalField(max_digits=19, decimal_places=2, null=True, blank=True)
    od_limit = models.DecimalField(max_digits=19, decimal_places=2, null=True, blank=True)
    credit_limit = models.DecimalField(max_digits=19, decimal_places=2, null=True, blank=True)
    int_rate = models.DecimalField(max_digits=19, decimal_places=2, null=True, blank=True)
    int_accrued = models.DecimalField(max_digits=19, decimal_places=2, null=True, blank=True)
    int_ytd = models.DecimalField(max_digits=19, decimal_places=2, null=True, blank=True)
    int_prior_yr = models.DecimalField(max_digits=19, decimal_places=2, null=True, blank=True)
    int_last_calc = models.CharField(null=True, blank=True, max_length=8)
    maturity_dt = models.CharField(null=True, blank=True, max_length=8)
    cost_center = models.CharField(null=True, blank=True, max_length=6)
    gl_acct = models.CharField(null=True, blank=True, max_length=10)
    officer = models.CharField(null=True, blank=True, max_length=6)
    currency = models.CharField(null=True, blank=True, max_length=3)
    stmt_cycle = models.CharField(null=True, blank=True, max_length=2)
    stmt_last_dt = models.CharField(null=True, blank=True, max_length=8)
    restrict_cd = models.CharField(null=True, blank=True, max_length=2)
    regd_ctr = models.IntegerField(null=True, blank=True)
    tax_rptg = models.CharField(null=True, blank=True, max_length=1)
    branch = models.CharField(null=True, blank=True, max_length=6)
    last_activity_dt = models.CharField(null=True, blank=True, max_length=8)
    maint_dt = models.CharField(null=True, blank=True, max_length=8)
    maint_user = models.CharField(null=True, blank=True, max_length=8)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        db_table = 'account'

    def __str__(self):
        return str(self.pk)


class Transaction(models.Model):
    id = models.BigAutoField(primary_key=True)
    txn_id = models.TextField(null=True, blank=True)
    seq_num = models.CharField(max_length=12)
    acct_num = models.CharField(max_length=16)
    cif_id = models.CharField(null=True, blank=True, max_length=10)
    eff_dt = models.CharField(null=True, blank=True, max_length=8)
    post_dt = models.CharField(max_length=8)
    post_time = models.CharField(null=True, blank=True, max_length=6)
    txn_type = models.CharField(max_length=3)
    dr_cr = models.CharField(max_length=1)
    amount = models.DecimalField(max_digits=19, decimal_places=2)
    run_bal = models.DecimalField(max_digits=19, decimal_places=2)
    channel = models.CharField(null=True, blank=True, max_length=3)
    teller_id = models.CharField(null=True, blank=True, max_length=6)
    terminal_id = models.CharField(null=True, blank=True, max_length=8)
    auth_code = models.CharField(null=True, blank=True, max_length=6)
    ref_num = models.CharField(null=True, blank=True, max_length=20)
    description = models.CharField(max_length=40)
    batch_num = models.CharField(null=True, blank=True, max_length=8)
    cycle_num = models.CharField(null=True, blank=True, max_length=4)
    gl_dr_acct = models.CharField(null=True, blank=True, max_length=10)
    gl_cr_acct = models.CharField(null=True, blank=True, max_length=10)
    rev_flag = models.CharField(null=True, blank=True, max_length=1)
    rev_orig_seq = models.CharField(null=True, blank=True, max_length=12)
    status = models.CharField(null=True, blank=True, max_length=1)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        db_table = 'transaction'

    def __str__(self):
        return str(self.pk)


# Model class name compatibility aliases
account = Account
accountmaster = AccountMaster
Accountmaster = AccountMaster
customer = Customer
customerrecord = CustomerRecord
Customerrecord = CustomerRecord
transaction = Transaction
transactionlog = TransactionLog
Transactionlog = TransactionLog