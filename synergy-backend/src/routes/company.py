from flask import Blueprint, request, jsonify
from src.main import db
from src.models.company import Company

company_bp = Blueprint('company', __name__)

@company_bp.route('/', methods=['POST'])
def create_company():
    data = request.get_json()
    
    company = Company(
        name=data['name'],
        address=data.get('address'),
        contact_person=data.get('contact_person'),
        contact_email=data.get('contact_email'),
        phone_number=data.get('phone_number'),
        type=data['type'],
        due_diligence_status=data.get('due_diligence_status', 'Pending')
    )
    
    db.session.add(company)
    db.session.commit()
    
    return jsonify({'message': 'Company created successfully', 'company_id': company.id}), 201

@company_bp.route('/', methods=['GET'])
def get_companies():
    companies = Company.query.all()
    companies_data = []
    
    for company in companies:
        companies_data.append({
            'id': company.id,
            'name': company.name,
            'address': company.address,
            'contact_person': company.contact_person,
            'contact_email': company.contact_email,
            'phone_number': company.phone_number,
            'type': company.type,
            'due_diligence_status': company.due_diligence_status
        })
    
    return jsonify(companies_data), 200

@company_bp.route('/<int:company_id>', methods=['GET'])
def get_company(company_id):
    company = Company.query.get_or_404(company_id)
    return jsonify({
        'id': company.id,
        'name': company.name,
        'address': company.address,
        'contact_person': company.contact_person,
        'contact_email': company.contact_email,
        'phone_number': company.phone_number,
        'type': company.type,
        'due_diligence_status': company.due_diligence_status
    }), 200

@company_bp.route('/<int:company_id>', methods=['PUT'])
def update_company(company_id):
    company = Company.query.get_or_404(company_id)
    data = request.get_json()
    
    company.name = data.get('name', company.name)
    company.address = data.get('address', company.address)
    company.contact_person = data.get('contact_person', company.contact_person)
    company.contact_email = data.get('contact_email', company.contact_email)
    company.phone_number = data.get('phone_number', company.phone_number)
    company.type = data.get('type', company.type)
    company.due_diligence_status = data.get('due_diligence_status', company.due_diligence_status)
    
    db.session.commit()
    
    return jsonify({'message': 'Company updated successfully'}), 200

@company_bp.route('/<int:company_id>', methods=['DELETE'])
def delete_company(company_id):
    company = Company.query.get_or_404(company_id)
    db.session.delete(company)
    db.session.commit()
    
    return jsonify({'message': 'Company deleted successfully'}), 200