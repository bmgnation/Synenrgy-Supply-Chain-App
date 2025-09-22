from src.main import db

class Lead(db.Model):
    __tablename__ = 'leads'
    
    id = db.Column(db.Integer, primary_key=True)
    source = db.Column(db.String(100), nullable=False)  # Global Buyers Online, Website
    contact_name = db.Column(db.String(100), nullable=True)
    contact_email = db.Column(db.String(120), nullable=True)
    contact_phone = db.Column(db.String(20), nullable=True)
    company_name = db.Column(db.String(200), nullable=True)
    status = db.Column(db.String(50), nullable=False)  # New, Qualified, Contacted, Converted
    assigned_to_user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    notes = db.Column(db.Text, nullable=True)
    
    # Relationship
    assigned_user = db.relationship('User', back_populates='leads')
    
    def __repr__(self):
        return f'<Lead {self.company_name}>'