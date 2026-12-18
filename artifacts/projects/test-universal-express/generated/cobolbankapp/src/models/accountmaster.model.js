// Model for accountmaster mapped from table:account_master
class accountmaster {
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

module.exports = accountmaster;