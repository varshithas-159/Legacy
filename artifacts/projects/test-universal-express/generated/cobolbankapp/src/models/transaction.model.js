// Model for Transaction mapped from entity:Transaction
class Transaction {
    constructor(data = {}) {
        this.id = data.id || null;
        this.id = data.id !== undefined ? data.id : null;
        this.txn_id = data.txn_id !== undefined ? data.txn_id : null;
        this.seq_num = data.seq_num !== undefined ? data.seq_num : null;
        this.acct_num = data.acct_num !== undefined ? data.acct_num : null;
        this.cif_id = data.cif_id !== undefined ? data.cif_id : null;
        this.eff_dt = data.eff_dt !== undefined ? data.eff_dt : null;
        this.post_dt = data.post_dt !== undefined ? data.post_dt : null;
        this.post_time = data.post_time !== undefined ? data.post_time : null;
        this.txn_type = data.txn_type !== undefined ? data.txn_type : null;
        this.dr_cr = data.dr_cr !== undefined ? data.dr_cr : null;
        this.amount = data.amount !== undefined ? data.amount : null;
        this.run_bal = data.run_bal !== undefined ? data.run_bal : null;
        this.channel = data.channel !== undefined ? data.channel : null;
        this.teller_id = data.teller_id !== undefined ? data.teller_id : null;
        this.terminal_id = data.terminal_id !== undefined ? data.terminal_id : null;
        this.auth_code = data.auth_code !== undefined ? data.auth_code : null;
        this.ref_num = data.ref_num !== undefined ? data.ref_num : null;
        this.description = data.description !== undefined ? data.description : null;
        this.batch_num = data.batch_num !== undefined ? data.batch_num : null;
        this.cycle_num = data.cycle_num !== undefined ? data.cycle_num : null;
        this.gl_dr_acct = data.gl_dr_acct !== undefined ? data.gl_dr_acct : null;
        this.gl_cr_acct = data.gl_cr_acct !== undefined ? data.gl_cr_acct : null;
        this.rev_flag = data.rev_flag !== undefined ? data.rev_flag : null;
        this.rev_orig_seq = data.rev_orig_seq !== undefined ? data.rev_orig_seq : null;
        this.status = data.status !== undefined ? data.status : null;
        this.createdAt = data.createdAt || new Date().toISOString();
        this.updatedAt = data.updatedAt || new Date().toISOString();
    }

    validate() {
        const errors = [];
        return errors;
    }
}

module.exports = Transaction;