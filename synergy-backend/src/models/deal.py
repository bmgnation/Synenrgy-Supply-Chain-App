from src.main import db

class Deal(db.Model):
    __tablename__ = 'deals'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=True)
    buyer_id = db.Column(db.Integer, db.ForeignKey('companies.id'), nullable=False)
    seller_id = db.Column(db.Integer, db.ForeignKey('companies.id'), nullable=False)
    broker_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    status = db.Column(db.String(50), nullable=False)  # Prospect, Negotiation, CPA Approved, Closed
    value = db.Column(db.Float, nullable=True)
    currency = db.Column(db.String(10), nullable=True)
    start_date = db.Column(db.DateTime, nullable=True)
    end_date = db.Column(db.DateTime, nullable=True)
    documents = db.Column(db.JSON, nullable=True)  # JSON field for storing document links/metadata
    
    # Relationships
    buyer = db.relationship('Company', foreign_keys=[buyer_id], back_populates='deals_as_buyer')
    seller = db.relationship('Company', foreign_keys=[seller_id], back_populates='deals_as_seller')
    broker = db.relationship('User', foreign_keys=[broker_id], back_populates='deals_as_broker')
    
    def __repr__(self):
        return f'<Deal {self.title}>'