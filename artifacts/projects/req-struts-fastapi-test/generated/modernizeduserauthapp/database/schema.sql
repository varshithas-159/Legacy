-- Database Schema for modernizeduserauthapp Modernization
-- Generated dynamically from discovered legacy models and entities

CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    email VARCHAR(100),
    roles VARCHAR(100) DEFAULT 'SIE',
    status VARCHAR(20) DEFAULT 'ACTIVE',
    created_at VARCHAR(20),
    last_login VARCHAR(20)
);

CREATE TABLE IF NOT EXISTS user_sessions (
    id SERIAL PRIMARY KEY PRIMARY KEY,
    session_token VARCHAR(64) UNIQUE NOT NULL UNIQUE,
    username VARCHAR(50) NOT NULL,
    principal_name VARCHAR(50) NOT NULL,
    roles VARCHAR(100) DEFAULT 'SIE',
    is_active BOOLEAN DEFAULT TRUE,
    created_at VARCHAR(20)
);
