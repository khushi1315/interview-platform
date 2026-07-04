import React, { useState } from 'react';
import Link from 'next/link';
import { useAuth } from '../hooks/useAuth';
import { useResume } from '../hooks/useResume';
import DashboardLayout from '../components/dashboard/DashboardLayout';
import ResumeUploader from '../components/resume/ResumeUploader';
import ResumeAnalysis from '../components/resume/ResumeAnalysis';
import SkillGapDisplay from '../components/resume/SkillGapDisplay';

export default function ResumePage() {
  const { user } = useAuth();
  const { resume, analyzeResume, getResumeAnalysis } = useResume();
  const [isAnalyzing, setIsAnalyzing] = useState(false);

  const handleUpload = async (file) => {
    setIsAnalyzing(true);
    await analyzeResume(file);
    getResumeAnalysis();
    setIsAnalyzing(false);
  };

  return (
    <DashboardLayout>
      <h1 className="text-3xl font-bold mb-8">Resume Analyzer</h1>

      {!resume ? (
        <div className="max-w-4xl mx-auto">
          <ResumeUploader onUpload={handleUpload} />
          {isAnalyzing && (
            <div className="mt-8 p-6 bg-gray-800 rounded-xl text-center">
              <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-500 mx-auto mb-4"></div>
              <p className="text-gray-300">Analyzing your resume... this may take a moment.</p>
            </div>
          )}
        </div>
      ) : (
        <div className="max-w-4xl mx-auto space-y-8">
          <ResumeAnalysis analysis={resume} />
          <SkillGapDisplay skills={resume.missingSkills} />
          <div className="text-center">
            <button className="bg-blue-600 hover:bg-blue-700 text-white px-8 py-3 rounded-xl font-semibold transition">
              Download Report
            </button>
          </div>
        </div>
      )}
    </DashboardLayout>
  );
}