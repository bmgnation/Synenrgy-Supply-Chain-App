# Synergy Supply Chain App - Frontend

Advanced AI-enhanced frontend for the Synergy Supply Chain ecosystem.

## Features

- **Responsive Dashboard**:
  - Key metrics overview
  - Visual analytics with Recharts
  - Real-time alerts and notifications

- **Deal Management**:
  - Create, view, edit, and delete deals
  - Track deal status and progress
  - Associate buyers, sellers, and brokers

- **Lead Management**:
  - Capture and track leads from multiple sources
  - Qualify and convert leads to deals
  - Assign leads to team members

- **Company Management**:
  - Maintain buyer, seller, and partner profiles
  - Track due diligence status
  - Store company contact information

- **Platts Pricing**:
  - Real-time benchmark pricing display
  - Historical price charts
  - Multi-product comparison

- **AI Assistant**:
  - Conversational interface for business insights
  - Deal performance analysis
  - Market trend forecasting
  - Contract drafting assistance

## Technology Stack

- **Framework**: React 18 with Vite
- **Routing**: React Router v6
- **State Management**: React Hooks
- **Styling**: Tailwind CSS
- **Charts**: Recharts
- **HTTP Client**: Axios
- **Real-time Communication**: Socket.IO Client

## Installation

1. Clone the repository
2. Navigate to the frontend directory:
   ```bash
   cd synergy-frontend
   ```
3. Install dependencies:
   ```bash
   npm install
   ```
4. Start the development server:
   ```bash
   npm run dev
   ```

## Available Scripts

- `npm run dev` - Starts the development server
- `npm run build` - Builds the app for production
- `npm run preview` - Previews the production build locally
- `npm run lint` - Runs ESLint on the project

## Project Structure

```
src/
├── components/          # React components
├── App.jsx             # Main application component
├── main.jsx            # Application entry point
├── index.css           # Global styles (Tailwind imports)
├── api.js              # API service layer
├── logo.txt            # Application logo
└── utils/              # Utility functions (to be expanded)
```

## Components

- `Navbar.jsx` - Navigation bar with routing and authentication
- `Login.jsx` - User authentication form
- `Dashboard.jsx` - Main dashboard with metrics and charts
- `Deals.jsx` - Deal management interface
- `Leads.jsx` - Lead management interface
- `Companies.jsx` - Company management interface
- `PlattsPricing.jsx` - Pricing data visualization
- `AIAssistant.jsx` - AI chat interface

## API Integration

The frontend communicates with the backend API at `http://localhost:5001/api/`. All API endpoints are prefixed with this base URL.

## Styling

The application uses Tailwind CSS for styling. Custom styles can be added to `src/index.css`.

## Environment Variables

The frontend does not currently require any environment variables, but you can add them in a `.env` file if needed.

## Development

To start development:

1. Ensure the backend server is running on `http://localhost:5001`
2. Run `npm run dev` to start the frontend development server
3. Open `http://localhost:5173` in your browser

## Building for Production

To create a production build:

```bash
npm run build
```

The build artifacts will be stored in the `dist/` directory.

## License

This project is proprietary to Synergy Supply Chain Solutions.