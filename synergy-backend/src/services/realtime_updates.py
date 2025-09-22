from flask import Flask
from flask_socketio import SocketIO, emit, join_room, leave_room
from src.main import db
from src.models.deal import Deal
from src.models.lead import Lead
import json
import threading
import time

# Initialize SocketIO
socketio = None

def init_socketio(app):
    """Initialize SocketIO with the Flask app"""
    global socketio
    socketio = SocketIO(app, cors_allowed_origins="*")
    return socketio

class RealTimeUpdateService:
    """Service for broadcasting real-time updates"""
    
    def __init__(self):
        self.connected_users = {}
    
    def broadcast_deal_update(self, deal_id, update_type, data):
        """Broadcast deal update to all connected clients"""
        if socketio:
            update_data = {
                'deal_id': deal_id,
                'update_type': update_type,
                'data': data,
                'timestamp': time.time()
            }
            socketio.emit('deal_update', update_data, room='deals')
    
    def broadcast_lead_update(self, lead_id, update_type, data):
        """Broadcast lead update to all connected clients"""
        if socketio:
            update_data = {
                'lead_id': lead_id,
                'update_type': update_type,
                'data': data,
                'timestamp': time.time()
            }
            socketio.emit('lead_update', update_data, room='leads')
    
    def broadcast_price_update(self, product_type, price_data):
        """Broadcast price update to all connected clients"""
        if socketio:
            update_data = {
                'product_type': product_type,
                'price_data': price_data,
                'timestamp': time.time()
            }
            socketio.emit('price_update', update_data, room='prices')
    
    def user_connected(self, user_id, sid):
        """Handle user connection"""
        self.connected_users[user_id] = sid
        join_room(f'user_{user_id}')
        join_room('deals')  # All users subscribe to deal updates
        join_room('leads')  # All users subscribe to lead updates
        join_room('prices')  # All users subscribe to price updates
        
        if socketio:
            socketio.emit('user_connected', {'user_id': user_id, 'sid': sid})
    
    def user_disconnected(self, user_id, sid):
        """Handle user disconnection"""
        if user_id in self.connected_users:
            del self.connected_users[user_id]
        leave_room(f'user_{user_id}')
        
        if socketio:
            socketio.emit('user_disconnected', {'user_id': user_id, 'sid': sid})

# Initialize the service
rt_service = RealTimeUpdateService()

def setup_socketio_events(socketio):
    """Setup SocketIO event handlers"""
    
    @socketio.on('connect')
    def handle_connect():
        print(f'Client connected: {request.sid}')
        emit('connected', {'message': 'Connected to Synergy Supply Chain real-time service'})
    
    @socketio.on('disconnect')
    def handle_disconnect():
        print(f'Client disconnected: {request.sid}')
    
    @socketio.on('join')
    def handle_join(data):
        user_id = data.get('user_id')
        if user_id:
            rt_service.user_connected(user_id, request.sid)
            emit('joined', {'message': f'Joined as user {user_id}'})
    
    @socketio.on('leave')
    def handle_leave(data):
        user_id = data.get('user_id')
        if user_id:
            rt_service.user_disconnected(user_id, request.sid)
            emit('left', {'message': f'Left as user {user_id}'})

# Simulate real-time updates (in a real implementation, these would be triggered by actual events)
def simulate_real_time_updates():
    """Simulate real-time updates for demonstration"""
    while True:
        # Simulate a deal update every 30 seconds
        time.sleep(30)
        
        # Get a random deal and simulate an update
        deals = Deal.query.limit(5).all()
        if deals:
            import random
            deal = random.choice(deals)
            
            # Simulate a status change
            statuses = ['Prospect', 'Negotiation', 'CPA Approved', 'Closed']
            new_status = random.choice(statuses)
            
            if deal.status != new_status:
                deal.status = new_status
                db.session.commit()
                
                # Broadcast the update
                rt_service.broadcast_deal_update(
                    deal.id, 
                    'status_change', 
                    {'old_status': deal.status, 'new_status': new_status}
                )
        
        # Simulate a lead update
        leads = Lead.query.limit(5).all()
        if leads:
            lead = random.choice(leads)
            
            # Simulate a status change
            statuses = ['New', 'Qualified', 'Contacted', 'Converted']
            new_status = random.choice(statuses)
            
            if lead.status != new_status:
                lead.status = new_status
                db.session.commit()
                
                # Broadcast the update
                rt_service.broadcast_lead_update(
                    lead.id, 
                    'status_change', 
                    {'old_status': lead.status, 'new_status': new_status}
                )

# Start the simulation in a separate thread
# update_thread = threading.Thread(target=simulate_real_time_updates, daemon=True)
# update_thread.start()