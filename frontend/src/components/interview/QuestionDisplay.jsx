import React from 'react';
import { Badge } from '@/components/ui/badge';

export default function QuestionDisplay({ question, questionNumber }) {
  return (
    <div className="bg-gray-800 rounded-2xl p-6">
      <div className="flex items-center justify-between mb-4">
        <div className="flex items-center space-x-2">
          <span className="text-sm font-medium text-gray-400">Question {questionNumber}</span>
          <Badge variant="secondary">Technical</Badge>
        </div>
        <Badge variant="outline" className="bg-yellow-500 bg-opacity-20 text-yellow-300 border-yellow-500">Medium</Badge>
      </div>

      <p className="text-lg text-gray-300 leading-relaxed">
        {question}
      </p>

      <div className="mt-6 flex justify-center">
        <div className="text-sm text-gray-400 flex items-center">
          <div className="w-4 h-4 bg-gray-600 rounded-full mr-2 animate-pulse"></div>
          AI Interviewer is thinking...
        </div>
      </div>
    </div>
  );
}