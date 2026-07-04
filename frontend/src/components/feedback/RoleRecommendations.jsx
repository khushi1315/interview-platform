import React from 'react';
import Link from 'next/link';

export default function RoleRecommendations({ role, matchPercentage, requiredSkills = [], missingSkills = [], salaryRange }) {
  return (
    <div className="bg-gray-800 rounded-2xl p-6">
      <div className="flex justify-between items-start mb-6">
        <div>
          <h3 className="text-xl font-bold">{role}</h3>
          <p className="text-gray-400">{salaryRange}</p>
        </div>
        <div className="text-right">
          <div className="text-2xl font-bold">{matchPercentage}%</div>
          <div className="text-sm text-gray-400">Match</div>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-6">
        <div>
          <h4 className="font-medium text-green-400 mb-3">Required Skills</h4>
          <ul className="space-y-1 text-sm">
            {requiredSkills.map((skill, index) => (
              <li key={index} className="flex items-center text-gray-300">
                <div className="w-2 h-2 bg-green-500 rounded-full mr-2"></div>
                {skill}
              </li>
            ))}
          </ul>
        </div>

        <div>
          <h4 className="font-medium text-red-400 mb-3">Missing Skills</h4>
          <ul className="space-y-1 text-sm">
            {missingSkills.map((skill, index) => (
              <li key={index} className="flex items-center text-gray-300">
                <div className="w-2 h-2 bg-red-500 rounded-full mr-2"></div>
                {skill}
              </li>
            ))}
          </ul>
        </div>
      </div>

      <div className="flex space-x-4">
        <button className="flex-1 bg-blue-600 hover:bg-blue-700 text-white py-2 rounded-lg font-medium transition">
          Apply Now
        </button>
        <button className="bg-gray-600 hover:bg-gray-700 text-white py-2 px-4 rounded-lg font-medium transition">
          Save
        </button>
      </div>
    </div>
  );
}