from flask import Blueprint, request, jsonify
from src.main import db
from src.models.lead import Lead

lead_bp = Blueprint('lead', __name__)

@lead_bp.route('/', methods=['POST'])
def create_lead():
    data = request.get_json()
    
    lead = Lead(
        source=data['source'],
        contact_name=data.get('contact_name'),
        contact_email=data.get('contact_email'),
        contact_phone=data.get('contact_phone'),
        company_name=data.get('company_name'),
        status=data.get('status', 'New'),
        assigned_to_user_id=data.get('assigned_to_user_id'),
        notes=data.get('notes')
    )
    
    db.session.add(lead)
    db.session.commit()
    
    return jsonify({'message': 'Lead created successfully', 'lead_id': lead.id}), 201

@lead_bp.route('/webhook', methods=['POST'])
def create_lead_webhook():
    # Webhook endpoint for automated lead capture
    data = request.get_json()
    
    lead = Lead(
        source=data.get('source', 'Webhook'),
        contact_name=data.get('contact_name'),
        contact_email=data.get('contact_email'),
        contact_phone=data.get('contact_phone'),
        company_name=data.get('company_name'),
        status='New',
        notes=data.get('notes')
    )
    
    db.session.add(lead)
    db.session.commit()
    
    return jsonify({'message': 'Lead captured via webhook', 'lead_id': lead.id}), 201

@lead_bp.route('/', methods=['GET'])
def get_leads():
    leads = Lead.query.all()
    leads_data = []
    
    for lead in leads:
        leads_data.append({
            'id': lead.id,
            'source': lead.source,
            'contact_name': lead.contact_name,
            'contact_email': lead.contact_email,
            'contact_phone': lead.contact_phone,
            'company_name': lead.company_name,
            'status': lead.status,
            'assigned_to_user_id': lead.assigned_to_user_id,
            'notes': lead.notes
        })
    
    return jsonify(leads_data), 200

@lead_bp.route('/<int:lead_id>', methods=['GET'])
def get_lead(lead_id):
    lead = Lead.query.get_or_404(lead_id)
    return jsonify({
        'id': lead.id,
        'source': lead.source,
        'contact_name': lead.contact_name,
        'contact_email': lead.contact_email,
        'contact_phone': lead.contact_phone,
        'company_name': lead.company_name,
        'status': lead.status,
        'assigned_to_user_id': lead.assigned_to_user_id,
        'notes': lead.notes
    }), 200

@lead_bp.route('/<int:lead_id>', methods=['PUT'])
def update_lead(lead_id):
    lead = Lead.query.get_or_404(lead_id)
    data = request.get_json()
    
    lead.source = data.get('source', lead.source)
    lead.contact_name = data.get('contact_name', lead.contact_name)
    lead.contact_email = data.get('contact_email', lead.contact_email)
    lead.contact_phone = data.get('contact_phone', lead.contact_phone)
    lead.company_name = data.get('company_name', lead.company_name)
    lead.status = data.get('status', lead.status)
    lead.assigned_to_user_id = data.get('assigned_to_user_id', lead.assigned_to_user_id)
    lead.notes = data.get('notes', lead.notes)
    
    db.session.commit()
    
    return jsonify({'message': 'Lead updated successfully'}), 200

@lead_bp.route('/<int:lead_id>', methods=['DELETE'])
def delete_lead(lead_id):
    lead = Lead.query.get_or_404(lead_id)
    db.session.delete(lead)
    db.session.commit()
    
    return jsonify({'message': 'Lead deleted successfully'}), 200

@lead_bp.route('/stats', methods=['GET'])
def get_lead_stats():
    total_leads = Lead.query.count()
    
    # Get leads by status
    status_stats = {}
    for status in ['New', 'Qualified', 'Contacted', 'Converted']:
        count = Lead.query.filter_by(status=status).count()
        status_stats[status] = count
    
    return jsonify({
        'total_leads': total_leads,
        'leads_by_status': status_stats
    }), 200