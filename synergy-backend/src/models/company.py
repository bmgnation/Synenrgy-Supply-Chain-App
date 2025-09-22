from src.main import db

class Company(db.Model):
    __tablename__ = 'companies'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), unique=True, nullable=False)
    address = db.Column(db.Text, nullable=True)
    contact_person = db.Column(db.String(100), nullable=True)
    contact_email = db.Column(db.String(120), nullable=True)
    phone_number = db.Column(db.String(20), nullable=True)
    type = db.Column(db.String(50), nullable=False)  # Buyer, Seller, Broker Partner
    due_diligence_status = db.Column(db.String(50), nullable=False, default='Pending')  # Pending, Approved, Rejected
    
    # Relationships
    users = db.relationship('User', back_populates='company')
    deals_as_buyer = db.relationship('Deal', foreign_keys='Deal.buyer_id', back_populates='buyer')
    deals_as_seller = db.relationship('Deal', foreign_keys='Deal.seller_id', back_populates='seller')
    
    def __repr__(self):
        return f'<Company {self.name}>'