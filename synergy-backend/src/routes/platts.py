from flask import Blueprint, request, jsonify
from src.main import db
from src.models.platts_price import PlattsPrice
from datetime import datetime, timedelta
import threading
import time
import random

platts_bp = Blueprint('platts', __name__)

# In-memory storage for real-time prices (in a production environment, this would be Redis or similar)
real_time_prices = {}

def update_real_time_prices():
    """Simulate real-time price updates"""
    products = ['Brent', 'WTI', 'Jet A1', 'EN590', 'D6', 'LNG', 'LPG']
    base_prices = {
        'Brent': 90.50,
        'WTI': 88.75,
        'Jet A1': 850.50,
        'EN590': 820.25,
        'D6': 750.00,
        'LNG': 3.25,
        'LPG': 650.00
    }
    
    while True:
        for product in products:
            # Add some random variation to the base price
            variation = random.uniform(-1.0, 1.0)
            new_price = base_prices[product] + variation
            
            # Update in-memory storage
            real_time_prices[product] = {
                'price': round(new_price, 2),
                'timestamp': datetime.now().isoformat(),
                'unit': get_unit_for_product(product),
                'currency': 'USD'
            }
        
        # Wait 15 seconds before next update
        time.sleep(15)

def get_unit_for_product(product):
    units = {
        'Brent': 'barrel',
        'WTI': 'barrel',
        'Jet A1': 'MT',
        'EN590': 'MT',
        'D6': 'MT',
        'LNG': 'MMBtu',
        'LPG': 'MT'
    }
    return units.get(product, 'MT')

# Start the real-time price update thread
price_update_thread = threading.Thread(target=update_real_time_prices, daemon=True)
price_update_thread.start()

@platts_bp.route('/current', methods=['GET'])
def get_current_prices():
    # Return real-time prices from memory
    prices = []
    for product, data in real_time_prices.items():
        prices.append({
            'product_type': product,
            'price': data['price'],
            'unit': data['unit'],
            'currency': data['currency'],
            'timestamp': data['timestamp']
        })
    
    # If no real-time data yet, return from database
    if not prices:
        # Get the latest prices for each product type from database
        latest_prices = db.session.query(
            PlattsPrice.product_type,
            db.func.max(PlattsPrice.date).label('latest_date')
        ).group_by(PlattsPrice.product_type).all()
        
        for product_type, latest_date in latest_prices:
            price_record = PlattsPrice.query.filter_by(
                product_type=product_type,
                date=latest_date
            ).first()
            
            if price_record:
                prices.append({
                    'product_type': price_record.product_type,
                    'price': price_record.price,
                    'unit': price_record.unit,
                    'currency': price_record.currency,
                    'timestamp': price_record.date.isoformat()
                })
    
    return jsonify(prices), 200

@platts_bp.route('/history/<product_type>', methods=['GET'])
def get_price_history(product_type):
    days = request.args.get('days', 30, type=int)
    start_date = datetime.now() - timedelta(days=days)
    
    prices = PlattsPrice.query.filter(
        PlattsPrice.product_type == product_type,
        PlattsPrice.date >= start_date
    ).order_by(PlattsPrice.date.desc()).all()
    
    prices_data = []
    for price in prices:
        prices_data.append({
            'id': price.id,
            'product_type': price.product_type,
            'price': price.price,
            'unit': price.unit,
            'currency': price.currency,
            'source': price.source,
            'date': price.date.isoformat()
        })
    
    return jsonify(prices_data), 200

@platts_bp.route('/seed', methods=['POST'])
def seed_prices():
    # Populate database with mock data for 7 major oil/gas products over 30 days
    products = [
        {'type': 'Brent', 'unit': 'barrel', 'currency': 'USD'},
        {'type': 'WTI', 'unit': 'barrel', 'currency': 'USD'},
        {'type': 'Jet A1', 'unit': 'MT', 'currency': 'USD'},
        {'type': 'EN590', 'unit': 'MT', 'currency': 'USD'},
        {'type': 'D6', 'unit': 'MT', 'currency': 'USD'},
        {'type': 'LNG', 'unit': 'MMBtu', 'currency': 'USD'},
        {'type': 'LPG', 'unit': 'MT', 'currency': 'USD'}
    ]
    
    # Generate mock prices for the last 30 days
    base_prices = {
        'Brent': 90.50,
        'WTI': 88.75,
        'Jet A1': 850.50,
        'EN590': 820.25,
        'D6': 750.00,
        'LNG': 3.25,
        'LPG': 650.00
    }
    
    for i in range(30):
        date = datetime.now() - timedelta(days=30-i)
        for product in products:
            # Add some random variation to the base price
            variation = random.uniform(-2.0, 2.0)
            price_value = base_prices[product['type']] + variation
            
            price = PlattsPrice(
                product_type=product['type'],
                price=round(price_value, 2),
                unit=product['unit'],
                currency=product['currency'],
                source='Mock Data',
                date=date
            )
            
            db.session.add(price)
    
    db.session.commit()
    
    return jsonify({'message': 'Mock Platts prices seeded successfully'}), 201

@platts_bp.route('/realtime/<product_type>', methods=['GET'])
def get_real_time_price(product_type):
    """Get real-time price for a specific product"""
    if product_type in real_time_prices:
        return jsonify({
            'product_type': product_type,
            'price': real_time_prices[product_type]['price'],
            'unit': real_time_prices[product_type]['unit'],
            'currency': real_time_prices[product_type]['currency'],
            'timestamp': real_time_prices[product_type]['timestamp']
        }), 200
    else:
        return jsonify({'error': 'Product not found'}), 404