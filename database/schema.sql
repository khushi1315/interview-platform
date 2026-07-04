-- SQL script for AI Interview Platform
-- Generated: 2026-07-03

-- Enable UUID extension
CREATE EXTENSION IF NOT EXISTS uuid_ossp;

-- USERS TABLE
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    email VARCHAR(255) UNIQUE NOT NULL,
    name VARCHAR(255),
    password_hash TEXT NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    total_interviews INTEGER DEFAULT 0,
    average_score DOUBLE PRECISION DEFAULT 0.0
);

-- RESUMES TABLE
CREATE TABLE resumes (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    file_url VARCHAR(512),
    extracted_text TEXT,
    ats_score INTEGER,
    missing_skills JSONB,
    recommended_roles JSONB,
    uploaded_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    parsed_at TIMESTAMP WITH TIME ZONE
);

-- INTERVIEWS TABLE
CREATE TABLE interviews (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    role VARCHAR(255),
    difficulty VARCHAR(50),
    status VARCHAR(50) DEFAULT 'in_progress',
    total_score DOUBLE PRECISION,
    questions_asked INTEGER,
    start_time TIMESTAMP WITH TIME ZONE,
    end_time TIMESTAMP WITH TIME ZONE,
    duration INTEGER
);

-- ANSWERS TABLE
CREATE TABLE answers (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    interview_id UUID REFERENCES interviews(id) ON DELETE CASCADE,
    question TEXT NOT NULL,
    question_number INTEGER NOT NULL,
    user_answer_text TEXT,
    user_answer_audio_url VARCHAR(512),
    expected_answer TEXT,
    semantic_score DOUBLE PRECISION,
    grammar_score DOUBLE PRECISION,
    clarity_score DOUBLE PRECISION,
    technical_score DOUBLE PRECISION,
    nlp_score DOUBLE PRECISION,
    confidence_score DOUBLE PRECISION,
    speech_metrics JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- FEEDBACK TABLE
CREATE TABLE feedback (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    interview_id UUID REFERENCES interviews(id) ON DELETE CASCADE,
    strengths JSONB,
    weaknesses JSONB,
    improvement_tips JSONB,
    recommended_roles JSONB,
    learning_path JSONB,
    generated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- INDEXES
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_resumes_user_id ON resumes(user_id);
CREATE INDEX idx_interviews_user_id ON interviews(user_id);
CREATE INDEX idx_interviews_status ON interviews(status);
CREATE INDEX idx_interviews_role ON interviews(role);
CREATE INDEX idx_answers_interview_id ON answers(interview_id);
CREATE INDEX idx_answers_question_number ON answers(interview_id, question_number);
CREATE INDEX idx_feedback_interview_id ON feedback(interview_id);

-- TRIGGERS FOR updated_at
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER update_users_updated_at
    BEFORE UPDATE ON users
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();

-- Row Level Security (RLS) Policies
-- Enable RLS on all tables
ALTER TABLE users ENABLE ROW LEVEL SECURITY;
ALTER TABLE resumes ENABLE ROW LEVEL SECURITY;
ALTER TABLE interviews ENABLE ROW LEVEL SECURITY;
ALTER TABLE answers ENABLE ROW LEVEL SECURITY;
ALTER TABLE feedback ENABLE ROW LEVEL SECURITY;

-- USERS POLICIES
CREATE POLICY users_manage_own ON users
FOR ALL USING (auth.role() = 'authenticated' AND auth.uid() = id);

-- RESUMES POLICIES
CREATE POLICY resumes_view_own ON resumes
FOR SELECT USING (auth.role() = 'authenticated' AND auth.uid() = user_id);

CREATE POLICY resumes_insert_own ON resumes
FOR INSERT WITH CHECK (auth.role() = 'authenticated' AND auth.uid() = user_id);

CREATE POLICY resumes_update_own ON resumes
FOR UPDATE USING (auth.role() = 'authenticated' AND auth.uid() = user_id);

CREATE POLICY resumes_delete_own ON resumes
FOR DELETE USING (auth.role() = 'authenticated' AND auth.uid() = user_id);

-- INTERVIEWS POLICIES
CREATE POLICY interviews_view_own ON interviews
FOR SELECT USING (auth.role() = 'authenticated' AND auth.uid() = user_id);

CREATE POLICY interviews_insert_own ON interviews
FOR INSERT WITH CHECK (auth.role() = 'authenticated' AND auth.uid() = user_id);

CREATE POLICY interviews_update_own ON interviews
FOR UPDATE USING (auth.role() = 'authenticated' AND auth.uid() = user_id);

-- ANSWERS POLICIES
CREATE POLICY answers_view_own ON answers
FOR SELECT USING (
    auth.role() = 'authenticated'
    AND EXISTS (
        SELECT 1 FROM interviews i
        WHERE i.id = answers.interview_id AND i.user_id = auth.uid()
    )
);

CREATE POLICY answers_insert_own ON answers
FOR INSERT WITH CHECK (
    auth.role() = 'authenticated'
    AND EXISTS (
        SELECT 1 FROM interviews i
        WHERE i.id = answers.interview_id AND i.user_id = auth.uid()
    )
);

-- FEEDBACK POLICIES
CREATE POLICY feedback_view_own ON feedback
FOR SELECT USING (
    auth.role() = 'authenticated'
    AND EXISTS (
        SELECT 1 FROM interviews i
        WHERE i.id = feedback.interview_id AND i.user_id = auth.uid()
    )
);

CREATE POLICY feedback_insert_own ON feedback
FOR INSERT WITH CHECK (
    auth.role() = 'authenticated'
    AND EXISTS (
        SELECT 1 FROM interviews i
        WHERE i.id = feedback.interview_id AND i.user_id = auth.uid()
    )
);

-- Trigger for automatic feedback generation after interview completion
-- This is a simplified version - actual logic would be handled by application service
CREATE OR REPLACE FUNCTION generate_feedback_after_interview()
RETURNS TRIGGER AS $$
DECLARE
    feedback_data JSONB;
BEGIN
    IF NEW.status = 'completed' THEN
        -- This would generate feedback data based on all answers
        -- In production this would call the AI feedback generation service
        feedback_data := '{}'::JSONB;

        INSERT INTO feedback (interview_id, generated_at)
        VALUES (NEW.id, NOW());
    END IF;

    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trigger_generate_feedback
AFTER UPDATE ON interviews
FOR EACH ROW
WHEN (NEW.status = 'completed' AND OLD.status != 'completed')
EXECUTE FUNCTION generate_feedback_after_interview();

-- Function to update user stats after interview completion
CREATE OR REPLACE FUNCTION update_user_stats_after_interview()
RETURNS TRIGGER AS $$
BEGIN
    IF NEW.status = 'completed' THEN
        UPDATE users
        SET
            total_interviews = total_interviews + 1,
            average_score = (
                (average_score * (total_interviews)) + NEW.total_score
            ) / (total_interviews + 1)
        WHERE id = NEW.user_id;
    END IF;

    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trigger_update_user_stats
AFTER UPDATE ON interviews
FOR EACH ROW
WHEN (NEW.status = 'completed' AND OLD.status != 'completed')
EXECUTE FUNCTION update_user_stats_after_interview();