export class CreateTransactionDto {
  id?: number;
  txn_id?: string;
  seq_num?: string;
  acct_num?: string;
  cif_id?: string;
  eff_dt?: string;
  post_dt?: string;
  post_time?: string;
  txn_type?: string;
  dr_cr?: string;
  amount?: number;
  run_bal?: number;
  channel?: string;
  teller_id?: string;
  terminal_id?: string;
  auth_code?: string;
  ref_num?: string;
  description?: string;
  batch_num?: string;
  cycle_num?: string;
  gl_dr_acct?: string;
  gl_cr_acct?: string;
  rev_flag?: string;
  rev_orig_seq?: string;
  status?: string;
}

export class UpdateTransactionDto {
  id?: number;
  txn_id?: string;
  seq_num?: string;
  acct_num?: string;
  cif_id?: string;
  eff_dt?: string;
  post_dt?: string;
  post_time?: string;
  txn_type?: string;
  dr_cr?: string;
  amount?: number;
  run_bal?: number;
  channel?: string;
  teller_id?: string;
  terminal_id?: string;
  auth_code?: string;
  ref_num?: string;
  description?: string;
  batch_num?: string;
  cycle_num?: string;
  gl_dr_acct?: string;
  gl_cr_acct?: string;
  rev_flag?: string;
  rev_orig_seq?: string;
  status?: string;
}