const express = require('express');
const router = express.Router();

router.httpmethod.get('/api/testsys_records/{code}', async (req, res) => {
    try {
        res.json({ status: 'success', operation: 'get_testsysrecord', message: 'Operation executed successfully', data: req.body || req.query });
    } catch (err) {
        res.status(500).json({ status: 'error', message: err.message });
    }
});
router.httpmethod.get('/api/testsys_records', async (req, res) => {
    try {
        res.json({ status: 'success', operation: 'list_testsys_records', message: 'Operation executed successfully', data: req.body || req.query });
    } catch (err) {
        res.status(500).json({ status: 'error', message: err.message });
    }
});
router.httpmethod.post('/api/testsys_records', async (req, res) => {
    try {
        res.json({ status: 'success', operation: 'create_testsysrecord', message: 'Operation executed successfully', data: req.body || req.query });
    } catch (err) {
        res.status(500).json({ status: 'error', message: err.message });
    }
});

module.exports = router;