from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from flask_migrate import Migrate
import os

# Initialize extensions
db = SQLAlchemy()
migrate = Migrate()

def create_app():
    app = Flask(__name__)
    
    # Configuration
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY') or 'dev-secret-key'
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL') or 'sqlite:///synergy.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # Initialize extensions with app
    db.init_app(app)
    migrate.init_app(app, db)
    CORS(app)
    
    # Register blueprints
    from src.routes.user import user_bp
    from src.routes.company import company_bp
    from src.routes.deal import deal_bp
    from src.routes.lead import lead_bp
    from src.routes.platts import platts_bp
    from src.routes.ai_assistant import ai_assistant_bp
    from src.routes.alerts import alerts_bp
    
    app.register_blueprint(user_bp, url_prefix='/api/users')
    app.register_blueprint(company_bp, url_prefix='/api/companies')
    app.register_blueprint(deal_bp, url_prefix='/api/deals')
    app.register_blueprint(lead_bp, url_prefix='/api/leads')
    app.register_blueprint(platts_bp, url_prefix='/api/prices')
    app.register_blueprint(ai_assistant_bp, url_prefix='/api/ai')
    app.register_blueprint(alerts_bp, url_prefix='/api/alerts')
    
    # Create tables
    with app.app_context():
        db.create_all()
    
    @app.route('/')
    def index():
        return {'message': 'Synergy Supply Chain API - Advanced AI Enhanced Version'}
    
    @app.route('/health')
    def health_check():
        return {'status': 'healthy', 'timestamp': datetime.utcnow().isoformat()}
    
    return app

# Import datetime for health check
from datetime import datetime

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5001)