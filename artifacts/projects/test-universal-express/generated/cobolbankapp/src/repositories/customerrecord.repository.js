// Repository for customerrecord
const db = require('../config/database');
const customerrecord = require('../models/customerrecord.model');

class customerrecordRepository {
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
        const item = new customerrecord({ ...data, id });
        this.items.set(id, item);
        return item;
    }

    async update(id, data) {
        const existing = await this.findById(id);
        if (!existing) return null;
        const updated = new customerrecord({ ...existing, ...data, id: Number(id), updatedAt: new Date().toISOString() });
        this.items.set(Number(id), updated);
        return updated;
    }

    async delete(id) {
        return this.items.delete(Number(id));
    }
}

module.exports = new customerrecordRepository();