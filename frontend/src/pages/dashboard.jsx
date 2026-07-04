import React, { useEffect, useState } from 'react';
import Link from 'next/link';
import { useAuth } from '../hooks/useAuth';
import { useAnalytics } from '../hooks/useAnalytics';
import DashboardLayout from '../components/dashboard/DashboardLayout';
import ScoreCard from '../components/dashboard/ScoreCard';
import SkillRadarChart from '../components/dashboard/SkillRadarChart';
import ConfidenceGraph from '../components/dashboard/ConfidenceGraph';
import RecentInterviews from '../components/dashboard/RecentInterviews';

export default function DashboardPage() {
  const { user } = useAuth();
  const { interviews, analytics } = useAnalytics();
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    if (user) setIsLoading(false);
  }, [user]);

  if (isLoading) {
    return <div className="min-h-screen bg-gray-900 flex items-center justify-center">Loading...</div>;
  }

  return (
    <DashboardLayout>
      <div className="space-y-8">
        {/* Score Card */}
        <ScoreCard
          totalScore={analytics?.averageScore || 0}
          totalInterviews={analytics?.totalInterviews || 0}
          improvement={analytics?.improvement || 0}
          rank={analytics?.rank || 'Bronze'}
        />

        {/* Charts Section */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
          <SkillRadarChart skills={analytics?.skillRadar} />
          <ConfidenceGraph data={interviews} />
        </div>

        {/* Recent Interviews */}
        <RecentInterviews interviews={interviews} />
      </div>
    </DashboardLayout>
  );
}