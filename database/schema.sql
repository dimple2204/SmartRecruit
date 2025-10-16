-- Create Students Table
CREATE TABLE IF NOT EXISTS Students (
    student_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,  -- Store hashed passwords in production
    cgpa DECIMAL(3,2) NOT NULL,
    skills TEXT NOT NULL  -- Comma-separated skills, e.g., "Python,React,DSA"
);

-- Create Companies Table (added required_skills for DSA matching)
CREATE TABLE IF NOT EXISTS Companies (
    company_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    role VARCHAR(255) NOT NULL,  -- e.g., "Software Engineer"
    location VARCHAR(255) NOT NULL,
    required_skills TEXT NOT NULL  -- Comma-separated, e.g., "Python,React"
);

-- Create Applications Table
CREATE TABLE IF NOT EXISTS Applications (
    application_id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    company_id INT NOT NULL,
    status ENUM('Pending', 'Shortlisted', 'Rejected') DEFAULT 'Pending',
    FOREIGN KEY (student_id) REFERENCES Students(student_id),
    FOREIGN KEY (company_id) REFERENCES Companies(company_id)
);

-- Optional: Insert sample data for testing
INSERT INTO Students (name, email, password, cgpa, skills) VALUES
('John Doe', 'john@example.com', 'pass123', 8.5, 'Python,React,DSA'),
('Jane Smith', 'jane@example.com', 'pass123', 9.0, 'Java,Angular,ML');

INSERT INTO Companies (name, email, password, role, location, required_skills) VALUES
('Accenture', 'accenture@example.com', 'pass123', 'Software Engineer', 'Bangalore', 'Python,React'),
('Coforge', 'coforge@example.com', 'pass123', 'Data Analyst', 'Noida', 'Python,ML');

INSERT INTO Applications (student_id, company_id) VALUES (1, 1), (2, 1);