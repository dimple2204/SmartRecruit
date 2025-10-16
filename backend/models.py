import mysql.connector
from config import Config

def get_db_connection():
    return mysql.connector.connect(
        host=Config.MYSQL_HOST,
        user=Config.MYSQL_USER,
        password=Config.MYSQL_PASSWORD,
        database=Config.MYSQL_DB
    )

# Student CRUD
def create_student(name, email, password, cgpa, skills):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO Students (name, email, password, cgpa, skills) VALUES (%s, %s, %s, %s, %s)",
                   (name, email, password, cgpa, skills))
    conn.commit()
    cursor.close()
    conn.close()

def get_student_by_email(email):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Students WHERE email = %s", (email,))
    student = cursor.fetchone()
    cursor.close()
    conn.close()
    return student

def get_all_students():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Students")
    students = cursor.fetchall()
    cursor.close()
    conn.close()
    return students

def update_student(student_id, name, email, cgpa, skills):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE Students SET name=%s, email=%s, cgpa=%s, skills=%s WHERE student_id=%s",
                   (name, email, cgpa, skills, student_id))
    conn.commit()
    cursor.close()
    conn.close()

def delete_student(student_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Students WHERE student_id=%s", (student_id,))
    conn.commit()
    cursor.close()
    conn.close()

# Company CRUD
def create_company(name, email, password, role, location, required_skills):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO Companies (name, email, password, role, location, required_skills) VALUES (%s, %s, %s, %s, %s, %s)",
                   (name, email, password, role, location, required_skills))
    conn.commit()
    cursor.close()
    conn.close()

def get_company_by_email(email):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Companies WHERE email = %s", (email,))
    company = cursor.fetchone()
    cursor.close()
    conn.close()
    return company

def get_all_companies():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Companies")
    companies = cursor.fetchall()
    cursor.close()
    conn.close()
    return companies

# Application CRUD
def create_application(student_id, company_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO Applications (student_id, company_id) VALUES (%s, %s)", (student_id, company_id))
    conn.commit()
    cursor.close()
    conn.close()

def get_applications_by_company(company_id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT a.*, s.name, s.cgpa, s.skills
        FROM Applications a
        JOIN Students s ON a.student_id = s.student_id
        WHERE a.company_id = %s
    """, (company_id,))
    apps = cursor.fetchall()
    cursor.close()
    conn.close()
    return apps

def get_all_applications():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT a.*, s.name as student_name, c.name as company_name
        FROM Applications a
        JOIN Students s ON a.student_id = s.student_id
        JOIN Companies c ON a.company_id = c.company_id
    """)
    apps = cursor.fetchall()
    cursor.close()
    conn.close()
    return apps

def update_application_status(application_id, status):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE Applications SET status=%s WHERE application_id=%s", (status, application_id))
    conn.commit()
    cursor.close()
    conn.close()