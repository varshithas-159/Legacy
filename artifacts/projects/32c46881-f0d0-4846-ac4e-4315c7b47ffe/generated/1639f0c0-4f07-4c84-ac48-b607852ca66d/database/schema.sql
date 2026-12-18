-- Database Schema for 1639f0c0-4f07-4c84-ac48-b607852ca66d Modernization
-- Generated dynamically from discovered legacy models and entities

CREATE TABLE IF NOT EXISTS owners (
    id SERIAL PRIMARY KEY PRIMARY KEY,
    first_name VARCHAR(30) NOT NULL,
    last_name VARCHAR(30) NOT NULL,
    address VARCHAR(255) NOT NULL,
    city VARCHAR(80) NOT NULL,
    telephone VARCHAR(255) NOT NULL,
    pets VARCHAR(255)
);

CREATE TABLE IF NOT EXISTS pets (
    id SERIAL PRIMARY KEY PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    birth_date DATE,
    type_id INTEGER,
    visits VARCHAR(255),
    owner_id INTEGER
);

CREATE INDEX IF NOT EXISTS idx_pets_type_id ON pets(type_id);
CREATE INDEX IF NOT EXISTS idx_pets_owner_id ON pets(owner_id);

CREATE TABLE IF NOT EXISTS types (
    id SERIAL PRIMARY KEY PRIMARY KEY,
    name VARCHAR(255) NOT NULL
);

CREATE TABLE IF NOT EXISTS visits (
    id SERIAL PRIMARY KEY PRIMARY KEY,
    date DATE,
    description VARCHAR(255) NOT NULL,
    pet_id INTEGER
);

CREATE INDEX IF NOT EXISTS idx_visits_pet_id ON visits(pet_id);

CREATE TABLE IF NOT EXISTS specialties (
    id SERIAL PRIMARY KEY PRIMARY KEY,
    name VARCHAR(255) NOT NULL
);

CREATE TABLE IF NOT EXISTS vets (
    id SERIAL PRIMARY KEY PRIMARY KEY,
    first_name VARCHAR(30) NOT NULL,
    last_name VARCHAR(30) NOT NULL,
    specialties VARCHAR(255)
);
