from flask import Blueprint, request, jsonify
from models import create_student, get_student_by_email, get_all_students, update_student, delete_student

student_bp = Blueprint('student', __name__)

@student_bp.route('/signup', methods=['POST'])
def signup():
    data = request.json
    create_student(data['name'], data['email'], data['password'], data['cgpa'], data['skills'])
    return jsonify({'message': 'Student registered'}), 201

@student_bp.route('/login', methods=['POST'])
def login():
    data = request.json
    student = get_student_by_email(data['email'])
    if student and student['password'] == data['password']:
        return jsonify({'message': 'Login successful', 'student': student})
    return jsonify({'message': 'Invalid credentials'}), 401

@student_bp.route('/', methods=['GET'])
def get_students():
    return jsonify(get_all_students())

@student_bp.route('/<int:student_id>', methods=['PUT'])
def update(student_id):
    data = request.json
    update_student(student_id, data['name'], data['email'], data['cgpa'], data['skills'])
    return jsonify({'message': 'Updated'})

@student_bp.route('/<int:student_id>', methods=['DELETE'])
def delete(student_id):
    delete_student(student_id)
    return jsonify({'message': 'Deleted'})