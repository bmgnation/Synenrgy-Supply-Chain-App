import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, LineChart, Line } from 'recharts';
import React, { useState, useEffect } from 'react';

const Dashboard = () => {
  const [dealsData, setDealsData] = useState([]);
  const [pricingData, setPricingData] = useState([]);

  // Mock data for deals
  const mockDealsData = [
    { name: 'Jan', deals: 4 },
    { name: 'Feb', deals: 6 },
    { name: 'Mar', deals: 8 },
    { name: 'Apr', deals: 5 },
    { name: 'May', deals: 9 },
    { name: 'Jun', deals: 12 },
  ];

  // Mock data for pricing
  const mockPricingData = [
    { date: '2023-01', jetA1: 120, en590: 115 },
    { date: '2023-02', jetA1: 125, en590: 118 },
    { date: '2023-03', jetA1: 130, en590: 122 },
    { date: '2023-04', jetA1: 128, en590: 120 },
    { date: '2023-05', jetA1: 135, en590: 125 },
    { date: '2023-06', jetA1: 140, en590: 128 },
  ];

  useEffect(() => {
    // In a real app, you would fetch this data from your API
    setDealsData(mockDealsData);
    setPricingData(mockPricingData);
  }, []);

  return (
    <div>
      <h1 className="text-3xl font-bold text-gray-900 mb-6">Dashboard</h1>
      
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
        <div className="bg-white p-6 rounded-lg shadow">
          <h3 className="text-lg font-medium text-gray-900">Total Deals</h3>
          <p className="text-3xl font-bold text-blue-600">24</p>
          <p className="text-sm text-gray-500">+12% from last month</p>
        </div>
        
        <div className="bg-white p-6 rounded-lg shadow">
          <h3 className="text-lg font-medium text-gray-900">Active Leads</h3>
          <p className="text-3xl font-bold text-green-600">18</p>
          <p className="text-sm text-gray-500">+5% from last month</p>
        </div>
        
        <div className="bg-white p-6 rounded-lg shadow">
          <h3 className="text-lg font-medium text-gray-900">Revenue</h3>
          <p className="text-3xl font-bold text-purple-600">$2.4M</p>
          <p className="text-sm text-gray-500">+8% from last month</p>
        </div>
        
        <div className="bg-white p-6 rounded-lg shadow">
          <h3 className="text-lg font-medium text-gray-900">Companies</h3>
          <p className="text-3xl font-bold text-yellow-600">42</p>
          <p className="text-sm text-gray-500">+3 new this month</p>
        </div>
      </div>
      
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-8">
        <div className="bg-white p-6 rounded-lg shadow">
          <h2 className="text-xl font-bold text-gray-900 mb-4">Deals Overview</h2>
          <div className="h-80">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={dealsData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="name" />
                <YAxis />
                <Tooltip />
                <Legend />
                <Bar dataKey="deals" fill="#3b82f6" />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>
        
        <div className="bg-white p-6 rounded-lg shadow">
          <h2 className="text-xl font-bold text-gray-900 mb-4">Fuel Pricing Trends</h2>
          <div className="h-80">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={pricingData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="date" />
                <YAxis />
                <Tooltip />
                <Legend />
                <Line type="monotone" dataKey="jetA1" stroke="#3b82f6" name="Jet A1" />
                <Line type="monotone" dataKey="en590" stroke="#10b981" name="EN590" />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </div>
      </div>
      
      <div className="bg-white p-6 rounded-lg shadow">
        <h2 className="text-xl font-bold text-gray-900 mb-4">Recent Activity</h2>
        <div className="space-y-4">
          <div className="border-l-4 border-blue-500 pl-4 py-1">
            <p className="font-medium">New deal created: Jet A1 - Buyer X</p>
            <p className="text-sm text-gray-500">2 hours ago</p>
          </div>
          <div className="border-l-4 border-green-500 pl-4 py-1">
            <p className="font-medium">Lead converted to deal: EN590 - Seller Y</p>
            <p className="text-sm text-gray-500">5 hours ago</p>
          </div>
          <div className="border-l-4 border-yellow-500 pl-4 py-1">
            <p className="font-medium">Due diligence approved for Company Z</p>
            <p className="text-sm text-gray-500">1 day ago</p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;