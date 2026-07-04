import React from 'react';
import Link from 'next/link';
import { format } from 'date-fns';

export default function RecentInterviews({ interviews = [] }) {
  const sortedInterviews = [...interviews].sort((a, b) =>
    new Date(b.start_time) - new Date(a.start_time)
  ).slice(0, 5);

  return (
    <div className="bg-gray-800 rounded-2xl p-6">
      <div className="flex justify-between items-center mb-6">
        <h3 className="text-xl font-bold">Recent Interviews</h3>
        <Link href="/dashboard" className="text-blue-500 hover:text-blue-400 text-sm font-medium">
          View All
        </Link>
      </div>

      <div className="overflow-x-auto">
        <table className="min-w-full">
          <thead>
            <tr className="border-b border-gray-700">
              <th className="text-left py-3 px-4 text-gray-400 text-sm font-medium">Date</th>
              <th className="text-left py-3 px-4 text-gray-400 text-sm font-medium">Role</th>
              <th className="text-left py-3 px-4 text-gray-400 text-sm font-medium">Score</th>
              <th className="text-left py-3 px-4 text-gray-400 text-sm font-medium">Duration</th>
              <th className="text-right py-3 px-4 text-gray-400 text-sm font-medium">Actions</th>
            </tr>
          </thead>
          <tbody>
            {sortedInterviews.map((interview, index) => (
              <tr
                key={interview.id}
                className={`border-b border-gray-700 hover:bg-gray-700 transition ${index === sortedInterviews.length - 1 ? '' : ''}`}
              >
                <td className="py-3 px-4 text-gray-300 text-sm">
                  {format(new Date(interview.start_time), 'MMM d, yyyy')}
                </td>
                <td className="py-3 px-4 text-gray-300 text-sm">{interview.role}</td>
                <td className="py-3 px-4 text-gray-300 text-sm">
                  <span className="bg-green-500 bg-opacity-20 text-green-400 px-2 py-1 rounded text-xs">
                    {interview.totalScore.toFixed(0)}%
                  </span>
                </td>
                <td className="py-3 px-4 text-gray-300 text-sm">
                  {Math.floor(interview.duration / 60)}min
                </td>
                <td className="py-3 px-4 text-right">
                  <Link
                    href={`/feedback?id=${interview.id}`}
                    className="text-blue-500 hover:text-blue-400 text-sm font-medium"
                  >
                    View Feedback
                  </Link>
                </td>
              </tr>
            ))}
            {sortedInterviews.length === 0 && (
              <tr>
                <td colSpan="5" className="py-4 text-center text-gray-500">
                  No interviews yet. Start your first interview to see results here.
                </td>
              </tr>
            )}
          </tbody>
        </table>
      </div>
    </div>
  );
}