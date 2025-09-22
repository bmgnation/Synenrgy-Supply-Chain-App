from flask import Blueprint, jsonify
from src.main import db
from src.models.deal import Deal
from src.models.lead import Lead
from src.models.company import Company
from src.models.platts_price import PlattsPrice
from datetime import datetime, timedelta
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os

alerts_bp = Blueprint('alerts', __name__)

class IntelligentAlertingSystem:
    """System for generating intelligent alerts and notifications"""
    
    def __init__(self):
        self.alerts = []
    
    def check_deal_milestones(self):
        """Check for deal milestones and generate alerts"""
        alerts = []
        
        # Check for deals that need attention (status changes, deadlines)
        upcoming_deals = db.session.query(Deal).filter(
            Deal.end_date <= datetime.now() + timedelta(days=7),
            Deal.status != 'Closed'
        ).all()
        
        for deal in upcoming_deals:
            days_until_end = (deal.end_date - datetime.now()).days if deal.end_date else 0
            if days_until_end <= 7 and days_until_end >= 0:
                alerts.append({
                    'type': 'deal_deadline',
                    'severity': 'high' if days_until_end <= 3 else 'medium',
                    'message': f'Deal "{deal.title}" expires in {days_until_end} days',
                    'deal_id': deal.id,
                    'action_required': True
                })
        
        # Check for stalled deals (no status update in 14 days)
        stalled_deals = db.session.query(Deal).filter(
            Deal.updated_at <= datetime.now() - timedelta(days=14),
            Deal.status != 'Closed'
        ).all()
        
        for deal in stalled_deals:
            alerts.append({
                'type': 'stalled_deal',
                'severity': 'medium',
                'message': f'Deal "{deal.title}" has not been updated in 14 days',
                'deal_id': deal.id,
                'action_required': True
            })
        
        return alerts
    
    def check_due_diligence_status(self):
        """Check for due diligence status changes"""
        alerts = []
        
        # Check for companies with pending due diligence for more than 10 days
        pending_companies = db.session.query(Company).filter(
            Company.due_diligence_status == 'Pending'
        ).all()
        
        for company in pending_companies:
            # In a real implementation, we would check when the DD was requested
            # For now, we'll generate a generic alert
            alerts.append({
                'type': 'due_diligence_reminder',
                'severity': 'medium',
                'message': f'Due diligence for {company.name} is still pending',
                'company_id': company.id,
                'action_required': True
            })
        
        return alerts
    
    def check_lead_follow_up(self):
        """Check for leads requiring follow-up"""
        alerts = []
        
        # Check for new leads that haven't been contacted
        new_leads = db.session.query(Lead).filter(
            Lead.status == 'New',
            Lead.created_at <= datetime.now() - timedelta(days=1)
        ).all()
        
        for lead in new_leads:
            alerts.append({
                'type': 'lead_follow_up',
                'severity': 'medium',
                'message': f'New lead from {lead.company_name} requires follow-up',
                'lead_id': lead.id,
                'action_required': True
            })
        
        return alerts
    
    def check_price_anomalies(self):
        """Check for significant price changes"""
        alerts = []
        
        # Get the latest prices and compare with previous day
        products = ['Brent', 'WTI', 'Jet A1', 'EN590', 'D6', 'LNG', 'LPG']
        
        for product in products:
            # Get today's latest price
            today_price = db.session.query(PlattsPrice).filter(
                PlattsPrice.product_type == product,
                PlattsPrice.date >= datetime.now() - timedelta(days=1)
            ).order_by(PlattsPrice.date.desc()).first()
            
            # Get yesterday's price
            yesterday_price = db.session.query(PlattsPrice).filter(
                PlattsPrice.product_type == product,
                PlattsPrice.date >= datetime.now() - timedelta(days=2),
                PlattsPrice.date <= datetime.now() - timedelta(days=1)
            ).order_by(PlattsPrice.date.desc()).first()
            
            if today_price and yesterday_price:
                price_change = ((today_price.price - yesterday_price.price) / yesterday_price.price) * 100
                
                # Alert if change is more than 5%
                if abs(price_change) >= 5:
                    direction = 'increase' if price_change > 0 else 'decrease'
                    alerts.append({
                        'type': 'price_anomaly',
                        'severity': 'high' if abs(price_change) >= 10 else 'medium',
                        'message': f'{product} price {direction}d by {abs(price_change):.2f}%',
                        'product_type': product,
                        'current_price': today_price.price,
                        'action_required': True
                    })
        
        return alerts
    
    def generate_all_alerts(self):
        """Generate all types of alerts"""
        all_alerts = []
        all_alerts.extend(self.check_deal_milestones())
        all_alerts.extend(self.check_due_diligence_status())
        all_alerts.extend(self.check_lead_follow_up())
        all_alerts.extend(self.check_price_anomalies())
        
        # Sort by severity (high first)
        severity_order = {'high': 0, 'medium': 1, 'low': 2}
        all_alerts.sort(key=lambda x: severity_order.get(x['severity'], 2))
        
        return all_alerts
    
    def send_email_alert(self, recipient_email, subject, message):
        """Send email alert (simplified implementation)"""
        # In a real implementation, you would use SMTP with proper credentials
        try:
            # This is a placeholder - in production, implement actual email sending
            print(f"Email alert sent to {recipient_email}: {subject}")
            return True
        except Exception as e:
            print(f"Failed to send email alert: {str(e)}")
            return False

# Initialize the alerting system
alerting_system = IntelligentAlertingSystem()

@alerts_bp.route('/generate', methods=['GET'])
def generate_alerts():
    """Generate and return all alerts"""
    alerts = alerting_system.generate_all_alerts()
    return jsonify({
        'alerts': alerts,
        'count': len(alerts),
        'generated_at': datetime.now().isoformat()
    }), 200

@alerts_bp.route('/deal/<int:deal_id>/milestones', methods=['GET'])
def get_deal_milestones(deal_id):
    """Get specific alerts for a deal"""
    deal = db.session.query(Deal).get(deal_id)
    if not deal:
        return jsonify({'error': 'Deal not found'}), 404
    
    # Generate deal-specific alerts
    alerts = []
    
    # Check deadline
    if deal.end_date:
        days_until_end = (deal.end_date - datetime.now()).days
        if days_until_end <= 7 and days_until_end >= 0:
            alerts.append({
                'type': 'deal_deadline',
                'severity': 'high' if days_until_end <= 3 else 'medium',
                'message': f'Deal "{deal.title}" expires in {days_until_end} days',
                'days_until_end': days_until_end
            })
    
    # Check status duration
    if deal.updated_at:
        days_since_update = (datetime.now() - deal.updated_at).days
        if days_since_update >= 14 and deal.status != 'Closed':
            alerts.append({
                'type': 'stalled_deal',
                'severity': 'medium',
                'message': f'Deal "{deal.title}" has not been updated in {days_since_update} days',
                'days_since_update': days_since_update
            })
    
    return jsonify({
        'deal_id': deal_id,
        'deal_title': deal.title,
        'alerts': alerts
    }), 200

@alerts_bp.route('/acknowledge/<int:alert_id>', methods=['POST'])
def acknowledge_alert(alert_id):
    """Acknowledge an alert (mark as read)"""
    # In a real implementation, you would store alert states in the database
    return jsonify({
        'message': f'Alert {alert_id} acknowledged',
        'acknowledged_at': datetime.now().isoformat()
    }), 200