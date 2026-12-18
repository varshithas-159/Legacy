-- Database Schema for legacy_python_repo Modernization
-- Generated dynamically from discovered legacy models and entities

CREATE TABLE IF NOT EXISTS modernizedapp_records (
    id SERIAL PRIMARY KEY PRIMARY KEY,
    code VARCHAR(50) UNIQUE NOT NULL UNIQUE,
    name VARCHAR(150) NOT NULL,
    status VARCHAR(30) DEFAULT 'ACTIVE'
);
