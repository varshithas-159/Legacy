const express = require('express');
const router = express.Router();
const controller = require('../controllers/customerrecord.controller');

router.get('/', controller.getAll);
router.get('/:id', controller.getById);
router.post('/', controller.create);

module.exports = router;