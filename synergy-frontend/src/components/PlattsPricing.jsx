import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import React, { useState, useEffect } from 'react';

const PlattsPricing = () => {
  const [pricingData, setPricingData] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // Mock data for pricing
    const mockPricingData = [
      { date: '2023-01-01', jetA1: 120.5, en590: 115.2, d6: 95.8 },
      { date: '2023-01-08', jetA1: 122.3, en590: 116.7, d6: 96.2 },
      { date: '2023-01-15', jetA1: 125.8, en590: 118.4, d6: 97.5 },
      { date: '2023-01-22', jetA1: 128.2, en590: 120.1, d6: 98.3 },
      { date: '2023-01-29', jetA1: 130.7, en590: 122.6, d6: 99.7 },
      { date: '2023-02-05', jetA1: 132.4, en590: 124.8, d6: 101.2 },
      { date: '2023-02-12', jetA1: 135.6, en590: 126.3, d6: 102.8 },
      { date: '2023-02-19', jetA1: 138.9, en590: 128.7, d6: 104.1 },
      { date: '2023-02-26', jetA1: 140.2, en590: 130.5, d6: 105.6 },
      { date: '2023-03-05', jetA1: 142.8, en590: 132.1, d6: 106.9 }
    ];
    
    setPricingData(mockPricingData);
    setLoading(false);
  }, []);

  return (
    <div>
      <h1 className="text-3xl font-bold text-gray-900 mb-6">Platts Benchmark Pricing</h1>
      
      {loading ? (
        <div className="text-center py-8">
          <p>Loading pricing data...</p>
        </div>
      ) : (
        <div>
          <div className="bg-white p-6 rounded-lg shadow mb-8">
            <h2 className="text-xl font-bold text-gray-900 mb-4">Current Pricing</h2>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
              <div className="border border-gray-200 rounded-lg p-4">
                <h3 className="text-lg font-medium text-gray-900">Jet A1</h3>
                <p className="text-3xl font-bold text-blue-600">${pricingData[pricingData.length - 1]?.jetA1}/MT</p>
                <p className="text-sm text-gray-500">as of {pricingData[pricingData.length - 1]?.date}</p>
              </div>
              
              <div className="border border-gray-200 rounded-lg p-4">
                <h3 className="text-lg font-medium text-gray-900">EN590</h3>
                <p className="text-3xl font-bold text-green-600">${pricingData[pricingData.length - 1]?.en590}/MT</p>
                <p className="text-sm text-gray-500">as of {pricingData[pricingData.length - 1]?.date}</p>
              </div>
              
              <div className="border border-gray-200 rounded-lg p-4">
                <h3 className="text-lg font-medium text-gray-900">D6</h3>
                <p className="text-3xl font-bold text-purple-600">${pricingData[pricingData.length - 1]?.d6}/MT</p>
                <p className="text-sm text-gray-500">as of {pricingData[pricingData.length - 1]?.date}</p>
              </div>
            </div>
          </div>
          
          <div className="bg-white p-6 rounded-lg shadow">
            <h2 className="text-xl font-bold text-gray-900 mb-4">Price Trends (Last 10 Weeks)</h2>
            <div className="h-96">
              <ResponsiveContainer width="100%" height="100%">
                <LineChart data={pricingData}>
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis dataKey="date" />
                  <YAxis />
                  <Tooltip />
                  <Legend />
                  <Line type="monotone" dataKey="jetA1" stroke="#3b82f6" name="Jet A1 ($/MT)" />
                  <Line type="monotone" dataKey="en590" stroke="#10b981" name="EN590 ($/MT)" />
                  <Line type="monotone" dataKey="d6" stroke="#8b5cf6" name="D6 ($/MT)" />
                </LineChart>
              </ResponsiveContainer>
            </div>
          </div>
          
          <div className="bg-white p-6 rounded-lg shadow mt-8">
            <h2 className="text-xl font-bold text-gray-900 mb-4">Historical Data</h2>
            <div className="overflow-x-auto">
              <table className="min-w-full divide-y divide-gray-200">
                <thead className="bg-gray-50">
                  <tr>
                    <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                      Date
                    </th>
                    <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                      Jet A1 ($/MT)
                    </th>
                    <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                      EN590 ($/MT)
                    </th>
                    <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                      D6 ($/MT)
                    </th>
                  </tr>
                </thead>
                <tbody className="bg-white divide-y divide-gray-200">
                  {pricingData.map((data, index) => (
                    <tr key={index}>
                      <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                        {data.date}
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                        {data.jetA1}
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                        {data.en590}
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                        {data.d6}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default PlattsPricing;