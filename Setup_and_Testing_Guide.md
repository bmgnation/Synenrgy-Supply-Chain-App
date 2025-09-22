# Synergy Supply Chain Ecosystem - Setup and Testing Guide

This guide provides detailed instructions for setting up, running, and testing the complete Synergy Supply Chain ecosystem.

## Prerequisites

Before setting up the ecosystem, ensure you have the following installed:

1. **Python 3.8+**
2. **Node.js 16+**
3. **npm 8+**
4. **Git**
5. **SQLite** (for development) or **PostgreSQL** (for production)

## Backend Setup (synergy-backend)

### 1. Navigate to the backend directory
```bash
cd synergy-backend
```

### 2. Create a virtual environment
```bash
python -m venv venv
```

### 3. Activate the virtual environment
- **Windows**:
  ```bash
  venv\Scripts\activate
  ```
- **macOS/Linux**:
  ```bash
  source venv/bin/activate
  ```

### 4. Install Python dependencies
```bash
pip install -r requirements.txt
```

### 5. Run database migrations (if using Flask-Migrate)
```bash
flask db upgrade
```

### 6. Start the backend server
```bash
python src/main.py
```

The backend API will be available at `http://localhost:5001`

## Frontend Setup (synergy-frontend)

### 1. Navigate to the frontend directory
```bash
cd synergy-frontend
```

### 2. Install Node.js dependencies
```bash
npm install
```

### 3. Start the development server
```bash
npm run dev
```

The frontend application will be available at `http://localhost:5173`

## Website Setup (synergy-website)

### 1. Navigate to the website directory
```bash
cd synergy-website
```

### 2. Install Node.js dependencies
```bash
npm install
```

### 3. Start the development server
```bash
npm run dev
```

The marketing website will be available at `http://localhost:5174`

## Testing the Ecosystem

### 1. Backend API Testing

You can test the backend API using curl commands or tools like Postman:

#### User Registration
```bash
curl -X POST http://localhost:5001/api/users/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "email": "test@example.com",
    "password": "password123",
    "role": "Client"
  }'
```

#### User Login
```bash
curl -X POST http://localhost:5001/api/users/login \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "password": "password123"
  }'
```

#### Create a Company
```bash
curl -X POST http://localhost:5001/api/companies/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Test Company",
    "type": "Buyer",
    "contact_person": "John Doe",
    "contact_email": "john@example.com"
  }'
```

#### Create a Deal
```bash
curl -X POST http://localhost:5001/api/deals/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Test Deal",
    "buyer_id": 1,
    "seller_id": 2,
    "broker_id": 1,
    "status": "Prospect"
  }'
```

#### Seed Platts Prices
```bash
curl -X POST http://localhost:5001/api/prices/seed
```

### 2. Frontend Application Testing

1. Open your browser and navigate to `http://localhost:5173`
2. Use the credentials from the user registration to log in
3. Navigate through the different modules:
   - Dashboard for overview metrics
   - Deals for deal management
   - Leads for lead tracking
   - Companies for company profiles
   - Pricing for market data
   - AI Assistant for intelligent insights

### 3. AI Features Testing

#### Chat with AI Assistant
1. Navigate to the AI Assistant module in the frontend
2. Try different prompts like:
   - "What can you help me with?"
   - "Can you provide insights on my deals?"
   - "What is the current market analysis for Jet A1?"

#### Generate Business Intelligence Report
```bash
curl -X GET http://localhost:5001/api/analytics/report
```

#### Get Deal Risk Assessment
```bash
curl -X GET http://localhost:5001/api/analytics/risk/1
```

### 4. Real-time Features Testing

1. Open multiple browser windows with the frontend application
2. Make changes in one window (e.g., update a deal status)
3. Observe the changes propagate in real-time to other windows

## Running Tests

### Backend Tests

The backend includes unit tests for core functionality:

```bash
cd synergy-backend
python -m pytest tests/
```

### Frontend Tests

The frontend includes component tests:

```bash
cd synergy-frontend
npm test
```

## Environment Variables

Create a `.env` file in the backend directory with the following variables:

```env
SECRET_KEY=your_secret_key_here
DATABASE_URL=sqlite:///synergy.db
OPENAI_API_KEY=your_openai_api_key_here
```

## Deployment

### Backend Deployment

1. **Production Dependencies**:
   ```bash
   pip install gunicorn
   ```

2. **Run with Gunicorn**:
   ```bash
   gunicorn -w 4 -b 0.0.0.0:5001 src.main:app
   ```

### Frontend Deployment

1. **Build for Production**:
   ```bash
   cd synergy-frontend
   npm run build
   ```

2. **Serve the Build**:
   ```bash
   npm run preview
   ```

### Website Deployment

1. **Build for Production**:
   ```bash
   cd synergy-website
   npm run build
   ```

2. **Deploy the `dist/` folder** to any static hosting service

## Troubleshooting

### Common Issues

1. **Port Conflicts**:
   - Change the port in `src/main.py` for the backend
   - Change the port in `vite.config.js` for the frontend

2. **Database Issues**:
   - Delete the `synergy.db` file and restart the backend to recreate the database

3. **Dependency Issues**:
   - Ensure all dependencies are installed with the correct versions
   - Use virtual environments to avoid conflicts

4. **CORS Errors**:
   - The backend already includes CORS configuration
   - Ensure the frontend is making requests to the correct backend URL

### Logging

The application includes logging for debugging purposes:

- **Backend**: Check the terminal where the Flask app is running
- **Frontend**: Check the browser's developer console

## Performance Monitoring

### Backend Monitoring

1. **Response Times**: Monitor API response times
2. **Database Queries**: Optimize slow queries
3. **Memory Usage**: Monitor memory consumption

### Frontend Monitoring

1. **Bundle Size**: Optimize large bundles
2. **Render Performance**: Use React DevTools
3. **Network Requests**: Monitor API call performance

## Security Considerations

1. **API Keys**: Never commit API keys to version control
2. **Authentication**: Use HTTPS in production
3. **Input Validation**: Validate all user inputs
4. **Error Handling**: Don't expose sensitive information in error messages

## Conclusion

This guide provides a comprehensive overview of setting up, running, and testing the Synergy Supply Chain ecosystem. By following these instructions, you should be able to have a fully functional AI-enhanced supply chain management platform running locally.

For production deployment, additional considerations such as load balancing, database scaling, and security hardening should be implemented.