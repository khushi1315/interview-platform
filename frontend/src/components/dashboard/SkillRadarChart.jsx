import React from 'react';
import {
  Radar,
  RadarChart,
  PolarGrid,
  PolarAngleAxis,
  PolarRadiusAxis,
  ResponsiveContainer,
} from 'recharts';

const SkillRadarChart = ({ skills }) => {
  const defaultSkills = [
    { topic: 'Technical', value: 65 },
    { topic: 'Communication', value: 75 },
    { topic: 'Problem Solving', value: 70 },
    { topic: 'Leadership', value: 50 },
    { topic: 'Teamwork', value: 60 },
    { topic: 'Adaptability', value: 80 },
  ];

  const data = skills || defaultSkills;

  return (
    <div className="bg-gray-800 rounded-2xl p-6">
      <h3 className="text-xl font-bold mb-6">Skill Assessment</h3>
      <div className="h-80">
        <ResponsiveContainer width="100%" height="100%">
          <RadarChart cx="50%" cy="50%" outerRadius="80%" data={data}>
            <PolarGrid gridLine={{ stroke: '#374151', strokeWidth: 1 }} />
            <PolarAngleAxis dataKey="topic" stroke="white" fontSize={12} />
            <PolarRadiusAxis angle={30} domain={[0, 100]} stroke="white" fontSize={10} tickCount={5} />
            <Radar
              name="Skills"
              dataKey="value"
              stroke="#60a5fa"
              fill="#60a5fa"
              fillOpacity={0.6}
            />
            <Radar
              name="Target"
              dataKey="target"
              stroke="#10b981"
              fill="none"
              strokeDasharray="5 5"
            />
          </RadarChart>
        </ResponsiveContainer>
      </div>
      <div className="flex justify-center mt-4 space-x-6 text-sm text-gray-400">
        <div className="flex items-center">
          <div className="w-3 h-3 bg-blue-500 rounded-full mr-2"></div>
          <span>Your Skills</span>
        </div>
        <div className="flex items-center">
          <div className="w-3 h-3 border-2 border-green-500 rounded-full mr-2"></div>
          <span>Target</span>
        </div>
      </div>
    </div>
  );
};

export default SkillRadarChart;