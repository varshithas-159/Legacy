const express = require('express');
const cors = require('cors');
const helmet = require('helmet');
const morgan = require('morgan');

const testsysrecordRoutes = require('./routes/testsysrecord.routes');
const actionRoutes = require('./routes/actions.routes');

const app = express();

app.use(helmet());
app.use(cors());
app.use(express.json());
app.use(morgan('dev'));

// Health check
app.get('/health', (req, res) => {
    res.json({ status: 'ok', service: 'testsys', timestamp: new Date().toISOString() });
});

app.get('/api/info', (req, res) => {
    res.json({
        name: 'testsys',
        framework: 'Express.js',
        runtime: 'Node.js',
        version: '1.0.0'
    });
});

app.use('/api/testsysrecords', testsysrecordRoutes);
app.use('/api', actionRoutes);

// Global error handler
app.use((err, req, res, next) => {
    console.error(err.stack);
    res.status(500).json({ error: 'Internal Server Error', message: err.message });
});

module.exports = app;