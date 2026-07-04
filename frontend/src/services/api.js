import axios from 'axios';

const API_URL = process.env.NEXT_PUBLIC_API_URL;

if (!API_URL) {
  throw new Error('API URL must be provided');
}

const api = axios.create({
  baseURL: API_URL,
  timeout: 10000,
});

// Request interceptor for API calls
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor for API calls
api.interceptors.response.use(
  (response) => {
    return response;
  },
  async (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('token');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

export const api = {
  // Auth
  register: (data) => api.post('/api/auth/register', data),
  login: (data) => api.post('/api/auth/login', data),
  logout: () => api.post('/api/auth/logout'),
  getUser: () => api.get('/api/auth/user'),

  // Resume
  uploadResume: (formData) => api.post('/api/resume/upload-resume', formData, {
    headers: {
      'Content-Type': 'multipart/form-data',
    },
  }),
  getResumeAnalysis: (resumeId) => api.get(`/api/resume/resume-analysis/${resumeId}`),
  getResumes: () => api.get('/api/resume/resumes'),
  deleteResume: (resumeId) => api.delete(`/api/resume/resume/${resumeId}`),

  // Interview
  startInterview: (data) => api.post('/api/interview/start-interview', data),
  submitAnswer: (data) => api.post('/api/interview/submit-answer', data),
  getNextQuestion: (interviewId) => api.get(`/api/interview/next-question/${interviewId}`),
  endInterview: (interviewId) => api.post(`/api/interview/end-interview/${interviewId}`),
  getInterview: (interviewId) => api.get(`/api/interview/interview/${interviewId}`),

  // Analysis
  analyzeAnswer: (data) => api.post('/api/analysis/analyze-answer', data),
  analyzeSpeech: (data) => api.post('/api/analysis/analyze-speech', data),
  getAnalytics: () => api.get('/api/analytics/dashboard'),

  // Feedback
  getFeedback: (interviewId) => api.get(`/api/feedback/feedback/${interviewId}`),
  getFeedbackSummary: () => api.get('/api/feedback/feedback/summary'),
  getRecommendations: () => api.get('/api/feedback/recommendations'),
};