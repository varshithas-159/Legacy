// Repository for ModernizedAppRecord
const db = require('../config/database');
const ModernizedAppRecord = require('../models/modernizedapprecord.model');

class ModernizedAppRecordRepository {
    constructor() {
        this.items = new Map();
        this.nextId = 1;
    }

    async findAll() {
        return Array.from(this.items.values());
    }

    async findById(id) {
        return this.items.get(Number(id)) || null;
    }

    async create(data) {
        const id = this.nextId++;
        const item = new ModernizedAppRecord({ ...data, id });
        this.items.set(id, item);
        return item;
    }

    async update(id, data) {
        const existing = await this.findById(id);
        if (!existing) return null;
        const updated = new ModernizedAppRecord({ ...existing, ...data, id: Number(id), updatedAt: new Date().toISOString() });
        this.items.set(Number(id), updated);
        return updated;
    }

    async delete(id) {
        return this.items.delete(Number(id));
    }
}

module.exports = new ModernizedAppRecordRepository();