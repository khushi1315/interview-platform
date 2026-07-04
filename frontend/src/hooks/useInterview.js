import { useState, useEffect } from 'react';
import { api } from '../services/api';
import { useAuth } from './useAuth';

export function useInterview() {
  const { user } = useAuth();
  const [interview, setInterview] = useState(null);
  const [question, setQuestion] = useState(null);
  const [questions, setQuestions] = useState([]);
  const [currentQuestion, setCurrentQuestion] = useState(1);
  const [progress, setProgress] = useState(0);
  const [isLoading, setIsLoading] = useState(false);
  const [isSetupOpen, setIsSetupOpen] = useState(false);
  const [answers, setAnswers] = useState([]);

  // Reset interview state
  const resetInterview = () => {
    setInterview(null);
    setQuestion(null);
    setQuestions([]);
    setCurrentQuestion(1);
    setProgress(0);
    setAnswers([]);
  };

  // Start a new interview
  const startInterview = async (role, difficulty, numQuestions) => {
    setIsLoading(true);
    try {
      const response = await api.startInterview({
        role,
        difficulty,
        num_questions: numQuestions,
      });

      setInterview(response.data);
      setQuestions(response.data.questions || []);
      setQuestion(response.data.questions[0] || '');
      setProgress(0);
      setCurrentQuestion(1);
      setAnswers([]);
      setIsSetupOpen(false);

      return response.data;
    } catch (error) {
      console.error('Failed to start interview:', error);
      throw error;
    } finally {
      setIsLoading(false);
    }
  };

  // Submit answer for current question
  const submitAnswer = async (answerText, audioUrl) => {
    setIsLoading(true);
    try {
      const response = await api.submitAnswer({
        interview_id: interview.id,
        answer_text: answerText,
        audio_url: audioUrl,
        question_number: currentQuestion,
      });

      // Add answer to answers list
      const newAnswer = {
        question: question,
        text: answerText,
        audio: audioUrl,
        score: response.data?.question_score || 0
      };

      setAnswers([...answers, newAnswer]);

      // Update progress
      setProgress(progress + 1);
      setCurrentQuestion(currentQuestion + 1);

      // Get next question if exists
      if (currentQuestion < questions.length) {
        const nextQuestion = questions[currentQuestion];
        setQuestion(nextQuestion);
      }

      return response.data;
    } catch (error) {
      console.error('Failed to submit answer:', error);
      throw error;
    } finally {
      setIsLoading(false);
    }
  };

  // Go to next question
  const nextQuestion = () => {
    if (currentQuestion < questions.length) {
      setCurrentQuestion(currentQuestion + 1);
      setQuestion(questions[currentQuestion]);
    }
  };

  // End the interview
  const endInterview = async () => {
    setIsLoading(true);
    try {
      const response = await api.endInterview(interview.id);
      setInterview({ ...interview, status: 'completed', total_score: response.data.total_score });
      return response.data;
    } catch (error) {
      console.error('Failed to end interview:', error);
      throw error;
    } finally {
      setIsLoading(false);
    }
  };

  return {
    interview,
    question,
    questions,
    currentQuestion,
    progress,
    isLoading,
    isSetupOpen,
    answers,
    resetInterview,
    startInterview,
    submitAnswer,
    nextQuestion,
    endInterview,
    setIsSetupOpen
  };
}