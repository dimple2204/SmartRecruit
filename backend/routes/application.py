from flask import Blueprint, request, jsonify
from models import create_application, get_applications_by_company, update_application_status

application_bp = Blueprint('application', __name__)

@application_bp.route('/', methods=['POST'])
def apply():
    data = request.json
    create_application(data['student_id'], data['company_id'])
    return jsonify({'message': 'Applied'}), 201

@application_bp.route('/company/<int:company_id>', methods=['GET'])
def get_apps(company_id):
    return jsonify(get_applications_by_company(company_id))

@application_bp.route('/<int:application_id>/status', methods=['PUT'])
def update_status(application_id):
    data = request.json
    update_application_status(application_id, data['status'])
    return jsonify({'message': 'Status updated'})