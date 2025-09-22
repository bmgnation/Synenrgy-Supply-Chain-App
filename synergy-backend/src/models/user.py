from src.main import db
from werkzeug.security import generate_password_hash, check_password_hash

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(50), nullable=False)  # Admin, Broker Partner, Internal Manager, Client
    company_id = db.Column(db.Integer, db.ForeignKey('companies.id'), nullable=True)
    
    # Relationship
    company = db.relationship('Company', back_populates='users')
    deals_as_broker = db.relationship('Deal', foreign_keys='Deal.broker_id', back_populates='broker')
    leads = db.relationship('Lead', back_populates='assigned_user')
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    def __repr__(self):
        return f'<User {self.username}>'