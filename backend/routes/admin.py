from flask import Blueprint, jsonify, request
from models import get_all_students, get_all_companies, get_all_applications, get_applications_by_company, get_db_connection
import heapq

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/login', methods=['POST'])
def admin_login():
    data = request.json
    if data['email'] == 'admin@example.com' and data['password'] == 'adminpass':
        return jsonify({'message': 'Admin login successful'})
    return jsonify({'message': 'Invalid credentials'}), 401

@admin_bp.route('/students', methods=['GET'])
def admin_students():
    return jsonify(get_all_students())

@admin_bp.route('/companies', methods=['GET'])
def admin_companies():
    return jsonify(get_all_companies())

@admin_bp.route('/applications', methods=['GET'])
def admin_applications():
    return jsonify(get_all_applications())

@admin_bp.route('/shortlist/<int:company_id>', methods=['GET'])
def shortlist(company_id):
    apps = get_applications_by_company(company_id)
    
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT required_skills FROM Companies WHERE company_id = %s", (company_id,))
    company = cursor.fetchone()
    cursor.close()
    conn.close()

    if not company:
        return jsonify({'message': 'Company not found'}), 404
        
    req_skills = set(company['required_skills'].lower().split(','))
    
    pq = []
    for app in apps:
        student_skills = set(app['skills'].lower().split(','))
        match = len(student_skills.intersection(req_skills)) / len(req_skills) if req_skills else 0
        score = (float(app['cgpa']) * 0.6) + (match * 0.4)
        heapq.heappush(pq, (-score, app['student_id'], app))
        
    top_n = []
    n = min(5, len(pq))
    for _ in range(n):
        _, _, app = heapq.heappop(pq)
        top_n.append(app)
        
    return jsonify({'shortlisted': top_n})