import React from 'react';
import ScoreCard from '../dashboard/ScoreCard';
import StrengthWeakness from './StrengthWeakness';
import ImprovementTips from './ImprovementTips';
import RoleRecommendations from './RoleRecommendations';

export default function FeedbackDashboard({ feedback }) {
  return (
    <div className="space-y-8">
      {/* Overall Score Card */}
      <ScoreCard
        totalScore={feedback.score}
        totalInterviews={feedback.totalInterviews}
        improvement={feedback.improvement}
        rank={feedback.rank}
      />

      {/* Strengths and Weaknesses */}
      <StrengthWeakness
        strengths={feedback.strengths}
        weaknesses={feedback.weaknesses}
      />

      {/* Improvement Tips */}
      <ImprovementTips tips={feedback.improvement_tips} />

      {/* Role Recommendations */}
      <RoleRecommendations
        role={feedback.recommended_roles?.[0]?.role || ''}
        matchPercentage={feedback.recommended_roles?.[0]?.matchPercentage || 0}
        requiredSkills={feedback.recommended_roles?.[0]?.requiredSkills || []}
        missingSkills={feedback.recommended_roles?.[0]?.missingSkills || []}
        salaryRange={feedback.recommended_roles?.[0]?.salaryRange || ''}
      />
    </div>
  );
}