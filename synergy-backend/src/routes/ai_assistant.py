from flask import Blueprint, request, jsonify, stream_with_context, Response
import openai
import os
from src.main import db
from src.models.deal import Deal
from src.models.company import Company
from src.models.user import User
import json

ai_assistant_bp = Blueprint('ai_assistant', __name__)

# Initialize OpenAI client (in production, use environment variables)
# openai.api_key = os.environ.get('OPENAI_API_KEY')

class SynergyAIAssistant:
    def __init__(self):
        self.context = {}
        self.conversation_history = []
    
    def get_deal_context(self, deal_id):
        """Get relevant context about a deal"""
        deal = Deal.query.get(deal_id)
        if not deal:
            return None
            
        buyer = Company.query.get(deal.buyer_id)
        seller = Company.query.get(deal.seller_id)
        broker = User.query.get(deal.broker_id)
        
        return {
            'deal_title': deal.title,
            'deal_description': deal.description,
            'deal_status': deal.status,
            'deal_value': deal.value,
            'deal_currency': deal.currency,
            'buyer_name': buyer.name if buyer else None,
            'seller_name': seller.name if seller else None,
            'broker_name': broker.username if broker else None
        }
    
    def get_company_context(self, company_id):
        """Get relevant context about a company"""
        company = Company.query.get(company_id)
        if not company:
            return None
            
        return {
            'company_name': company.name,
            'company_type': company.type,
            'contact_person': company.contact_person,
            'contact_email': company.contact_email,
            'due_diligence_status': company.due_diligence_status
        }
    
    def generate_response(self, user_message, context=None):
        """Generate AI response based on user message and context"""
        # In a real implementation, this would call the OpenAI API
        # For now, we'll simulate responses
        
        self.conversation_history.append({
            'role': 'user',
            'content': user_message
        })
        
        # Simple rule-based responses for demonstration
        response = self._generate_rule_based_response(user_message, context)
        
        self.conversation_history.append({
            'role': 'assistant',
            'content': response
        })
        
        return response
    
    def _generate_rule_based_response(self, message, context=None):
        """Generate a rule-based response for demonstration"""
        message_lower = message.lower()
        
        if 'deal' in message_lower and 'status' in message_lower:
            return "I can help you check the status of your deals. Could you please specify which deal you're interested in?"
        elif 'price' in message_lower or 'platts' in message_lower:
            return "Current Platts benchmark prices are updated every 15 minutes. Would you like me to show you the latest prices for a specific product?"
        elif 'help' in message_lower:
            return "I'm your Synergy AI Assistant. I can help you with:\n- Checking deal statuses\n- Reviewing market prices\n- Managing leads\n- Scheduling meetings\n- Preparing contracts\n\nWhat would you like assistance with?"
        elif 'contract' in message_lower or 'esign' in message_lower:
            return "I can help you prepare and send contracts for electronic signature. Would you like to create a new contract or check the status of existing ones?"
        elif 'lead' in message_lower:
            return "I can help you manage leads and convert them into deals. Would you like to see your current leads or create a new one?"
        else:
            return "I'm here to help you with the Synergy Supply Chain platform. I can assist with deal management, market data, contract preparation, and more. How can I help you today?"

# Initialize the AI assistant
ai_assistant = SynergyAIAssistant()

@ai_assistant_bp.route('/chat', methods=['POST'])
def chat():
    """Main chat endpoint for the AI assistant"""
    data = request.get_json()
    user_message = data.get('message', '')
    context = data.get('context', {})
    
    # Generate response
    response = ai_assistant.generate_response(user_message, context)
    
    return jsonify({
        'response': response,
        'conversation_id': 'conv_123'  # In a real implementation, this would be a real ID
    }), 200

@ai_assistant_bp.route('/deal-insights/<int:deal_id>', methods=['GET'])
def get_deal_insights(deal_id):
    """Get AI-generated insights for a specific deal"""
    context = ai_assistant.get_deal_context(deal_id)
    if not context:
        return jsonify({'error': 'Deal not found'}), 404
    
    # Simulate AI insights
    insights = {
        'risk_assessment': 'Medium risk - Buyer has pending due diligence',
        'next_steps': [
            'Follow up with buyer on due diligence documents',
            'Schedule meeting with seller to discuss terms',
            'Prepare preliminary contract draft'
        ],
        'market_context': f'Current {context["deal_title"]} market prices are favorable for this deal type',
        'historical_comparison': 'Similar deals closed in 45 days on average'
    }
    
    return jsonify(insights), 200

@ai_assistant_bp.route('/market-analysis', methods=['POST'])
def market_analysis():
    """Get AI-powered market analysis"""
    data = request.get_json()
    product_type = data.get('product_type', 'Jet A1')
    
    # Simulate market analysis
    analysis = {
        'product': product_type,
        'trend': 'Bullish' if 'Jet' in product_type else 'Stable',
        'key_factors': [
            'Geopolitical tensions affecting supply',
            'Seasonal demand patterns',
            'Currency fluctuations'
        ],
        'recommendation': f'Consider securing contracts for {product_type} in the next 7 days for optimal pricing',
        'forecast': 'Prices expected to rise 2-3% in the next 30 days'
    }
    
    return jsonify(analysis), 200

@ai_assistant_bp.route('/contract-draft', methods=['POST'])
def contract_draft():
    """AI-powered contract drafting assistance"""
    data = request.get_json()
    deal_id = data.get('deal_id')
    
    context = ai_assistant.get_deal_context(deal_id) if deal_id else None
    
    # Simulate contract draft suggestions
    suggestions = {
        'clauses': [
            'Force majeure clause for supply disruptions',
            'Quality specifications based on ISO standards',
            'Payment terms with 30-day net period',
            'Termination conditions for both parties'
        ],
        'pricing_structure': 'Fixed price with annual adjustment clause',
        'delivery_terms': 'CIF (Cost, Insurance, and Freight) for international shipments',
        'dispute_resolution': 'Arbitration in Singapore or London'
    }
    
    return jsonify(suggestions), 200