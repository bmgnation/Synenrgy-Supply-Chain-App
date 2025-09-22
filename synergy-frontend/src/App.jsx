import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import React from 'react';
import './App.css';

import PlattsPricing from './components/PlattsPricing';
import AIAssistant from './components/AIAssistant';
import Dashboard from './components/Dashboard';
import Companies from './components/Companies';
import Navbar from './components/Navbar';
import Login from './components/Login';
import Deals from './components/Deals';
import Leads from './components/Leads';

function App() {
  return (
    <Router>
      <div className="min-h-screen bg-gray-50">
        <Navbar />
        <main className="container mx-auto px-4 py-8">
          <Routes>
            <Route path="/" element={<Dashboard />} />
            <Route path="/login" element={<Login />} />
            <Route path="/dashboard" element={<Dashboard />} />
            <Route path="/deals" element={<Deals />} />
            <Route path="/leads" element={<Leads />} />
            <Route path="/companies" element={<Companies />} />
            <Route path="/pricing" element={<PlattsPricing />} />
            <Route path="/ai-assistant" element={<AIAssistant />} />
          </Routes>
        </main>
      </div>
    </Router>
  );
}

export default App;