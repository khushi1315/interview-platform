import React from 'react';

export default function StrengthWeakness({ strengths = [], weaknesses = [] }) {
  return (
    <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
      {/* Strengths */}
      <div className="bg-green-500 bg-opacity-10 rounded-2xl p-6">
        <h3 className="text-xl font-bold text-green-400 mb-6">Strengths</h3>
        <ul className="space-y-3">
          {strengths.map((strength, index) => (
            <li key={index} className="flex items-start">
              <div className="w-2 h-2 bg-green-500 rounded-full mt-2 mr-3 flex-shrink-0"></div>
              <span className="text-gray-200">{strength}</span>
            </li>
          ))}
          {strengths.length === 0 && (
            <li className="text-gray-400">No strengths identified yet. Keep practicing!</li>
          )}
        </ul>
      </div>

      {/* Weaknesses */}
      <div className="bg-red-500 bg-opacity-10 rounded-2xl p-6">
        <h3 className="text-xl font-bold text-red-400 mb-6">Weaknesses</h3>
        <ul className="space-y-3">
          {weaknesses.map((weakness, index) => (
            <li key={index} className="flex items-start">
              <div className="w-2 h-2 bg-red-500 rounded-full mt-2 mr-3 flex-shrink-0"></div>
              <span className="text-gray-200">{weakness}</span>
            </li>
          ))}
          {weaknesses.length === 0 && (
            <li className="text-gray-400">No weaknesses identified yet. Great job!</li>
          )}
        </ul>
      </div>
    </div>
  );
}