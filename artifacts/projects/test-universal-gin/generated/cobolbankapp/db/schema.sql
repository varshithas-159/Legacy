CREATE TABLE IF NOT EXISTS customer_records (
	id SERIAL PRIMARY KEY,
	created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS transaction_logs (
	id SERIAL PRIMARY KEY,
	created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS account_masters (
	id SERIAL PRIMARY KEY,
	created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS customers (
	id SERIAL PRIMARY KEY,
	id INTEGER,
	cif_id VARCHAR(255),
	tax_id_type VARCHAR(255),
	tax_id VARCHAR(255),
	last_name VARCHAR(255),
	first_name VARCHAR(255),
	middle_initial VARCHAR(255),
	suffix VARCHAR(255),
	addr_line1 VARCHAR(255),
	addr_line2 VARCHAR(255),
	city VARCHAR(255),
	state VARCHAR(255),
	zip VARCHAR(255),
	zip4 VARCHAR(255),
	country VARCHAR(255),
	phone_primary VARCHAR(255),
	phone_alt VARCHAR(255),
	email VARCHAR(255),
	kyc_status VARCHAR(255),
	kyc_date VARCHAR(255),
	aml_risk VARCHAR(255),
	cra_code VARCHAR(255),
	rel_officer VARCHAR(255),
	segment VARCHAR(255),
	status VARCHAR(255),
	open_date VARCHAR(255),
	maint_date VARCHAR(255),
	maint_user VARCHAR(255),
	created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS accounts (
	id SERIAL PRIMARY KEY,
	id INTEGER,
	acct_num VARCHAR(255),
	cif_id VARCHAR(255),
	prod_code VARCHAR(255),
	prod_desc VARCHAR(255),
	status VARCHAR(255),
	open_dt VARCHAR(255),
	close_dt VARCHAR(255),
	ledger_bal NUMERIC(15, 2),
	avail_bal NUMERIC(15, 2),
	hold_bal NUMERIC(15, 2),
	uncoll_bal NUMERIC(15, 2),
	od_limit NUMERIC(15, 2),
	credit_limit NUMERIC(15, 2),
	int_rate NUMERIC(15, 2),
	int_accrued NUMERIC(15, 2),
	int_ytd NUMERIC(15, 2),
	int_prior_yr NUMERIC(15, 2),
	int_last_calc VARCHAR(255),
	maturity_dt VARCHAR(255),
	cost_center VARCHAR(255),
	gl_acct VARCHAR(255),
	officer VARCHAR(255),
	currency VARCHAR(255),
	stmt_cycle VARCHAR(255),
	stmt_last_dt VARCHAR(255),
	restrict_cd VARCHAR(255),
	regd_ctr INTEGER,
	tax_rptg VARCHAR(255),
	branch VARCHAR(255),
	last_activity_dt VARCHAR(255),
	maint_dt VARCHAR(255),
	maint_user VARCHAR(255),
	created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS transactions (
	id SERIAL PRIMARY KEY,
	id INTEGER,
	txn_id VARCHAR(255),
	seq_num VARCHAR(255),
	acct_num VARCHAR(255),
	cif_id VARCHAR(255),
	eff_dt VARCHAR(255),
	post_dt VARCHAR(255),
	post_time VARCHAR(255),
	txn_type VARCHAR(255),
	dr_cr VARCHAR(255),
	amount NUMERIC(15, 2),
	run_bal NUMERIC(15, 2),
	channel VARCHAR(255),
	teller_id VARCHAR(255),
	terminal_id VARCHAR(255),
	auth_code VARCHAR(255),
	ref_num VARCHAR(255),
	description VARCHAR(255),
	batch_num VARCHAR(255),
	cycle_num VARCHAR(255),
	gl_dr_acct VARCHAR(255),
	gl_cr_acct VARCHAR(255),
	rev_flag VARCHAR(255),
	rev_orig_seq VARCHAR(255),
	status VARCHAR(255),
	created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);