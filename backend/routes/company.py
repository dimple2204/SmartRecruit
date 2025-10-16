from flask import Blueprint, request, jsonify
from models import create_company, get_company_by_email, get_all_companies

company_bp = Blueprint('company', __name__)

@company_bp.route('/signup', methods=['POST'])
def signup():
    data = request.json
    create_company(data['name'], data['email'], data['password'], data['role'], data['location'], data['required_skills'])
    return jsonify({'message': 'Company registered'}), 201

@company_bp.route('/login', methods=['POST'])
def login():
    data = request.json
    company = get_company_by_email(data['email'])
    if company and company['password'] == data['password']:
        return jsonify({'message': 'Login successful', 'company': company})
    return jsonify({'message': 'Invalid credentials'}), 401

@company_bp.route('/', methods=['GET'])
def get_companies():
    return jsonify(get_all_companies())