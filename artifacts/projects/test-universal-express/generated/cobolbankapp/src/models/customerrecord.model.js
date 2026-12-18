// Model for customerrecord mapped from table:customer_record
class customerrecord {
    constructor(data = {}) {
        this.id = data.id || null;
        this.name = data.name || null;
        this.createdAt = data.createdAt || new Date().toISOString();
        this.updatedAt = data.updatedAt || new Date().toISOString();
    }

    validate() {
        const errors = [];
        return errors;
    }
}

module.exports = customerrecord;