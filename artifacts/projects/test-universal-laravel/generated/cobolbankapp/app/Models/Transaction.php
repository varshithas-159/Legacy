<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Factories\HasFactory;
use Illuminate\Database\Eloquent\Model;

class Transaction extends Model
{
    use HasFactory;

    protected $table = 'transactions';
    protected $fillable = ['id', 'txn_id', 'seq_num', 'acct_num', 'cif_id', 'eff_dt', 'post_dt', 'post_time', 'txn_type', 'dr_cr', 'amount', 'run_bal', 'channel', 'teller_id', 'terminal_id', 'auth_code', 'ref_num', 'description', 'batch_num', 'cycle_num', 'gl_dr_acct', 'gl_cr_acct', 'rev_flag', 'rev_orig_seq', 'status'];
}