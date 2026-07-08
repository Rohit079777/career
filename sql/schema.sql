-- =====================================================
-- CareerPath AI - Safe Database Schema
-- This file does NOT drop/delete existing tables or data.
-- =====================================================

CREATE EXTENSION IF NOT EXISTS pgcrypto;


-- =====================================================
-- USERS TABLE
-- Used for admin/student login, RFID login, and student management.
-- =====================================================

CREATE TABLE IF NOT EXISTS users (
    user_id SERIAL PRIMARY KEY,

    name VARCHAR(100) NOT NULL,
    username VARCHAR(50) UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    rfid_uid_hash TEXT UNIQUE,

    role VARCHAR(20) NOT NULL
        CHECK (role IN ('student', 'admin')),

    is_active BOOLEAN NOT NULL DEFAULT TRUE,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


-- =====================================================
-- CAREERS TABLE
-- Used for career recommendations and skill matching.
-- =====================================================

CREATE TABLE IF NOT EXISTS careers (
    career_id SERIAL PRIMARY KEY,

    career VARCHAR(100) NOT NULL,
    required_skills TEXT NOT NULL,

    image TEXT,
    description TEXT,

    learn_link TEXT,
    salary VARCHAR(50)
);


-- =====================================================
-- DEFAULT USERS
-- Existing users will NOT be overwritten.
-- =====================================================

INSERT INTO users (
    name,
    username,
    password_hash,
    role,
    is_active
)
VALUES (
    'Admin',
    'admin',
    encode(digest('admin123', 'sha256'), 'hex'),
    'admin',
    TRUE
)
ON CONFLICT (username) DO NOTHING;

INSERT INTO users (
    name,
    username,
    password_hash,
    role,
    is_active
)
VALUES (
    'Rohit',
    'rohit',
    encode(digest('rohit123', 'sha256'), 'hex'),
    'student',
    TRUE
)
ON CONFLICT (username) DO NOTHING;

INSERT INTO users (
    name,
    username,
    password_hash,
    role,
    is_active
)
VALUES (
    'Darshan',
    'darshan',
    encode(digest('darshan123', 'sha256'), 'hex'),
    'student',
    TRUE
)
ON CONFLICT (username) DO NOTHING;


-- =====================================================
-- USEFUL CHECK COMMANDS
-- =====================================================

SELECT * FROM users;
SELECT COUNT(*) FROM careers;
SELECT * FROM careers LIMIT 5;
