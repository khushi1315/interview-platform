import React from 'react';
import { Button } from '@/components/ui/button';

export default function ImprovementTips({ tips = [] }) {
  return (
    <div className="bg-gray-800 rounded-2xl p-6">
      <h3 className="text-xl font-bold mb-6">Improvement Tips</h3>

      <div className="space-y-4">
        {tips.map((tip, index) => (
          <div key={index} className="p-4 bg-gray-700 rounded-lg">
            <div className="flex justify-between items-start">
              <div>
                <p className="text-gray-200">{tip.tip}</p>
                <div className="flex items-center mt-2">
                  <span className={`px-2 py-1 text-xs rounded-full ${
                    tip.priority === 'high' ? 'bg-red-500 bg-opacity-20 text-red-400' :
                    tip.priority === 'medium' ? 'bg-yellow-500 bg-opacity-20 text-yellow-400' :
                    'bg-gray-500 bg-opacity-20 text-gray-400'
                  }`}>
                    {tip.priority}
                  </span>
                  <span className="text-gray-400 text-xs ml-2">{tip.time}</span>
                </div>
              </div>
              <Button variant="ghost" size="sm" className="text-gray-400 hover:text-white">
                Bookmark
              </Button>
            </div>
          </div>
        ))}
        {tips.length === 0 && (
          <p className="text-gray-400">No improvement tips available yet.</p>
        )}
      </div>
    </div>
  );
}