import React from 'react';
import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
  Label,
} from 'recharts';

const ConfidenceGraph = ({ data = [] }) => {
  const chartData = data.map((interview, index) => ({
    interview: `I${index + 1}`,
    confidence: interview.totalScore,
  }));

  const average = chartData.length > 0
    ? chartData.reduce((acc, curr) => acc + curr.confidence, 0) / chartData.length
    : 50;

  return (
    <div className="bg-gray-800 rounded-2xl p-6">
      <h3 className="text-xl font-bold mb-6">Confidence Trend</h3>
      <div className="h-80">
        <ResponsiveContainer width="100%" height="100%">
          <LineChart data={chartData}>
            <CartesianGrid strokeDasharray="3 3" stroke="#374151" />
            <XAxis
              dataKey="interview"
              stroke="white"
              fontSize={12}
              tick={{ fill: '#9ca3af' }}
            />
            <YAxis
              domain={[0, 100]}
              tickFormatter={(value) => `${value}%`}
              stroke="white"
              fontSize={12}
              tick={{ fill: '#9ca3af' }}
            >
              <Label value="Confidence %" offset={-20} angle={-90} position="insideLeft" fill="white" />
            </YAxis>
            <Tooltip
              contentStyle={{
                backgroundColor: '#1f2937',
                borderColor: '#374151',
                borderRadius: '8px'
              }}
              labelStyle={{ color: 'white' }}
              formatter={(value, name) => [`${value}%`, 'Confidence']}
            />
            <Line
              type="monotone"
              dataKey="confidence"
              stroke="#60a5fa"
              strokeWidth={3}
              dot={{ stroke: '#60a5fa', strokeWidth: 2, r: 4 }}
            />
            <Line
              type="monotone"
              dataKey="average"
              stroke="#10b981"
              strokeDasharray="5 5"
              strokeWidth={2}
              dot={false}
              yAxisId="1"
            />
          </LineChart>
        </ResponsiveContainer>
      </div>
      <div className="flex justify-center mt-4 text-sm text-gray-400">
        <div className="flex items-center">
          <div className="w-3 h-1 bg-blue-500 rounded-full mr-2"></div>
          <span>Confidence Score</span>
        </div>
        <div className="flex items-center ml-6">
          <div className="w-3 h-1 border border-green-500 rounded-full mr-2"></div>
          <span>Average</span>
        </div>
      </div>
    </div>
  );
};

export default ConfidenceGraph;