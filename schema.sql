CREATE DATABASE IF NOT EXISTS interviewpulse CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE interviewpulse;
CREATE TABLE IF NOT EXISTS interviews (
    id VARCHAR(36) PRIMARY KEY,
    owner VARCHAR(36) NOT NULL,
    kind VARCHAR(15) NOT NULL,
    role VARCHAR(60) NOT NULL,
    difficulty VARCHAR(20) NOT NULL,
    created_at VARCHAR(32) NOT NULL,
    completed_at VARCHAR(32),
    source VARCHAR(40) NOT NULL,
    questions LONGTEXT NOT NULL,
    results LONGTEXT NOT NULL,
    version INT NOT NULL DEFAULT 0
);
