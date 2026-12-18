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
    private String acct_num;
    private String txn_type;
    private String txn_desc;
    private String dc_ind;
    private BigDecimal amount;
    private BigDecimal run_bal;
    private LocalDate eff_dt;
    private LocalDate post_dt;
    private String channel;
    private String teller_id;
    private String terminal_id;
    private String ref_num;
    private String status;
    private String reason_cd;
    private String gl_dr;
    private String gl_cr;
    private String reversal_flag;
    private String orig_txn_id;
    private String batch_id;

    private LocalDateTime createdAt = LocalDateTime.now();
    private LocalDateTime updatedAt = LocalDateTime.now();


    public Long getId() { return id; }
    public void setId(Long id) { this.id = id; }

    public String getTxnId() { return txn_id; }
    public void setTxnId(String txn_id) { this.txn_id = txn_id; }

    public String getAcctNum() { return acct_num; }
    public void setAcctNum(String acct_num) { this.acct_num = acct_num; }

    public String getTxnType() { return txn_type; }
    public void setTxnType(String txn_type) { this.txn_type = txn_type; }

    public String getTxnDesc() { return txn_desc; }
    public void setTxnDesc(String txn_desc) { this.txn_desc = txn_desc; }

    public String getDcInd() { return dc_ind; }
    public void setDcInd(String dc_ind) { this.dc_ind = dc_ind; }

    public BigDecimal getAmount() { return amount; }
    public void setAmount(BigDecimal amount) { this.amount = amount; }

    public BigDecimal getRunBal() { return run_bal; }
    public void setRunBal(BigDecimal run_bal) { this.run_bal = run_bal; }

    public LocalDate getEffDt() { return eff_dt; }
    public void setEffDt(LocalDate eff_dt) { this.eff_dt = eff_dt; }

    public LocalDate getPostDt() { return post_dt; }
    public void setPostDt(LocalDate post_dt) { this.post_dt = post_dt; }

    public String getChannel() { return channel; }
    public void setChannel(String channel) { this.channel = channel; }

    public String getTellerId() { return teller_id; }
    public void setTellerId(String teller_id) { this.teller_id = teller_id; }

    public String getTerminalId() { return terminal_id; }
    public void setTerminalId(String terminal_id) { this.terminal_id = terminal_id; }

    public String getRefNum() { return ref_num; }
    public void setRefNum(String ref_num) { this.ref_num = ref_num; }

    public String getStatus() { return status; }
    public void setStatus(String status) { this.status = status; }

    public String getReasonCd() { return reason_cd; }
    public void setReasonCd(String reason_cd) { this.reason_cd = reason_cd; }

    public String getGlDr() { return gl_dr; }
    public void setGlDr(String gl_dr) { this.gl_dr = gl_dr; }

    public String getGlCr() { return gl_cr; }
    public void setGlCr(String gl_cr) { this.gl_cr = gl_cr; }

    public String getReversalFlag() { return reversal_flag; }
    public void setReversalFlag(String reversal_flag) { this.reversal_flag = reversal_flag; }

    public String getOrigTxnId() { return orig_txn_id; }
    public void setOrigTxnId(String orig_txn_id) { this.orig_txn_id = orig_txn_id; }

    public String getBatchId() { return batch_id; }
    public void setBatchId(String batch_id) { this.batch_id = batch_id; }

    public LocalDateTime getCreatedAt() { return createdAt; }
    public void setCreatedAt(LocalDateTime createdAt) { this.createdAt = createdAt; }

    public LocalDateTime getUpdatedAt() { return updatedAt; }
    public void setUpdatedAt(LocalDateTime updatedAt) { this.updatedAt = updatedAt; }

}