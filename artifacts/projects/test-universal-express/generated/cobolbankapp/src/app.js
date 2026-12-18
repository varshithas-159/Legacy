const express = require('express');
const cors = require('cors');
const helmet = require('helmet');
const morgan = require('morgan');

const customerrecordRoutes = require('./routes/customerrecord.routes');
const transactionlogRoutes = require('./routes/transactionlog.routes');
const accountmasterRoutes = require('./routes/accountmaster.routes');
const customerRoutes = require('./routes/customer.routes');
const accountRoutes = require('./routes/account.routes');
const transactionRoutes = require('./routes/transaction.routes');
const actionRoutes = require('./routes/actions.routes');

const app = express();

app.use(helmet());
app.use(cors());
app.use(express.json());
app.use(morgan('dev'));

// Health check
app.get('/health', (req, res) => {
    res.json({ status: 'ok', service: 'cobolbankapp', timestamp: new Date().toISOString() });
});

app.get('/api/info', (req, res) => {
    res.json({
        name: 'cobolbankapp',
        framework: 'Express.js',
        runtime: 'Node.js',
        version: '1.0.0'
    });
});

app.use('/api/customerrecords', customerrecordRoutes);
app.use('/api/transactionlogs', transactionlogRoutes);
app.use('/api/accountmasters', accountmasterRoutes);
app.use('/api/customers', customerRoutes);
app.use('/api/accounts', accountRoutes);
app.use('/api/transactions', transactionRoutes);
app.use('/api', actionRoutes);

// Global error handler
app.use((err, req, res, next) => {
    console.error(err.stack);
    res.status(500).json({ error: 'Internal Server Error', message: err.message });
});

module.exports = app;