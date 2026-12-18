const request = require('supertest');
const app = require('../src/app');

describe('API Health and Core Tests', () => {
    test('GET /health should return status ok', async () => {
        const response = await request(app).get('/health');
        expect(response.status).toBe(200);
        expect(response.body.status).toBe('ok');
    });

    test('GET /api/info should return service info', async () => {
        const response = await request(app).get('/api/info');
        expect(response.status).toBe(200);
        expect(response.body.framework).toBe('Express.js');
    });
});
