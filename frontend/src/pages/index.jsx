import React from 'react';
import Link from 'next/link';

export default function LandingPage() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-900 via-purple-900 to-indigo-900 text-white">
      {/* Header */}
      <header className="container mx-auto px-6 py-8 flex justify-between items-center">
        <h1 className="text-3xl font-bold bg-gradient-to-r from-blue-400 to-purple-400 bg-clip-text text-transparent">
          AIInterview
        </h1>
        <nav className="hidden md:flex space-x-8">
          <Link href="/login" className="hover:text-blue-300 transition">Login</Link>
          <Link href="/signup" className="hover:text-blue-300 transition">Signup</Link>
        </nav>
      </header>

      {/* Hero Section */}
      <main className="container mx-auto px-6 py-20 text-center">
        <h2 className="text-5xl md:text-7xl font-bold mb-6">
          Master Your <span className="bg-gradient-to-r from-blue-400 to-purple-400 bg-clip-text text-transparent">Interview</span>
        </h2>
        <p className="text-xl md:text-2xl mb-10 max-w-3xl mx-auto text-gray-300">
          AI-powered mock interviews with real-time feedback on answers, confidence, and resume quality.
        </p>
        <div className="flex flex-col sm:flex-row gap-4 justify-center">
          <Link href="/signup" className="bg-gradient-to-r from-blue-500 to-purple-600 px-8 py-4 rounded-full font-semibold text-white shadow-lg hover:shadow-xl transform hover:-translate-y-1 transition-all duration-300">
            Start Free Interview
          </Link>
          <Link href="/login" className="border-2 border-white px-8 py-4 rounded-full font-semibold text-white hover:bg-white hover:text-gray-900 transition-all duration-300">
            Sign In
          </Link>
        </div>
      </main>

      {/* Features Section */}
      <section className="container mx-auto px-6 py-20">
        <h3 className="text-3xl font-bold text-center mb-16">How It Works</h3>
        <div className="grid md:grid-cols-3 gap-12">
          <div className="bg-white bg-opacity-10 backdrop-blur-md rounded-2xl p-8 text-center">
            <div className="w-16 h-16 bg-blue-500 rounded-full flex items-center justify-center mx-auto mb-6">
              <span className="text-2xl">👤</span>
            </div>
            <h4 className="text-xl font-semibold mb-4">Upload Resume</h4>
            <p className="text-gray-300">Get instant ATS score and skill gap analysis before your interview.</p>
          </div>
          <div className="bg-white bg-opacity-10 backdrop-blur-md rounded-2xl p-8 text-center">
            <div className="w-16 h-16 bg-purple-500 rounded-full flex items-center justify-center mx-auto mb-6">
              <span className="text-2xl">🗣️</span>
            </div>
            <h4 className="text-xl font-semibold mb-4">Mock Interview</h4>
            <p className="text-gray-300">Practice with AI interviewers, record answers, get speech and NLP feedback.</p>
          </div>
          <div className="bg-white bg-opacity-10 backdrop-blur-md rounded-2xl p-8 text-center">
            <div className="w-16 h-16 bg-indigo-500 rounded-full flex items-center justify-center mx-auto mb-6">
              <span className="text-2xl">📈</span>
            </div>
            <h4 className="text-xl font-semibold mb-4">Personalized Feedback</h4>
            <p className="text-gray-300">Detailed report with strengths, weaknesses, and improvement roadmap.</p>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="container mx-auto px-6 py-12 text-center text-gray-400">
        <p>&copy; 2026 AIInterview. All rights reserved.</p>
      </footer>
    </div>
  );
}