import React from 'react';
import Link from 'next/link';
import { useAuth } from '../hooks/useAuth';
import { useFeedback } from '../hooks/useFeedback';
import DashboardLayout from '../components/dashboard/DashboardLayout';
import FeedbackDashboard from '../components/feedback/FeedbackDashboard';

export default function FeedbackPage() {
  const { user } = useAuth();
  const { feedback, loading } = useFeedback();

  if (loading) {
    return <div className="min-h-screen bg-gray-900 flex items-center justify-center">Loading feedback...</div>;
  }

  if (!feedback) {
    return (
      <DashboardLayout>
        <div className="text-center py-20">
          <p className="text-gray-400 text-xl">No feedback available. Complete your first interview to see results.</p>
          <Link href="/interview" className="mt-4 inline-block bg-blue-600 hover:bg-blue-700 text-white px-8 py-3 rounded-xl font-semibold transition">
            Start Interview
          </Link>
        </div>
      </DashboardLayout>
    );
  }

  return (
    <DashboardLayout>
      <h1 className="text-3xl font-bold mb-8">Interview Feedback</h1>
      <FeedbackDashboard feedback={feedback} />
    </DashboardLayout>
  );
}