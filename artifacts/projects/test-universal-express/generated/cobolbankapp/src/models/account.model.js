// Model for Account mapped from entity:Account
class Account {
    constructor(data = {}) {
        this.id = data.id || null;
        this.id = data.id !== undefined ? data.id : null;
        this.acct_num = data.acct_num !== undefined ? data.acct_num : null;
        this.cif_id = data.cif_id !== undefined ? data.cif_id : null;
        this.prod_code = data.prod_code !== undefined ? data.prod_code : null;
        this.prod_desc = data.prod_desc !== undefined ? data.prod_desc : null;
        this.status = data.status !== undefined ? data.status : null;
        this.open_dt = data.open_dt !== undefined ? data.open_dt : null;
        this.close_dt = data.close_dt !== undefined ? data.close_dt : null;
        this.ledger_bal = data.ledger_bal !== undefined ? data.ledger_bal : null;
        this.avail_bal = data.avail_bal !== undefined ? data.avail_bal : null;
        this.hold_bal = data.hold_bal !== undefined ? data.hold_bal : null;
        this.uncoll_bal = data.uncoll_bal !== undefined ? data.uncoll_bal : null;
        this.od_limit = data.od_limit !== undefined ? data.od_limit : null;
        this.credit_limit = data.credit_limit !== undefined ? data.credit_limit : null;
        this.int_rate = data.int_rate !== undefined ? data.int_rate : null;
        this.int_accrued = data.int_accrued !== undefined ? data.int_accrued : null;
        this.int_ytd = data.int_ytd !== undefined ? data.int_ytd : null;
        this.int_prior_yr = data.int_prior_yr !== undefined ? data.int_prior_yr : null;
        this.int_last_calc = data.int_last_calc !== undefined ? data.int_last_calc : null;
        this.maturity_dt = data.maturity_dt !== undefined ? data.maturity_dt : null;
        this.cost_center = data.cost_center !== undefined ? data.cost_center : null;
        this.gl_acct = data.gl_acct !== undefined ? data.gl_acct : null;
        this.officer = data.officer !== undefined ? data.officer : null;
        this.currency = data.currency !== undefined ? data.currency : null;
        this.stmt_cycle = data.stmt_cycle !== undefined ? data.stmt_cycle : null;
        this.stmt_last_dt = data.stmt_last_dt !== undefined ? data.stmt_last_dt : null;
        this.restrict_cd = data.restrict_cd !== undefined ? data.restrict_cd : null;
        this.regd_ctr = data.regd_ctr !== undefined ? data.regd_ctr : null;
        this.tax_rptg = data.tax_rptg !== undefined ? data.tax_rptg : null;
        this.branch = data.branch !== undefined ? data.branch : null;
        this.last_activity_dt = data.last_activity_dt !== undefined ? data.last_activity_dt : null;
        this.maint_dt = data.maint_dt !== undefined ? data.maint_dt : null;
        this.maint_user = data.maint_user !== undefined ? data.maint_user : null;
        this.createdAt = data.createdAt || new Date().toISOString();
        this.updatedAt = data.updatedAt || new Date().toISOString();
    }

    validate() {
        const errors = [];
        return errors;
    }
}

module.exports = Account;