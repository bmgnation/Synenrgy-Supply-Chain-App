from flask import Blueprint, request, jsonify
from src.main import db
from src.models.deal import Deal

deal_bp = Blueprint('deal', __name__)

@deal_bp.route('/', methods=['POST'])
def create_deal():
    data = request.get_json()
    
    deal = Deal(
        title=data['title'],
        description=data.get('description'),
        buyer_id=data['buyer_id'],
        seller_id=data['seller_id'],
        broker_id=data['broker_id'],
        status=data.get('status', 'Prospect'),
        value=data.get('value'),
        currency=data.get('currency'),
        start_date=data.get('start_date'),
        end_date=data.get('end_date'),
        documents=data.get('documents')
    )
    
    db.session.add(deal)
    db.session.commit()
    
    return jsonify({'message': 'Deal created successfully', 'deal_id': deal.id}), 201

@deal_bp.route('/', methods=['GET'])
def get_deals():
    deals = Deal.query.all()
    deals_data = []
    
    for deal in deals:
        deals_data.append({
            'id': deal.id,
            'title': deal.title,
            'description': deal.description,
            'buyer_id': deal.buyer_id,
            'seller_id': deal.seller_id,
            'broker_id': deal.broker_id,
            'status': deal.status,
            'value': deal.value,
            'currency': deal.currency,
            'start_date': deal.start_date.isoformat() if deal.start_date else None,
            'end_date': deal.end_date.isoformat() if deal.end_date else None,
            'documents': deal.documents
        })
    
    return jsonify(deals_data), 200

@deal_bp.route('/<int:deal_id>', methods=['GET'])
def get_deal(deal_id):
    deal = Deal.query.get_or_404(deal_id)
    return jsonify({
        'id': deal.id,
        'title': deal.title,
        'description': deal.description,
        'buyer_id': deal.buyer_id,
        'seller_id': deal.seller_id,
        'broker_id': deal.broker_id,
        'status': deal.status,
        'value': deal.value,
        'currency': deal.currency,
        'start_date': deal.start_date.isoformat() if deal.start_date else None,
        'end_date': deal.end_date.isoformat() if deal.end_date else None,
        'documents': deal.documents
    }), 200

@deal_bp.route('/<int:deal_id>', methods=['PUT'])
def update_deal(deal_id):
    deal = Deal.query.get_or_404(deal_id)
    data = request.get_json()
    
    deal.title = data.get('title', deal.title)
    deal.description = data.get('description', deal.description)
    deal.buyer_id = data.get('buyer_id', deal.buyer_id)
    deal.seller_id = data.get('seller_id', deal.seller_id)
    deal.broker_id = data.get('broker_id', deal.broker_id)
    deal.status = data.get('status', deal.status)
    deal.value = data.get('value', deal.value)
    deal.currency = data.get('currency', deal.currency)
    deal.start_date = data.get('start_date', deal.start_date)
    deal.end_date = data.get('end_date', deal.end_date)
    deal.documents = data.get('documents', deal.documents)
    
    db.session.commit()
    
    return jsonify({'message': 'Deal updated successfully'}), 200

@deal_bp.route('/<int:deal_id>', methods=['DELETE'])
def delete_deal(deal_id):
    deal = Deal.query.get_or_404(deal_id)
    db.session.delete(deal)
    db.session.commit()
    
    return jsonify({'message': 'Deal deleted successfully'}), 200

@deal_bp.route('/stats', methods=['GET'])
def get_deal_stats():
    total_deals = Deal.query.count()
    
    # Get deals by status
    status_stats = {}
    for status in ['Prospect', 'Negotiation', 'CPA Approved', 'Closed']:
        count = Deal.query.filter_by(status=status).count()
        status_stats[status] = count
    
    return jsonify({
        'total_active_deals': total_deals,
        'deals_by_status': status_stats
    }), 200