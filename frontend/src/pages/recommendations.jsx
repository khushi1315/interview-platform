import React from 'react';
import Link from 'next/link';
import { useAuth } from '../hooks/useAuth';
import { useRecommendations } from '../hooks/useRecommendations';
import DashboardLayout from '../components/dashboard/DashboardLayout';
import RoleRecommendations from '../components/feedback/RoleRecommendations';

export default function RecommendationsPage() {
  const { user } = useAuth();
  const { recommendations, loading } = useRecommendations();

  if (loading) {
    return <div className="min-h-screen bg-gray-900 flex items-center justify-center">Loading recommendations...</div>;
  }

  if (!recommendations || !recommendations.length) {
    return (
      <DashboardLayout>
        <div className="text-center py-20">
          <p className="text-gray-400 text-xl">No role recommendations available. Complete your first interview or upload your resume to get personalized suggestions.</p>
          <Link href="/resume" className="mt-4 inline-block bg-blue-600 hover:bg-blue-700 text-white px-8 py-3 rounded-xl font-semibold transition">
            Upload Resume
          </Link>
        </div>
      </DashboardLayout>
    );
  }

  return (
    <DashboardLayout>
      <h1 className="text-3xl font-bold mb-8">Role Recommendations</h1>
      {recommendations.map((rec, index) => (
        <RoleRecommendations
          key={index}
          role={rec.role}
          matchPercentage={rec.matchPercentage}
          requiredSkills={rec.requiredSkills}
          missingSkills={rec.missingSkills}
          salaryRange={rec.salaryRange}
        />
      ))}
    </DashboardLayout>
  );
}