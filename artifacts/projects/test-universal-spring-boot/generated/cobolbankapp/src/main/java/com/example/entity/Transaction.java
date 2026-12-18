package com.example.entity;

import jakarta.persistence.*;
import java.time.LocalDateTime;

@Entity
@Table(name = "transaction")
public class Transaction {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    private String txn_id;
    private String seq_num;
    private String acct_num;
    private String cif_id;
    private String eff_dt;
    private String post_dt;
    private String post_time;
    private String txn_type;
    private String dr_cr;
    private BigDecimal amount;
    private BigDecimal run_bal;
    private String channel;
    private String teller_id;
    private String terminal_id;
    private String auth_code;
    private String ref_num;
    private String description;
    private String batch_num;
    private String cycle_num;
    private String gl_dr_acct;
    private String gl_cr_acct;
    private String rev_flag;
    private String rev_orig_seq;
    private String status;

    private LocalDateTime createdAt = LocalDateTime.now();
    private LocalDateTime updatedAt = LocalDateTime.now();


    public Long getId() { return id; }
    public void setId(Long id) { this.id = id; }

    public String getTxnId() { return txn_id; }
    public void setTxnId(String txn_id) { this.txn_id = txn_id; }

    public String getSeqNum() { return seq_num; }
    public void setSeqNum(String seq_num) { this.seq_num = seq_num; }

    public String getAcctNum() { return acct_num; }
    public void setAcctNum(String acct_num) { this.acct_num = acct_num; }

    public String getCifId() { return cif_id; }
    public void setCifId(String cif_id) { this.cif_id = cif_id; }

    public String getEffDt() { return eff_dt; }
    public void setEffDt(String eff_dt) { this.eff_dt = eff_dt; }

    public String getPostDt() { return post_dt; }
    public void setPostDt(String post_dt) { this.post_dt = post_dt; }

    public String getPostTime() { return post_time; }
    public void setPostTime(String post_time) { this.post_time = post_time; }

    public String getTxnType() { return txn_type; }
    public void setTxnType(String txn_type) { this.txn_type = txn_type; }

    public String getDrCr() { return dr_cr; }
    public void setDrCr(String dr_cr) { this.dr_cr = dr_cr; }

    public BigDecimal getAmount() { return amount; }
    public void setAmount(BigDecimal amount) { this.amount = amount; }

    public BigDecimal getRunBal() { return run_bal; }
    public void setRunBal(BigDecimal run_bal) { this.run_bal = run_bal; }

    public String getChannel() { return channel; }
    public void setChannel(String channel) { this.channel = channel; }

    public String getTellerId() { return teller_id; }
    public void setTellerId(String teller_id) { this.teller_id = teller_id; }

    public String getTerminalId() { return terminal_id; }
    public void setTerminalId(String terminal_id) { this.terminal_id = terminal_id; }

    public String getAuthCode() { return auth_code; }
    public void setAuthCode(String auth_code) { this.auth_code = auth_code; }

    public String getRefNum() { return ref_num; }
    public void setRefNum(String ref_num) { this.ref_num = ref_num; }

    public String getDescription() { return description; }
    public void setDescription(String description) { this.description = description; }

    public String getBatchNum() { return batch_num; }
    public void setBatchNum(String batch_num) { this.batch_num = batch_num; }

    public String getCycleNum() { return cycle_num; }
    public void setCycleNum(String cycle_num) { this.cycle_num = cycle_num; }

    public String getGlDrAcct() { return gl_dr_acct; }
    public void setGlDrAcct(String gl_dr_acct) { this.gl_dr_acct = gl_dr_acct; }

    public String getGlCrAcct() { return gl_cr_acct; }
    public void setGlCrAcct(String gl_cr_acct) { this.gl_cr_acct = gl_cr_acct; }

    public String getRevFlag() { return rev_flag; }
    public void setRevFlag(String rev_flag) { this.rev_flag = rev_flag; }

    public String getRevOrigSeq() { return rev_orig_seq; }
    public void setRevOrigSeq(String rev_orig_seq) { this.rev_orig_seq = rev_orig_seq; }

    public String getStatus() { return status; }
    public void setStatus(String status) { this.status = status; }

    public LocalDateTime getCreatedAt() { return createdAt; }
    public void setCreatedAt(LocalDateTime createdAt) { this.createdAt = createdAt; }

    public LocalDateTime getUpdatedAt() { return updatedAt; }
    public void setUpdatedAt(LocalDateTime updatedAt) { this.updatedAt = updatedAt; }

}