package models

// Models generated from legacy Intermediate Representation
type Customerrecord struct {
	ID uint `json:"id" db:"id"`
	CreatedAt string `json:"created_at" db:"created_at"`
}

type Transactionlog struct {
	ID uint `json:"id" db:"id"`
	CreatedAt string `json:"created_at" db:"created_at"`
}

type Accountmaster struct {
	ID uint `json:"id" db:"id"`
	CreatedAt string `json:"created_at" db:"created_at"`
}

type Customer struct {
	ID uint `json:"id" db:"id"`
	Id int `json:"id" db:"id"`
	Cifid string `json:"cif_id" db:"cif_id"`
	Taxidtype string `json:"tax_id_type" db:"tax_id_type"`
	Taxid string `json:"tax_id" db:"tax_id"`
	Lastname string `json:"last_name" db:"last_name"`
	Firstname string `json:"first_name" db:"first_name"`
	Middleinitial string `json:"middle_initial" db:"middle_initial"`
	Suffix string `json:"suffix" db:"suffix"`
	Addrline1 string `json:"addr_line1" db:"addr_line1"`
	Addrline2 string `json:"addr_line2" db:"addr_line2"`
	City string `json:"city" db:"city"`
	State string `json:"state" db:"state"`
	Zip string `json:"zip" db:"zip"`
	Zip4 string `json:"zip4" db:"zip4"`
	Country string `json:"country" db:"country"`
	Phoneprimary string `json:"phone_primary" db:"phone_primary"`
	Phonealt string `json:"phone_alt" db:"phone_alt"`
	Email string `json:"email" db:"email"`
	Kycstatus string `json:"kyc_status" db:"kyc_status"`
	Kycdate string `json:"kyc_date" db:"kyc_date"`
	Amlrisk string `json:"aml_risk" db:"aml_risk"`
	Cracode string `json:"cra_code" db:"cra_code"`
	Relofficer string `json:"rel_officer" db:"rel_officer"`
	Segment string `json:"segment" db:"segment"`
	Status string `json:"status" db:"status"`
	Opendate string `json:"open_date" db:"open_date"`
	Maintdate string `json:"maint_date" db:"maint_date"`
	Maintuser string `json:"maint_user" db:"maint_user"`
	CreatedAt string `json:"created_at" db:"created_at"`
}

type Account struct {
	ID uint `json:"id" db:"id"`
	Id int `json:"id" db:"id"`
	Acctnum string `json:"acct_num" db:"acct_num"`
	Cifid string `json:"cif_id" db:"cif_id"`
	Prodcode string `json:"prod_code" db:"prod_code"`
	Proddesc string `json:"prod_desc" db:"prod_desc"`
	Status string `json:"status" db:"status"`
	Opendt string `json:"open_dt" db:"open_dt"`
	Closedt string `json:"close_dt" db:"close_dt"`
	Ledgerbal float64 `json:"ledger_bal" db:"ledger_bal"`
	Availbal float64 `json:"avail_bal" db:"avail_bal"`
	Holdbal float64 `json:"hold_bal" db:"hold_bal"`
	Uncollbal float64 `json:"uncoll_bal" db:"uncoll_bal"`
	Odlimit float64 `json:"od_limit" db:"od_limit"`
	Creditlimit float64 `json:"credit_limit" db:"credit_limit"`
	Intrate float64 `json:"int_rate" db:"int_rate"`
	Intaccrued float64 `json:"int_accrued" db:"int_accrued"`
	Intytd float64 `json:"int_ytd" db:"int_ytd"`
	Intprioryr float64 `json:"int_prior_yr" db:"int_prior_yr"`
	Intlastcalc string `json:"int_last_calc" db:"int_last_calc"`
	Maturitydt string `json:"maturity_dt" db:"maturity_dt"`
	Costcenter string `json:"cost_center" db:"cost_center"`
	Glacct string `json:"gl_acct" db:"gl_acct"`
	Officer string `json:"officer" db:"officer"`
	Currency string `json:"currency" db:"currency"`
	Stmtcycle string `json:"stmt_cycle" db:"stmt_cycle"`
	Stmtlastdt string `json:"stmt_last_dt" db:"stmt_last_dt"`
	Restrictcd string `json:"restrict_cd" db:"restrict_cd"`
	Regdctr int `json:"regd_ctr" db:"regd_ctr"`
	Taxrptg string `json:"tax_rptg" db:"tax_rptg"`
	Branch string `json:"branch" db:"branch"`
	Lastactivitydt string `json:"last_activity_dt" db:"last_activity_dt"`
	Maintdt string `json:"maint_dt" db:"maint_dt"`
	Maintuser string `json:"maint_user" db:"maint_user"`
	CreatedAt string `json:"created_at" db:"created_at"`
}

type Transaction struct {
	ID uint `json:"id" db:"id"`
	Id int `json:"id" db:"id"`
	Txnid string `json:"txn_id" db:"txn_id"`
	Seqnum string `json:"seq_num" db:"seq_num"`
	Acctnum string `json:"acct_num" db:"acct_num"`
	Cifid string `json:"cif_id" db:"cif_id"`
	Effdt string `json:"eff_dt" db:"eff_dt"`
	Postdt string `json:"post_dt" db:"post_dt"`
	Posttime string `json:"post_time" db:"post_time"`
	Txntype string `json:"txn_type" db:"txn_type"`
	Drcr string `json:"dr_cr" db:"dr_cr"`
	Amount float64 `json:"amount" db:"amount"`
	Runbal float64 `json:"run_bal" db:"run_bal"`
	Channel string `json:"channel" db:"channel"`
	Tellerid string `json:"teller_id" db:"teller_id"`
	Terminalid string `json:"terminal_id" db:"terminal_id"`
	Authcode string `json:"auth_code" db:"auth_code"`
	Refnum string `json:"ref_num" db:"ref_num"`
	Description string `json:"description" db:"description"`
	Batchnum string `json:"batch_num" db:"batch_num"`
	Cyclenum string `json:"cycle_num" db:"cycle_num"`
	Gldracct string `json:"gl_dr_acct" db:"gl_dr_acct"`
	Glcracct string `json:"gl_cr_acct" db:"gl_cr_acct"`
	Revflag string `json:"rev_flag" db:"rev_flag"`
	Revorigseq string `json:"rev_orig_seq" db:"rev_orig_seq"`
	Status string `json:"status" db:"status"`
	CreatedAt string `json:"created_at" db:"created_at"`
}