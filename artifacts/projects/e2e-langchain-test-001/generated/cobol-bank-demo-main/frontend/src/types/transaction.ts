export interface Transaction {
  id?: number;
  txn_id?: string;
  acct_num?: string;
  txn_type?: string;
  txn_desc?: string;
  dc_ind?: string;
  amount?: number;
  run_bal?: number;
  eff_dt?: string;
  post_dt?: string;
  channel?: string;
  teller_id?: string;
  terminal_id?: string;
  ref_num?: string;
  status?: string;
  reason_cd?: string;
  gl_dr?: string;
  gl_cr?: string;
  reversal_flag?: string;
  orig_txn_id?: string;
  batch_id?: string;
}