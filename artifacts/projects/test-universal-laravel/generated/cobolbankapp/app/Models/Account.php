<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Factories\HasFactory;
use Illuminate\Database\Eloquent\Model;

class Account extends Model
{
    use HasFactory;

    protected $table = 'accounts';
    protected $fillable = ['id', 'acct_num', 'cif_id', 'prod_code', 'prod_desc', 'status', 'open_dt', 'close_dt', 'ledger_bal', 'avail_bal', 'hold_bal', 'uncoll_bal', 'od_limit', 'credit_limit', 'int_rate', 'int_accrued', 'int_ytd', 'int_prior_yr', 'int_last_calc', 'maturity_dt', 'cost_center', 'gl_acct', 'officer', 'currency', 'stmt_cycle', 'stmt_last_dt', 'restrict_cd', 'regd_ctr', 'tax_rptg', 'branch', 'last_activity_dt', 'maint_dt', 'maint_user'];
}