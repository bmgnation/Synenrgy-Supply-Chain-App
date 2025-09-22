import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from src.models.deal import Deal
from src.models.lead import Lead
from src.models.platts_price import PlattsPrice
from src.main import db

class PredictiveAnalyticsService:
    """Service for predictive analytics and business intelligence"""
    
    def __init__(self):
        pass
    
    def predict_deal_success_rate(self, buyer_id=None, seller_id=None, product_type=None):
        """Predict the success rate of deals based on historical data"""
        # Query relevant deals
        query = db.session.query(Deal)
        
        if buyer_id:
            query = query.filter(Deal.buyer_id == buyer_id)
        if seller_id:
            query = query.filter(Deal.seller_id == seller_id)
        if product_type:
            query = query.filter(Deal.title.like(f'%{product_type}%'))
            
        deals = query.all()
        
        if not deals:
            return {
                'success_rate': 0.0,
                'confidence': 0.0,
                'based_on': 0
            }
        
        # Calculate success rate (deals with status 'Closed')
        closed_deals = [d for d in deals if d.status == 'Closed']
        success_rate = len(closed_deals) / len(deals)
        
        return {
            'success_rate': round(success_rate, 2),
            'confidence': round(min(1.0, len(deals) / 50), 2),  # Confidence based on sample size
            'based_on': len(deals)
        }
    
    def forecast_lead_conversion(self):
        """Forecast lead conversion rates"""
        # Get leads from the last 90 days
        ninety_days_ago = datetime.now() - timedelta(days=90)
        leads = db.session.query(Lead).filter(Lead.created_at >= ninety_days_ago).all()
        
        if not leads:
            return {
                'conversion_rate': 0.0,
                'projected_conversions': 0,
                'confidence': 0.0
            }
        
        # Calculate conversion rate (leads converted to deals)
        converted_leads = [l for l in leads if l.status == 'Converted']
        conversion_rate = len(converted_leads) / len(leads) if leads else 0
        
        # Project conversions for next 30 days based on current lead flow
        current_month_leads = len([l for l in leads if l.created_at >= datetime.now() - timedelta(days=30)])
        projected_conversions = int(current_month_leads * conversion_rate)
        
        return {
            'conversion_rate': round(conversion_rate, 2),
            'projected_conversions': projected_conversions,
            'confidence': round(min(1.0, len(leads) / 30), 2)
        }
    
    def price_trend_analysis(self, product_type, days=30):
        """Analyze price trends for a specific product"""
        start_date = datetime.now() - timedelta(days=days)
        
        prices = db.session.query(PlattsPrice).filter(
            PlattsPrice.product_type == product_type,
            PlattsPrice.date >= start_date
        ).order_by(PlattsPrice.date).all()
        
        if len(prices) < 2:
            return {
                'trend': 'insufficient_data',
                'change_percentage': 0.0,
                'volatility': 0.0
            }
        
        # Convert to pandas for easier analysis
        df = pd.DataFrame([{
            'date': p.date,
            'price': p.price
        } for p in prices])
        
        # Calculate trend
        first_price = df['price'].iloc[0]
        last_price = df['price'].iloc[-1]
        change_percentage = ((last_price - first_price) / first_price) * 100
        
        # Calculate volatility (standard deviation of daily changes)
        df['daily_change'] = df['price'].pct_change()
        volatility = df['daily_change'].std() * 100  # Annualized volatility
        
        trend = 'upward' if change_percentage > 0 else 'downward' if change_percentage < 0 else 'stable'
        
        return {
            'trend': trend,
            'change_percentage': round(change_percentage, 2),
            'volatility': round(volatility, 2),
            'current_price': last_price,
            'price_history': df[['date', 'price']].to_dict('records')
        }
    
    def risk_assessment(self, deal_id):
        """Assess risk factors for a specific deal"""
        deal = db.session.query(Deal).get(deal_id)
        if not deal:
            return {'error': 'Deal not found'}
        
        buyer = db.session.query(Company).get(deal.buyer_id)
        seller = db.session.query(Company).get(deal.seller_id)
        
        risk_factors = []
        risk_score = 0
        
        # Buyer due diligence status
        if buyer and buyer.due_diligence_status == 'Pending':
            risk_factors.append('Buyer due diligence pending')
            risk_score += 30
        elif buyer and buyer.due_diligence_status == 'Rejected':
            risk_factors.append('Buyer failed due diligence')
            risk_score += 80
        
        # Seller due diligence status
        if seller and seller.due_diligence_status == 'Pending':
            risk_factors.append('Seller due diligence pending')
            risk_score += 30
        elif seller and seller.due_diligence_status == 'Rejected':
            risk_factors.append('Seller failed due diligence')
            risk_score += 80
        
        # Deal value (higher value = higher risk)
        if deal.value and deal.value > 10000000:  # $10M
            risk_factors.append('High-value deal')
            risk_score += 20
        elif deal.value and deal.value > 5000000:  # $5M
            risk_factors.append('Medium-value deal')
            risk_score += 10
        
        # Deal duration
        if deal.start_date and deal.end_date:
            duration = (deal.end_date - deal.start_date).days
            if duration > 365:  # More than a year
                risk_factors.append('Long-term deal')
                risk_score += 15
        
        # Determine risk level
        if risk_score >= 70:
            risk_level = 'High'
        elif risk_score >= 40:
            risk_level = 'Medium'
        else:
            risk_level = 'Low'
        
        return {
            'risk_level': risk_level,
            'risk_score': risk_score,
            'risk_factors': risk_factors,
            'recommendations': self._generate_risk_recommendations(risk_factors)
        }
    
    def _generate_risk_recommendations(self, risk_factors):
        """Generate recommendations based on risk factors"""
        recommendations = []
        
        if 'Buyer due diligence pending' in risk_factors:
            recommendations.append('Complete buyer due diligence before proceeding')
        if 'Seller due diligence pending' in risk_factors:
            recommendations.append('Complete seller due diligence before proceeding')
        if 'Buyer failed due diligence' in risk_factors or 'Seller failed due diligence' in risk_factors:
            recommendations.append('Reconsider this deal or implement additional safeguards')
        if 'High-value deal' in risk_factors:
            recommendations.append('Consider staged payments or escrow services')
        if 'Long-term deal' in risk_factors:
            recommendations.append('Include periodic review clauses in the contract')
        
        return recommendations
    
    def generate_business_intelligence_report(self):
        """Generate a comprehensive business intelligence report"""
        # Get key metrics
        total_deals = db.session.query(Deal).count()
        active_deals = db.session.query(Deal).filter(Deal.status != 'Closed').count()
        closed_deals = db.session.query(Deal).filter(Deal.status == 'Closed').count()
        
        total_leads = db.session.query(Lead).count()
        converted_leads = db.session.query(Lead).filter(Deal.status == 'Converted').count()
        
        # Calculate conversion rate
        conversion_rate = (converted_leads / total_leads * 100) if total_leads > 0 else 0
        
        # Get deal value statistics
        deals_with_value = db.session.query(Deal).filter(Deal.value.isnot(None)).all()
        total_deal_value = sum([d.value for d in deals_with_value])
        avg_deal_value = total_deal_value / len(deals_with_value) if deals_with_value else 0
        
        # Get status distribution
        status_counts = {}
        for status in ['Prospect', 'Negotiation', 'CPA Approved', 'Closed']:
            count = db.session.query(Deal).filter(Deal.status == status).count()
            status_counts[status] = count
        
        return {
            'timestamp': datetime.now().isoformat(),
            'deal_metrics': {
                'total_deals': total_deals,
                'active_deals': active_deals,
                'closed_deals': closed_deals,
                'closure_rate': round((closed_deals / total_deals * 100) if total_deals > 0 else 0, 2)
            },
            'lead_metrics': {
                'total_leads': total_leads,
                'converted_leads': converted_leads,
                'conversion_rate': round(conversion_rate, 2)
            },
            'financial_metrics': {
                'total_deal_value': total_deal_value,
                'average_deal_value': round(avg_deal_value, 2)
            },
            'deal_status_distribution': status_counts,
            'predictions': {
                'lead_conversion_forecast': self.forecast_lead_conversion(),
                'market_trends': self._get_market_trends_summary()
            }
        }
    
    def _get_market_trends_summary(self):
        """Get a summary of current market trends"""
        # Get the latest prices for major products
        products = ['Brent', 'WTI', 'Jet A1', 'EN590']
        trends = {}
        
        for product in products:
            trend_data = self.price_trend_analysis(product, days=7)
            trends[product] = {
                'trend': trend_data['trend'],
                'change': trend_data['change_percentage']
            }
        
        return trends

# Initialize the service
analytics_service = PredictiveAnalyticsService()