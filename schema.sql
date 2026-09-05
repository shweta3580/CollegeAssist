-- CollegeAssist Database Schema
-- Run this once on your MySQL database to create all the tables it needs.

CREATE TABLE intents (
    id INT AUTO_INCREMENT PRIMARY KEY,
    intent_name VARCHAR(100) NOT NULL
);

CREATE TABLE rules (
    id INT AUTO_INCREMENT PRIMARY KEY,
    intent_id INT NOT NULL,
    keyword VARCHAR(255) NOT NULL,
    FOREIGN KEY (intent_id) REFERENCES intents(id)
);

CREATE TABLE responses (
    id INT AUTO_INCREMENT PRIMARY KEY,
    intent_id INT NOT NULL,
    response_text TEXT NOT NULL,
    FOREIGN KEY (intent_id) REFERENCES intents(id)
);

CREATE TABLE college_info (
    id INT AUTO_INCREMENT PRIMARY KEY,
    category VARCHAR(100) NOT NULL,
    information TEXT NOT NULL
);

-- Example rows so you have something to test with.
-- Add more of your own after this works.

INSERT INTO intents (intent_name) VALUES
    ('GOODBYE'),
    ('COURSES'),
    ('ADMISSION'),
    ('FEES');

INSERT INTO rules (intent_id, keyword) VALUES
    (1, 'bye'),
    (2, 'course'),
    (3, 'admission'),
    (4, 'fees');

INSERT INTO responses (intent_id, response_text) VALUES
    (1, 'Goodbye! Have a nice day.'),
    (2, 'We offer courses in Computer Science, IT, and AIML.'),
    (3, 'Admissions open every June. Visit the college office for details.'),
    (4, 'Fee details vary by course. Please check the official website.');
