package com.example.entity;

import jakarta.persistence.*;
import java.time.LocalDateTime;

@Entity
@Table(name = "account")
public class Account {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    private String acct_num;
    private String cif_id;
    private String prod_code;
    private String prod_desc;
    private String status;
    private LocalDate open_dt;
    private LocalDate close_dt;
    private BigDecimal ledger_bal;
    private BigDecimal avail_bal;
    private BigDecimal hold_bal;
    private BigDecimal uncoll_bal;
    private BigDecimal od_limit;
    private BigDecimal credit_limit;
    private BigDecimal int_rate;
    private BigDecimal int_accrued;
    private BigDecimal int_ytd;
    private BigDecimal int_prior_yr;
    private LocalDate int_last_calc;
    private LocalDate maturity_dt;
    private String cost_center;
    private String gl_acct;
    private String officer;
    private String currency;
    private String stmt_cycle;
    private LocalDate stmt_last_dt;
    private String restrict_cd;
    private Integer regd_ctr;
    private String tax_rptg;
    private String branch;
    private LocalDate last_activity_dt;
    private LocalDate maint_dt;
    private String maint_user;

    private LocalDateTime createdAt = LocalDateTime.now();
    private LocalDateTime updatedAt = LocalDateTime.now();


    public Long getId() { return id; }
    public void setId(Long id) { this.id = id; }

    public String getAcctNum() { return acct_num; }
    public void setAcctNum(String acct_num) { this.acct_num = acct_num; }

    public String getCifId() { return cif_id; }
    public void setCifId(String cif_id) { this.cif_id = cif_id; }

    public String getProdCode() { return prod_code; }
    public void setProdCode(String prod_code) { this.prod_code = prod_code; }

    public String getProdDesc() { return prod_desc; }
    public void setProdDesc(String prod_desc) { this.prod_desc = prod_desc; }

    public String getStatus() { return status; }
    public void setStatus(String status) { this.status = status; }

    public LocalDate getOpenDt() { return open_dt; }
    public void setOpenDt(LocalDate open_dt) { this.open_dt = open_dt; }

    public LocalDate getCloseDt() { return close_dt; }
    public void setCloseDt(LocalDate close_dt) { this.close_dt = close_dt; }

    public BigDecimal getLedgerBal() { return ledger_bal; }
    public void setLedgerBal(BigDecimal ledger_bal) { this.ledger_bal = ledger_bal; }

    public BigDecimal getAvailBal() { return avail_bal; }
    public void setAvailBal(BigDecimal avail_bal) { this.avail_bal = avail_bal; }

    public BigDecimal getHoldBal() { return hold_bal; }
    public void setHoldBal(BigDecimal hold_bal) { this.hold_bal = hold_bal; }

    public BigDecimal getUncollBal() { return uncoll_bal; }
    public void setUncollBal(BigDecimal uncoll_bal) { this.uncoll_bal = uncoll_bal; }

    public BigDecimal getOdLimit() { return od_limit; }
    public void setOdLimit(BigDecimal od_limit) { this.od_limit = od_limit; }

    public BigDecimal getCreditLimit() { return credit_limit; }
    public void setCreditLimit(BigDecimal credit_limit) { this.credit_limit = credit_limit; }

    public BigDecimal getIntRate() { return int_rate; }
    public void setIntRate(BigDecimal int_rate) { this.int_rate = int_rate; }

    public BigDecimal getIntAccrued() { return int_accrued; }
    public void setIntAccrued(BigDecimal int_accrued) { this.int_accrued = int_accrued; }

    public BigDecimal getIntYtd() { return int_ytd; }
    public void setIntYtd(BigDecimal int_ytd) { this.int_ytd = int_ytd; }

    public BigDecimal getIntPriorYr() { return int_prior_yr; }
    public void setIntPriorYr(BigDecimal int_prior_yr) { this.int_prior_yr = int_prior_yr; }

    public LocalDate getIntLastCalc() { return int_last_calc; }
    public void setIntLastCalc(LocalDate int_last_calc) { this.int_last_calc = int_last_calc; }

    public LocalDate getMaturityDt() { return maturity_dt; }
    public void setMaturityDt(LocalDate maturity_dt) { this.maturity_dt = maturity_dt; }

    public String getCostCenter() { return cost_center; }
    public void setCostCenter(String cost_center) { this.cost_center = cost_center; }

    public String getGlAcct() { return gl_acct; }
    public void setGlAcct(String gl_acct) { this.gl_acct = gl_acct; }

    public String getOfficer() { return officer; }
    public void setOfficer(String officer) { this.officer = officer; }

    public String getCurrency() { return currency; }
    public void setCurrency(String currency) { this.currency = currency; }

    public String getStmtCycle() { return stmt_cycle; }
    public void setStmtCycle(String stmt_cycle) { this.stmt_cycle = stmt_cycle; }

    public LocalDate getStmtLastDt() { return stmt_last_dt; }
    public void setStmtLastDt(LocalDate stmt_last_dt) { this.stmt_last_dt = stmt_last_dt; }

    public String getRestrictCd() { return restrict_cd; }
    public void setRestrictCd(String restrict_cd) { this.restrict_cd = restrict_cd; }

    public Integer getRegdCtr() { return regd_ctr; }
    public void setRegdCtr(Integer regd_ctr) { this.regd_ctr = regd_ctr; }

    public String getTaxRptg() { return tax_rptg; }
    public void setTaxRptg(String tax_rptg) { this.tax_rptg = tax_rptg; }

    public String getBranch() { return branch; }
    public void setBranch(String branch) { this.branch = branch; }

    public LocalDate getLastActivityDt() { return last_activity_dt; }
    public void setLastActivityDt(LocalDate last_activity_dt) { this.last_activity_dt = last_activity_dt; }

    public LocalDate getMaintDt() { return maint_dt; }
    public void setMaintDt(LocalDate maint_dt) { this.maint_dt = maint_dt; }

    public String getMaintUser() { return maint_user; }
    public void setMaintUser(String maint_user) { this.maint_user = maint_user; }

    public LocalDateTime getCreatedAt() { return createdAt; }
    public void setCreatedAt(LocalDateTime createdAt) { this.createdAt = createdAt; }

    public LocalDateTime getUpdatedAt() { return updatedAt; }
    public void setUpdatedAt(LocalDateTime updatedAt) { this.updatedAt = updatedAt; }

}