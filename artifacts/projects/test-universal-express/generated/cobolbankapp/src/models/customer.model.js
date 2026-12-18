// Model for Customer mapped from entity:Customer
class Customer {
    constructor(data = {}) {
        this.id = data.id || null;
        this.id = data.id !== undefined ? data.id : null;
        this.cif_id = data.cif_id !== undefined ? data.cif_id : null;
        this.tax_id_type = data.tax_id_type !== undefined ? data.tax_id_type : null;
        this.tax_id = data.tax_id !== undefined ? data.tax_id : null;
        this.last_name = data.last_name !== undefined ? data.last_name : null;
        this.first_name = data.first_name !== undefined ? data.first_name : null;
        this.middle_initial = data.middle_initial !== undefined ? data.middle_initial : null;
        this.suffix = data.suffix !== undefined ? data.suffix : null;
        this.addr_line1 = data.addr_line1 !== undefined ? data.addr_line1 : null;
        this.addr_line2 = data.addr_line2 !== undefined ? data.addr_line2 : null;
        this.city = data.city !== undefined ? data.city : null;
        this.state = data.state !== undefined ? data.state : null;
        this.zip = data.zip !== undefined ? data.zip : null;
        this.zip4 = data.zip4 !== undefined ? data.zip4 : null;
        this.country = data.country !== undefined ? data.country : null;
        this.phone_primary = data.phone_primary !== undefined ? data.phone_primary : null;
        this.phone_alt = data.phone_alt !== undefined ? data.phone_alt : null;
        this.email = data.email !== undefined ? data.email : null;
        this.kyc_status = data.kyc_status !== undefined ? data.kyc_status : null;
        this.kyc_date = data.kyc_date !== undefined ? data.kyc_date : null;
        this.aml_risk = data.aml_risk !== undefined ? data.aml_risk : null;
        this.cra_code = data.cra_code !== undefined ? data.cra_code : null;
        this.rel_officer = data.rel_officer !== undefined ? data.rel_officer : null;
        this.segment = data.segment !== undefined ? data.segment : null;
        this.status = data.status !== undefined ? data.status : null;
        this.open_date = data.open_date !== undefined ? data.open_date : null;
        this.maint_date = data.maint_date !== undefined ? data.maint_date : null;
        this.maint_user = data.maint_user !== undefined ? data.maint_user : null;
        this.createdAt = data.createdAt || new Date().toISOString();
        this.updatedAt = data.updatedAt || new Date().toISOString();
    }

    validate() {
        const errors = [];
        return errors;
    }
}

module.exports = Customer;