import React from 'react';

export default function InterviewProgress({ progress, total }) {
  const percentage = (progress / total) * 100;

  return (
    <div className="bg-gray-800 rounded-2xl p-6">
      <div className="flex justify-between items-center mb-4">
        <span className="text-sm font-medium text-gray-400">Interview Progress</span>
        <span className="text-sm font-medium">{progress}/{total} questions</span>
      </div>

      <div className="w-full bg-gray-700 rounded-full h-3">
        <div
          className="bg-gradient-to-r from-blue-500 to-purple-600 h-3 rounded-full transition-all duration-500"
          style={{ width: `${percentage}%` }}
        ></div>
      </div>

      <div className="flex justify-between mt-2 text-xs text-gray-500">
        <span>Starting...</span>
        <span>Complete</span>
      </div>
    </div>
  );
}