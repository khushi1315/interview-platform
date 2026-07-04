import React from 'react';
import { motion } from 'framer-motion';

export default function ScoreCard({ totalScore, totalInterviews, improvement, rank }) {
  return (
    <div className="grid grid-cols-1 md:grid-cols-4 gap-6">
      {/* Overall Score */}
      <motion.div
        className="bg-gradient-to-br from-blue-600 to-blue-800 p-6 rounded-2xl text-center"
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 0.2 }}
      >
        <h3 className="text-sm text-blue-200 font-medium">Overall Score</h3>
        <p className="text-4xl font-bold mt-2">{totalScore.toFixed(0)}</p>
        <div className="mt-2 bg-blue-500 bg-opacity-30 rounded-full h-2 w-1/2 mx-auto">
          <div
            className="bg-yellow-400 h-2 rounded-full"
            style={{ width: `${totalScore}%` }}
          ></div>
        </div>
      </motion.div>

      {/* Total Interviews */}
      <motion.div
        className="bg-gradient-to-br from-purple-600 to-purple-800 p-6 rounded-2xl text-center"
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 0.4 }}
      >
        <h3 className="text-sm text-purple-200 font-medium">Total Interviews</h3>
        <p className="text-4xl font-bold mt-2">{totalInterviews}</p>
      </motion.div>

      {/* Improvement */}
      <motion.div
        className="bg-gradient-to-br from-green-600 to-green-800 p-6 rounded-2xl text-center"
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 0.6 }}
      >
        <h3 className="text-sm text-green-200 font-medium">Improvement</h3>
        <p className="text-4xl font-bold mt-2">{improvement > 0 ? '+' : ''}{improvement.toFixed(0)}%</p>
        <p className="text-green-300 text-sm mt-1">from last interview</p>
      </motion.div>

      {/* Rank */}
      <motion.div
        className="bg-gradient-to-br from-yellow-600 to-yellow-800 p-6 rounded-2xl text-center"
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 0.8 }}
      >
        <h3 className="text-sm text-yellow-200 font-medium">Your Rank</h3>
        <p className="text-4xl font-bold mt-2">{rank}</p>
        <div className="flex justify-center mt-2 space-x-1">
          {[...Array(3)].map((_, i) => (
            <div
              key={i}
              className={`w-2 h-2 rounded-full ${i < (rank === 'Gold' ? 3 : rank === 'Silver' ? 2 : 1) ? 'bg-yellow-400' : 'bg-gray-600'}`}
            ></div>
          ))}
        </div>
      </motion.div>
    </div>
  );
}