# Synergy Supply Chain App

Advanced AI-enhanced supply chain management platform for the oil and gas industry.

## Project Overview

This repository contains a complete ecosystem for managing supply chain operations in the oil and gas industry. The platform includes both backend API services and a frontend web application with advanced AI capabilities.

## Technology Stack

### Backend
- **Framework**: Flask (Python)
- **Database**: SQLAlchemy with SQLite (development) / PostgreSQL (production)
- **Authentication**: JWT-based authentication
- **Real-time Communication**: Flask-SocketIO
- **AI Integration**: OpenAI API

### Frontend
- **Framework**: React 18 with Vite
- **Routing**: React Router v6
- **State Management**: React Hooks
- **Styling**: Tailwind CSS
- **Charts**: Recharts
- **HTTP Client**: Axios
- **Real-time Communication**: Socket.IO Client

## Project Structure

```
synergy-supply-chain-app/
├── synergy-backend/
│   ├── src/
│   │   ├── models/          # Database models
│   │   ├── routes/          # API endpoints
│   │   ├── services/        # Business logic
│   │   ├── config.py        # Configuration
│   │   └── main.py          # Application entry point
│   ├── README.md            # Backend documentation
│   └── requirements.txt     # Python dependencies
├── synergy-frontend/
│   ├── public/              # Static assets
│   ├── src/
│   │   ├── components/      # React components
│   │   ├── assets/          # Images and other assets
│   │   ├── utils/           # Utility functions
│   │   ├── App.jsx          # Main application component
│   │   ├── main.jsx         # Application entry point
│   │   ├── index.css        # Global styles
│   │   └── api.js           # API service layer
│   ├── README.md            # Frontend documentation
│   ├── index.html           # HTML template
│   ├── package.json         # Node.js dependencies
│   ├── postcss.config.js    # PostCSS configuration
│   └── tailwind.config.js   # Tailwind CSS configuration
├── Project Description/     # Documentation files
├── README.md                # Project overview (this file)
├── COMPREHENSIVE_PROJECT_SUMMARY.md  # Detailed project documentation
└── FIX_SUMMARY.md           # Explanation of resolved issues
```

## Key Features

### User Roles and Permissions
- Role-based access control for Admin, Broker Partner, Internal Manager, and Client users
- Secure authentication and authorization mechanisms

### Deal Management System
- Comprehensive deal tracking from prospect to closure
- Association of buyers, sellers, and brokers
- Status management and value tracking

### Lead Management System
- Multi-source lead capture (manual and automated via webhooks)
- Lead qualification and conversion tracking
- Assignment to team members

### Company Management
- Detailed company profiles with contact information
- Due diligence status tracking
- Relationship mapping with deals

### Real-time Pricing
- Live Platts benchmark pricing for major fuel products
- Historical price charts and trend analysis
- Automated price updates

### AI-Powered Assistant
- Conversational interface for business insights
- Deal performance analysis and recommendations
- Market trend forecasting
- Contract drafting assistance

### Analytics and Reporting
- Dashboard with key metrics overview
- Visual analytics with Recharts
- Real-time alerts and notifications

## Development Environment Setup

### Backend Setup
1. Navigate to the `synergy-backend` directory
2. Create a virtual environment: `python -m venv venv`
3. Activate the virtual environment: `source venv/bin/activate` (Linux/Mac) or `venv\Scripts\activate` (Windows)
4. Install dependencies: `pip install -r requirements.txt`
5. Run the server: `python src/main.py`

### Frontend Setup
1. Navigate to the `synergy-frontend` directory
2. Install dependencies: `npm install`
3. Start the development server: `npm run dev`
4. Access the application at `http://localhost:5173`

## API Documentation

The backend provides a comprehensive REST API for all platform features. Detailed API documentation can be found in the backend README.md file.

## Contributing

Please read CONTRIBUTING.md for details on our code of conduct and the process for submitting pull requests.

## License

This project is proprietary to Synergy Supply Chain Solutions.

## Contact

For questions or support, please contact the development team.
