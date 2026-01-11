import { useState, useEffect } from 'react';
import { customerApi, meterApi } from '../services/api';
import MeterChart from '../components/MeterChart';
import DatePicker from 'react-datepicker';
import 'react-datepicker/dist/react-datepicker.css';
import { FiBarChart2 } from 'react-icons/fi';

export default function MetersPage() {
  const [customers, setCustomers] = useState([]);
  const [selectedAccountId, setSelectedAccountId] = useState('');
  const [selectedAccountId2, setSelectedAccountId2] = useState('');
  const [comparisonMode, setComparisonMode] = useState(false);
  const [startDate, setStartDate] = useState(new Date(new Date().setMonth(new Date().getMonth() - 1)));
  const [endDate, setEndDate] = useState(new Date());
  const [meterData, setMeterData] = useState([]);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    loadCustomers();
  }, []);

  useEffect(() => {
    if (selectedAccountId || (comparisonMode && selectedAccountId2)) {
      loadMeterData();
    }
  }, [selectedAccountId, selectedAccountId2, comparisonMode, startDate, endDate]);

  const loadCustomers = async () => {
    try {
      const response = await customerApi.getAll();
      setCustomers(response.data);
      if (response.data.length > 0 && !selectedAccountId) {
        setSelectedAccountId(response.data[0].account_id);
      }
    } catch (error) {
      console.error('Failed to load customers:', error);
    }
  };

  const loadMeterData = async () => {
    try {
      setLoading(true);
      const accountIds = comparisonMode && selectedAccountId2
        ? [selectedAccountId, selectedAccountId2]
        : [selectedAccountId];

      const allData = [];
      for (const accountId of accountIds) {
        if (accountId) {
          const response = await meterApi.getByAccount(accountId);
          const filtered = response.data.filter((item) => {
            const itemDate = new Date(item.date);
            return itemDate >= startDate && itemDate <= endDate;
          });
          allData.push(...filtered);
        }
      }
      setMeterData(allData);
    } catch (error) {
      console.error('Failed to load meter data:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      {/* Header */}
      <div className="mb-6">
        <h1 className="text-2xl font-bold text-gray-900 flex items-center">
          <FiBarChart2 className="mr-2" />
          Meter Usage Analytics
        </h1>
      </div>

      {/* Controls Card */}
      <div className="bg-white rounded-lg shadow-md p-6 mb-6">
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mb-4">
          {/* Mode Toggle */}
          <div className="md:col-span-2">
            <div className="flex items-center space-x-4">
              <span className="text-sm font-medium text-gray-700">View Mode:</span>
              <button
                onClick={() => setComparisonMode(false)}
                className={`px-4 py-2 rounded-lg transition-colors ${
                  !comparisonMode
                    ? 'bg-blue-600 text-white'
                    : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
                }`}
              >
                Single View
              </button>
              <button
                onClick={() => setComparisonMode(true)}
                className={`px-4 py-2 rounded-lg transition-colors ${
                  comparisonMode
                    ? 'bg-blue-600 text-white'
                    : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
                }`}
              >
                Comparison Mode
              </button>
            </div>
          </div>

          {/* Customer Selection */}
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Customer {comparisonMode ? '1' : ''}
            </label>
            <select
              value={selectedAccountId}
              onChange={(e) => setSelectedAccountId(e.target.value)}
              className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-600"
            >
              <option value="">Select customer...</option>
              {customers.map((customer) => (
                <option key={customer.id} value={customer.account_id}>
                  {customer.name} ({customer.account_id})
                </option>
              ))}
            </select>
          </div>

          {comparisonMode && (
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Customer 2
              </label>
              <select
                value={selectedAccountId2}
                onChange={(e) => setSelectedAccountId2(e.target.value)}
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-600"
              >
                <option value="">Select customer...</option>
                {customers
                  .filter((c) => c.account_id !== selectedAccountId)
                  .map((customer) => (
                    <option key={customer.id} value={customer.account_id}>
                      {customer.name} ({customer.account_id})
                    </option>
                  ))}
              </select>
            </div>
          )}

          {/* Date Range */}
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Start Date
            </label>
            <DatePicker
              selected={startDate}
              onChange={(date) => setStartDate(date)}
              className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-600"
              dateFormat="yyyy-MM-dd"
            />
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              End Date
            </label>
            <DatePicker
              selected={endDate}
              onChange={(date) => setEndDate(date)}
              minDate={startDate}
              className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-600"
              dateFormat="yyyy-MM-dd"
            />
          </div>
        </div>
      </div>

      {/* Chart Card */}
      <div className="bg-white rounded-lg shadow-md p-6">
        {loading ? (
          <div className="flex items-center justify-center h-64">
            <div className="animate-pulse text-gray-500">Loading chart data...</div>
          </div>
        ) : meterData.length === 0 ? (
          <div className="flex items-center justify-center h-64 text-gray-500">
            <p>No meter data available for the selected period</p>
          </div>
        ) : (
          <MeterChart data={meterData} comparisonMode={comparisonMode} />
        )}
      </div>
    </div>
  );
}
