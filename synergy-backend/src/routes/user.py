from flask import Blueprint, request, jsonify
from src.main import db
from src.models.user import User

user_bp = Blueprint('user', __name__)

@user_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    
    # Check if user already exists
    if User.query.filter_by(username=data['username']).first():
        return jsonify({'message': 'Username already exists'}), 400
    
    if User.query.filter_by(email=data['email']).first():
        return jsonify({'message': 'Email already exists'}), 400
    
    # Create new user
    user = User(
        username=data['username'],
        email=data['email'],
        role=data.get('role', 'Client')
    )
    user.set_password(data['password'])
    
    # Associate with company if provided
    if 'company_id' in data:
        user.company_id = data['company_id']
    
    db.session.add(user)
    db.session.commit()
    
    return jsonify({'message': 'User created successfully', 'user_id': user.id}), 201

@user_bp.route('/login', methods=['POST'])
def login():
    # Placeholder for JWT implementation
    data = request.get_json()
    user = User.query.filter_by(username=data['username']).first()
    
    if user and user.check_password(data['password']):
        return jsonify({'message': 'Login successful', 'user_id': user.id, 'role': user.role}), 200
    else:
        return jsonify({'message': 'Invalid credentials'}), 401

@user_bp.route('/profile/<int:user_id>', methods=['GET'])
def get_profile(user_id):
    user = User.query.get_or_404(user_id)
    return jsonify({
        'id': user.id,
        'username': user.username,
        'email': user.email,
        'role': user.role,
        'company_id': user.company_id
    }), 200