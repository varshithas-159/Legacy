// Model for ModernizedAppRecord mapped from entity:ModernizedAppRecord
class ModernizedAppRecord {
    constructor(data = {}) {
        this.id = data.id || null;
        this.id = data.id !== undefined ? data.id : null;
        this.code = data.code !== undefined ? data.code : null;
        this.name = data.name !== undefined ? data.name : null;
        this.status = data.status !== undefined ? data.status : null;
        this.createdAt = data.createdAt || new Date().toISOString();
        this.updatedAt = data.updatedAt || new Date().toISOString();
    }

    validate() {
        const errors = [];
        return errors;
    }
}

module.exports = ModernizedAppRecord;