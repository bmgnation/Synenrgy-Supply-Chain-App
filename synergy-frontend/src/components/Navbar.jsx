import { Link, useNavigate } from 'react-router-dom';
import React from 'react';

const Navbar = () => {
  const navigate = useNavigate();

  const handleLogout = () => {
    // Remove token from localStorage
    localStorage.removeItem('token');
    // Redirect to login page
    navigate('/login');
  };

  return (
    <nav className="bg-blue-600 text-white shadow-lg">
      <div className="container mx-auto px-4">
        <div className="flex justify-between items-center h-16">
          <div className="flex items-center">
            <Link to="/" className="text-xl font-bold">Synergy Supply Chain</Link>
          </div>
          
          <div className="hidden md:block">
            <div className="ml-10 flex items-baseline space-x-4">
              <Link to="/dashboard" className="px-3 py-2 rounded-md text-sm font-medium hover:bg-blue-500">Dashboard</Link>
              <Link to="/deals" className="px-3 py-2 rounded-md text-sm font-medium hover:bg-blue-500">Deals</Link>
              <Link to="/leads" className="px-3 py-2 rounded-md text-sm font-medium hover:bg-blue-500">Leads</Link>
              <Link to="/companies" className="px-3 py-2 rounded-md text-sm font-medium hover:bg-blue-500">Companies</Link>
              <Link to="/pricing" className="px-3 py-2 rounded-md text-sm font-medium hover:bg-blue-500">Pricing</Link>
              <Link to="/ai-assistant" className="px-3 py-2 rounded-md text-sm font-medium hover:bg-blue-500">AI Assistant</Link>
            </div>
          </div>
          
          <div className="flex items-center">
            <button 
              onClick={handleLogout}
              className="px-3 py-2 rounded-md text-sm font-medium bg-red-500 hover:bg-red-600"
            >
              Logout
            </button>
          </div>
        </div>
      </div>
    </nav>
  );
};

export default Navbar;