// Controller for ModernizedAppRecord
const repo = require('../repositories/modernizedapprecord.repository');

exports.getAll = async (req, res) => {
    try {
        const items = await repo.findAll();
        res.json({ status: 'success', count: items.length, data: items });
    } catch (err) {
        res.status(500).json({ status: 'error', message: err.message });
    }
};

exports.getById = async (req, res) => {
    try {
        const item = await repo.findById(req.params.id);
        if (!item) return res.status(404).json({ status: 'error', message: 'Not found' });
        res.json({ status: 'success', data: item });
    } catch (err) {
        res.status(500).json({ status: 'error', message: err.message });
    }
};

exports.create = async (req, res) => {
    try {
        const item = await repo.create(req.body);
        res.status(201).json({ status: 'success', data: item });
    } catch (err) {
        res.status(400).json({ status: 'error', message: err.message });
    }
};