import React from 'react';

export default function SkillGapDisplay({ skills = [] }) {
  return (
    <div className="bg-gray-800 rounded-2xl p-6">
      <h3 className="text-xl font-bold mb-6">Skill Gap Analysis</h3>

      <div className="space-y-4">
        {skills.map((skill, index) => (
          <div key={index} className="flex justify-between items-center p-4 bg-gray-700 rounded-lg">
            <div className="flex items-center">
              <span className="w-2 h-2 mr-3 rounded-full
                {skill.status === 'missing' ? 'bg-red-500' : skill.status === 'improving' ? 'bg-yellow-500' : 'bg-green-500'}"
              ></span>
              <span>{skill.name}</span>
            </div>
            <div className="flex items-center space-x-4">
              <span className="text-sm text-gray-400">
                {skill.category}
              </span>
              <button className="text-blue-400 hover:text-blue-300 text-sm">
                Learn
              </button>
            </div>
          </div>
        ))}
      </div>

      <div className="mt-6 p-4 bg-blue-500 bg-opacity-20 rounded-lg">
        <h4 className="font-medium text-blue-300">How to improve:</h4>
        <ul className="text-sm text-blue-200 mt-2 space-y-1">
          <li>• Complete online courses on missing skills</li>
          <li>• Build small projects using the technologies</li>
          <li>• Join study groups or communities</li>
          <li>• Practice with mock interviews</li>
        </ul>
      </div>
    </div>
  );
}