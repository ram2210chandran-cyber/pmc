CREATE DATABASE IF NOT EXISTS web;
USE web;

CREATE TABLE IF NOT EXISTS admins (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL
);

CREATE TABLE IF NOT EXISTS certificates (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_name VARCHAR(100) NOT NULL,
    register_number VARCHAR(50) NOT NULL,
    department VARCHAR(100) NOT NULL,
    year_of_study VARCHAR(20) NOT NULL,
    certificate_type VARCHAR(50) NOT NULL,
    event_name VARCHAR(255) NOT NULL,
    organizer VARCHAR(255) NOT NULL,
    event_date DATE NOT NULL,
    level VARCHAR(50) NOT NULL,
    certificate_id VARCHAR(100) NOT NULL UNIQUE,
    remarks TEXT,
    submission_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
