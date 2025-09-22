# Synergy Supply Chain App - Backend

Advanced AI-enhanced backend for the Synergy Supply Chain ecosystem.

## Features

- **Core Supply Chain Management**:
  - User authentication and role-based access control
  - Company management (buyers, sellers, broker partners)
  - Deal lifecycle tracking
  - Lead management with automated capture
  - Platts benchmark pricing integration

- **Advanced AI Capabilities**:
  - AI Assistant for deal insights and recommendations
  - Predictive analytics for deal success rates
  - Market trend analysis and forecasting
  - Risk assessment for deals
  - Automated contract drafting suggestions

- **Intelligent Alerting System**:
  - Proactive notifications for deal milestones
  - Due diligence reminders
  - Lead follow-up alerts
  - Price anomaly detection

- **Real-time Updates**:
  - WebSocket integration for live data updates
  - Real-time deal status changes
  - Live lead updates
  - Streaming market prices

## Technology Stack

- **Framework**: Flask (Python)
- **Database**: SQLite (development) / PostgreSQL (production)
- **ORM**: SQLAlchemy
- **Real-time Communication**: SocketIO
- **AI Services**: OpenAI API
- **Data Analysis**: Pandas, NumPy, Scikit-learn

## Installation

1. Clone the repository
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the application:
   ```bash
   python src/main.py
   ```

## API Endpoints

### User Management
- `POST /api/users/register` - Register a new user
- `POST /api/users/login` - User login
- `GET /api/users/profile/<user_id>` - Get user profile

### Company Management
- `POST /api/companies/` - Create a company
- `GET /api/companies/` - Get all companies
- `GET /api/companies/<company_id>` - Get a specific company
- `PUT /api/companies/<company_id>` - Update a company
- `DELETE /api/companies/<company_id>` - Delete a company

### Deal Management
- `POST /api/deals/` - Create a deal
- `GET /api/deals/` - Get all deals
- `GET /api/deals/<deal_id>` - Get a specific deal
- `PUT /api/deals/<deal_id>` - Update a deal
- `DELETE /api/deals/<deal_id>` - Delete a deal
- `GET /api/deals/stats` - Get deal statistics

### Lead Management
- `POST /api/leads/` - Create a lead
- `POST /api/leads/webhook` - Create lead via webhook
- `GET /api/leads/` - Get all leads
- `GET /api/leads/<lead_id>` - Get a specific lead
- `PUT /api/leads/<lead_id>` - Update a lead
- `DELETE /api/leads/<lead_id>` - Delete a lead
- `GET /api/leads/stats` - Get lead statistics

### Platts Pricing
- `GET /api/prices/current` - Get current prices
- `GET /api/prices/history/<product_type>` - Get price history
- `POST /api/prices/seed` - Seed mock price data

### AI Assistant
- `POST /api/ai/chat` - Chat with AI assistant
- `GET /api/ai/deal-insights/<deal_id>` - Get AI insights for a deal
- `POST /api/ai/market-analysis` - Get market analysis
- `POST /api/ai/contract-draft` - Get contract drafting suggestions

### Alerts
- `GET /api/alerts/generate` - Generate all alerts
- `GET /api/alerts/deal/<deal_id>/milestones` - Get alerts for a specific deal

## Environment Variables

Create a `.env` file in the root directory with the following variables:

```
SECRET_KEY=your_secret_key
DATABASE_URL=sqlite:///synergy.db
OPENAI_API_KEY=your_openai_api_key
```

## Development

The backend is organized into the following directories:

- `src/main.py` - Application entry point
- `src/config.py` - Configuration settings
- `src/models/` - Database models
- `src/routes/` - API route handlers
- `src/services/` - Business logic and external service integrations
- `src/utils/` - Utility functions

## License

This project is proprietary to Synergy Supply Chain Solutions.