import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer,
} from 'recharts';

export default function MeterChart({ data, comparisonMode }) {
  if (!data || data.length === 0) {
    return (
      <div className="flex items-center justify-center h-64 text-gray-500">
        <p>No data available for the selected period</p>
      </div>
    );
  }

  // Transform data for Recharts
  // Group by date and create object with date and usage for each account_id
  const dataByDate = {};
  
  data.forEach((item) => {
    const dateKey = new Date(item.date).toISOString().split('T')[0];
    if (!dataByDate[dateKey]) {
      dataByDate[dateKey] = {
        date: new Date(item.date).toLocaleDateString('en-US', { month: 'short', day: 'numeric' }),
        fullDate: dateKey,
      };
    }
    dataByDate[dateKey][`Account ${item.account_id}`] = parseFloat(item.total_daily_usage_kwh);
  });

  // Convert to array and sort by date
  const chartData = Object.values(dataByDate).sort((a, b) => 
    new Date(a.fullDate) - new Date(b.fullDate)
  );

  // Get unique account IDs for lines
  const accountIds = [...new Set(data.map((item) => item.account_id))];
  const colors = ['#2563eb', '#7c3aed', '#059669', '#dc2626', '#ea580c'];

  return (
    <ResponsiveContainer width="100%" height={400}>
      <LineChart data={chartData} margin={{ top: 5, right: 30, left: 20, bottom: 5 }}>
        <CartesianGrid strokeDasharray="3 3" stroke="#e5e7eb" />
        <XAxis
          dataKey="date"
          stroke="#6b7280"
          style={{ fontSize: '12px' }}
        />
        <YAxis
          stroke="#6b7280"
          style={{ fontSize: '12px' }}
          label={{ value: 'kWh', angle: -90, position: 'insideLeft', style: { textAnchor: 'middle' } }}
        />
        <Tooltip
          contentStyle={{
            backgroundColor: 'white',
            border: '1px solid #e5e7eb',
            borderRadius: '8px',
            boxShadow: '0 4px 6px rgba(0,0,0,0.1)',
          }}
          formatter={(value) => [`${value} kWh`, 'Usage']}
        />
        <Legend />
        {accountIds.map((accountId, index) => (
          <Line
            key={accountId}
            type="monotone"
            dataKey={`Account ${accountId}`}
            stroke={colors[index % colors.length]}
            strokeWidth={2}
            dot={{ r: 4 }}
            activeDot={{ r: 6 }}
            name={`Account: ${accountId}`}
          />
        ))}
      </LineChart>
    </ResponsiveContainer>
  );
}
