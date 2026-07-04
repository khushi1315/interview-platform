import React from 'react';
import GaugeChart from 'react-gauge-chart';

export default function ResumeAnalysis({ analysis }) {
  return (
    <div className="space-y-8">
      {/* ATS Score */}
      <div className="bg-gray-800 rounded-2xl p-6">
        <h3 className="text-xl font-bold mb-6">ATS Score</h3>
        <div className="flex justify-center">
          <GaugeChart
            id="gauge-chart"
            nrOfLevels={3}
            percent={analysis.atsScore / 100}
            arcWidth={0.3}
            colors={['#ef4444', '#fbbf24', '#10b981']}
            textColor="#ffffff"
            cornerRadius={10}
            needleColor="#ffffff"
            needleBaseColor="#ffffff"
            hideText={true}
            style={{ height: '180px', width: '180px' }}
          />
        </div>
        <div className="text-center mt-4">
          <p className="text-3xl font-bold">{analysis.atsScore}%</p>
          <p className="text-gray-400">Resume compatibility score</p>
        </div>
      </div>

      {/* Missing Skills */}
      <div className="bg-gray-800 rounded-2xl p-6">
        <h3 className="text-xl font-bold mb-4">Missing Skills</h3>
        <ul className="space-y-2">
          {analysis.missingSkills.map((skill, index) => (
            <li key={index} className="flex items-center bg-red-500 bg-opacity-20 text-red-300 rounded-lg p-3">
              <span className="w-2 h-2 bg-red-500 rounded-full mr-3"></span>
              {skill.name}
            </li>
          ))}
          {analysis.missingSkills.length === 0 && (
            <li className="text-green-400">No critical missing skills!</li>
          )}
        </ul>
      </div>

      {/* Role Recommendations */}
      <div className="bg-gray-800 rounded-2xl p-6">
        <h3 className="text-xl font-bold mb-4">Role Suitability</h3>
        <ul className="space-y-2">
          {analysis.recommendedRoles.map((role, index) => (
            <li key={index} className="bg-blue-500 bg-opacity-20 text-blue-300 rounded-lg p-3">
              <div className="flex justify-between">
                <span>{role.role}</span>
                <span>{role.match}% match</span>
              </div>
              <div className="mt-1 bg-blue-700 h-2 rounded-full">
                <div
                  className="bg-blue-400 h-2 rounded-full"
                  style={{ width: `${role.match}%` }}
                ></div>
              </div>
            </li>
          ))}
        </ul>
      </div>
    </div>
  );
}