from src.main import db

class PlattsPrice(db.Model):
    __tablename__ = 'platts_prices'
    
    id = db.Column(db.Integer, primary_key=True)
    product_type = db.Column(db.String(100), nullable=False)  # Brent, WTI, Jet A1
    price = db.Column(db.Float, nullable=False)
    unit = db.Column(db.String(20), nullable=False)  # barrel, MT, MMBtu
    currency = db.Column(db.String(10), nullable=False)
    source = db.Column(db.String(100), nullable=False)
    date = db.Column(db.DateTime, nullable=False)
    
    def __repr__(self):
        return f'<PlattsPrice {self.product_type}>'