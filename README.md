# AI Interview Platform

A comprehensive AI-powered platform for mock interviews and candidate evaluation.

## Overview

The AI Interview Platform provides a complete solution for candidates to practice job interviews with AI-powered feedback on:

1. **Resume Analysis** - ATS scoring and missing skills detection
2. **AI Mock Interviews** - Role and difficulty-specific questions
3. **Answer Evaluation** - Semantic relevance, grammar, clarity, technical depth
4. **Speech Analysis** - Speaking speed, pauses, filler words, confidence score
5. **Feedback Dashboard** - Detailed assessment with improvement tips and role recommendations

The platform integrates state-of-the-art machine learning models including Sentence-BERT for semantic analysis, Whisper for speech transcription, and specialized algorithms for technical assessment.


## Technologies

### Frontend
- Next.js 14 with React 18
- Tailwind CSS with shadcn/ui components
- Recharts for data visualization
- Supabase for authentication and storage

### Backend
- FastAPI (Python) with Uvicorn
- PostgreSQL (via Supabase)
- Sentence-BERT for semantic analysis
- Whisper for speech-to-text transcription
- Lipa for speech feature extraction

### Architecture
- Microservices architecture with clear separation of concerns
- Docker containers for consistent development and deployment environments
- CI/CD ready for deployment to Vercel (frontend) and Render (backend)

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/ai-interview-platform.git
   cd ai-interview-platform
   ```

2. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```

3. Install dependencies:
   ```bash
   # Install backend dependencies
   cd backend
   pip install -r requirements.txt
   
   # Install frontend dependencies
   cd ../frontend
   npm install
   ```

4. Start the application:
   ```bash
   # In the project root directory
   docker-compose up
   ```

5. Access the application:
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000/api

## Configuration

You'll need to provide your Supabase credentials in the .env file:

- `SUPABASE_URL`: Your Supabase project URL
- `SUPABASE_ANON_KEY`: Your Supabase anonymous key
- `SUPABASE_SERVICE_KEY`: Your Supabase service role key
- `SECRET_KEY`: A strong secret key for JWT tokens

The default configuration uses the small Whisper model and Sentence-BERT all-MiniLM-L6-v2 model.

## API Documentation

The backend exposes a comprehensive REST API with endpoints for:

- User authentication (registration and login)
- Resume upload and analysis
- Interview session management
- Answer submission and evaluation
- Feedback and analytics

See the OpenAPI specification at http://localhost:8000/docs for detailed API documentation.

## Deployment

The platform is designed for deployment to:
- **Frontend**: Vercel (automatic deployment from GitHub)
- **Backend**: Render (Docker container deployment)
- **Database**: Supabase (production-ready PostgreSQL instance)

All deployment configurations are included in the repository.

## Contributing

We welcome contributions! Please follow these steps:

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a pull request

Please ensure your code follows the existing style and includes appropriate tests.

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgements

- The Sentence-BERT team for the transformer embeddings library
- OpenAI for the Whisper speech recognition model
- The LanguageTool project for grammar checking
- The pdfplumber team for PDF text extraction
- The creators of Librosa for audio feature extraction
- All contributors to the open-source ecosystem that made this project possible




## 🚀 Quick Start for Team Members


### Prerequisites
- Docker Desktop installed
- Git installed
- Supabase account (credentials provided by admin)


1. **Clone the repo:**
   
   git clone https://github.com/yourusername/ai-interview-platform.git
   cd ai-interview-platform

2. Get Supabase credentials from project admin

3.Create your .env file

   Then fill in your credentials:

env
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_ANON_KEY=your-anon-key-here
SUPABASE_SERVICE_KEY=your-service-key-here
DATABASE_URL=postgresql+asyncpg://postgres.xxxx:password@aws-0-region.pooler.supabase.com:5432/postgres
SECRET_KEY=your-secret-key

4.Run with Docker:


docker-compose up

Access at: http://localhost:3000


📦 Installation (Local Development)
If you prefer to run without Docker:

Backend
bash
cd backend
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload --host 0.0.0.0 --port 8000
Frontend
bash
cd frontend
npm install
npm run dev


