import React, { useState, useEffect } from 'react';
import Link from 'next/link';
import { useAuth } from '../hooks/useAuth';
import { useInterview } from '../hooks/useInterview';
import DashboardLayout from '../components/dashboard/DashboardLayout';
import InterviewSetup from '../components/interview/InterviewSetup';
import QuestionDisplay from '../components/interview/QuestionDisplay';
import AnswerInput from '../components/interview/AnswerInput';
import AudioRecorder from '../components/interview/AudioRecorder';
import InterviewProgress from '../components/interview/InterviewProgress';

export default function InterviewPage() {
  const { user } = useAuth();
  const {
    interview,
    isSetupOpen,
    isLoading,
    question,
    currentQuestion,
    questions,
    progress,
    startInterview,
    submitAnswer,
    nextQuestion,
    endInterview,
    resetInterview,
  } = useInterview();

  const [showAudio, setShowAudio] = useState(false);
  const [answerText, setAnswerText] = useState('');

  useEffect(() => {
    if (question && !showAudio) {
      setAnswerText('');
    }
  }, [question, showAudio]);

  const handleAnswerSubmit = async () => {
    const answer = showAudio ? null : answerText;
    const audioUrl = showAudio ? null : undefined;

    await submitAnswer(answer, audioUrl);
    setAnswerText('');
    setShowAudio(false);
  };

  if (isLoading) {
    return <div className="min-h-screen bg-gray-900 flex items-center justify-center">Loading...</div>;
  }

  return (
    <DashboardLayout>
      <h1 className="text-3xl font-bold mb-8">Mock Interview</h1>

      {!interview && !isSetupOpen && (
        <div className="flex justify-center">
          <button
            onClick={() => startInterview()}
            className="bg-blue-600 hover:bg-blue-700 text-white px-12 py-6 rounded-xl font-semibold text-lg shadow-lg transform hover:-translate-y-1 transition"
          >
            Start New Interview
          </button>
        </div>
      )}

      {isSetupOpen && (
        <InterviewSetup
          onClose={() => {
            resetInterview();
          }}
          onStart={(role, difficulty, numQuestions) => startInterview(role, difficulty, numQuestions)}
        />
      )}

      {interview && question && (
        <div className="space-y-8">
          <InterviewProgress progress={progress} total={questions?.length || 5} />

          <QuestionDisplay question={question} questionNumber={currentQuestion} />

          <div className="flex flex-col space-y-4">
            <div className="flex space-x-4">
              <button
                onClick={() => setShowAudio(!showAudio)}
                className={`px-6 py-3 rounded-xl font-medium transition ${
                  showAudio
                    ? 'bg-blue-600 text-white'
                    : 'bg-gray-700 text-gray-300 hover:bg-gray-600'
                }`}
              >
                {showAudio ? 'Text Answer' : 'Voice Answer'}
              </button>
            </div>

            {showAudio ? (
              <AudioRecorder
                onRecord={(audioBlob) => {
                  // In a real implementation, upload audio and get URL
                  submitAnswer(null, 'temp-audio-url.mp3');
                }}
              />
            ) : (
              <AnswerInput
                answer={answerText}
                onChange={(text) => setAnswerText(text)}
                onSubmit={handleAnswerSubmit}
              />
            )}
          </div>

          <div className="flex justify-between mt-8">
            {currentQuestion < (questions?.length || 5) ? (
              <button
                onClick={nextQuestion}
                className="bg-gray-700 hover:bg-gray-600 text-white px-6 py-3 rounded-xl font-medium transition"
              >
                Skip Question
              </button>
            ) : (
              <button
                onClick={endInterview}
                className="bg-green-600 hover:bg-green-700 text-white px-6 py-3 rounded-xl font-medium transition"
              >
                End Interview
              </button>
            )}
          </div>
        </div>
      )}
    </DashboardLayout>
  );
}