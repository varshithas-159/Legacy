package com.example.entity;

import jakarta.persistence.*;
import java.time.LocalDateTime;

@Entity
@Table(name = "customer")
public class Customer {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    private String cif_id;
    private String tax_id_type;
    private String tax_id;
    private String last_name;
    private String first_name;
    private String middle_initial;
    private String suffix;
    private String addr_line1;
    private String addr_line2;
    private String city;
    private String state;
    private String zip;
    private String zip4;
    private String country;
    private String phone_primary;
    private String phone_alt;
    private String email;
    private String kyc_status;
    private LocalDate kyc_date;
    private String aml_risk;
    private String cra_code;
    private String rel_officer;
    private String segment;
    private String status;
    private LocalDate open_date;
    private LocalDate maint_date;
    private String maint_user;

    private LocalDateTime createdAt = LocalDateTime.now();
    private LocalDateTime updatedAt = LocalDateTime.now();


    public Long getId() { return id; }
    public void setId(Long id) { this.id = id; }

    public String getCifId() { return cif_id; }
    public void setCifId(String cif_id) { this.cif_id = cif_id; }

    public String getTaxIdType() { return tax_id_type; }
    public void setTaxIdType(String tax_id_type) { this.tax_id_type = tax_id_type; }

    public String getTaxId() { return tax_id; }
    public void setTaxId(String tax_id) { this.tax_id = tax_id; }

    public String getLastName() { return last_name; }
    public void setLastName(String last_name) { this.last_name = last_name; }

    public String getFirstName() { return first_name; }
    public void setFirstName(String first_name) { this.first_name = first_name; }

    public String getMiddleInitial() { return middle_initial; }
    public void setMiddleInitial(String middle_initial) { this.middle_initial = middle_initial; }

    public String getSuffix() { return suffix; }
    public void setSuffix(String suffix) { this.suffix = suffix; }

    public String getAddrLine1() { return addr_line1; }
    public void setAddrLine1(String addr_line1) { this.addr_line1 = addr_line1; }

    public String getAddrLine2() { return addr_line2; }
    public void setAddrLine2(String addr_line2) { this.addr_line2 = addr_line2; }

    public String getCity() { return city; }
    public void setCity(String city) { this.city = city; }

    public String getState() { return state; }
    public void setState(String state) { this.state = state; }

    public String getZip() { return zip; }
    public void setZip(String zip) { this.zip = zip; }

    public String getZip4() { return zip4; }
    public void setZip4(String zip4) { this.zip4 = zip4; }

    public String getCountry() { return country; }
    public void setCountry(String country) { this.country = country; }

    public String getPhonePrimary() { return phone_primary; }
    public void setPhonePrimary(String phone_primary) { this.phone_primary = phone_primary; }

    public String getPhoneAlt() { return phone_alt; }
    public void setPhoneAlt(String phone_alt) { this.phone_alt = phone_alt; }

    public String getEmail() { return email; }
    public void setEmail(String email) { this.email = email; }

    public String getKycStatus() { return kyc_status; }
    public void setKycStatus(String kyc_status) { this.kyc_status = kyc_status; }

    public LocalDate getKycDate() { return kyc_date; }
    public void setKycDate(LocalDate kyc_date) { this.kyc_date = kyc_date; }

    public String getAmlRisk() { return aml_risk; }
    public void setAmlRisk(String aml_risk) { this.aml_risk = aml_risk; }

    public String getCraCode() { return cra_code; }
    public void setCraCode(String cra_code) { this.cra_code = cra_code; }

    public String getRelOfficer() { return rel_officer; }
    public void setRelOfficer(String rel_officer) { this.rel_officer = rel_officer; }

    public String getSegment() { return segment; }
    public void setSegment(String segment) { this.segment = segment; }

    public String getStatus() { return status; }
    public void setStatus(String status) { this.status = status; }

    public LocalDate getOpenDate() { return open_date; }
    public void setOpenDate(LocalDate open_date) { this.open_date = open_date; }

    public LocalDate getMaintDate() { return maint_date; }
    public void setMaintDate(LocalDate maint_date) { this.maint_date = maint_date; }

    public String getMaintUser() { return maint_user; }
    public void setMaintUser(String maint_user) { this.maint_user = maint_user; }

    public LocalDateTime getCreatedAt() { return createdAt; }
    public void setCreatedAt(LocalDateTime createdAt) { this.createdAt = createdAt; }

    public LocalDateTime getUpdatedAt() { return updatedAt; }
    public void setUpdatedAt(LocalDateTime updatedAt) { this.updatedAt = updatedAt; }

}