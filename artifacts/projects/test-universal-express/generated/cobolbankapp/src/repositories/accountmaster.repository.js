// Repository for accountmaster
const db = require('../config/database');
const accountmaster = require('../models/accountmaster.model');

class accountmasterRepository {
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
        const item = new accountmaster({ ...data, id });
        this.items.set(id, item);
        return item;
    }

    async update(id, data) {
        const existing = await this.findById(id);
        if (!existing) return null;
        const updated = new accountmaster({ ...existing, ...data, id: Number(id), updatedAt: new Date().toISOString() });
        this.items.set(Number(id), updated);
        return updated;
    }

    async delete(id) {
        return this.items.delete(Number(id));
    }
}

module.exports = new accountmasterRepository();