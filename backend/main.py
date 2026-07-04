from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import auth, resume, interview, analysis, feedback
from app.core.config import settings
from app.core.database import engine, Base
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="AI Interview Platform",
    description="AI-powered platform for mock interviews and resume analysis",
    version="1.0.0",
)

# Set up CORS
origins = [
    "http://localhost:3000",
    "http://localhost:8000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(resume.router, prefix="/api/resume", tags=["resume"])
app.include_router(interview.router, prefix="/api/interview", tags=["interview"])
app.include_router(analysis.router, prefix="/api/analysis", tags=["analysis"])
app.include_router(feedback.router, prefix="/api/feedback", tags=["feedback"])

# Create database tables
@app.on_event("startup")
async def on_startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    logger.info("Database tables created")

# Shutdown event
@app.on_event("shutdown")
async def on_shutdown():
    logger.info("Application shutting down")

# Health check endpoint
@app.get("/health")
async def health_check():
    return {"status": "ok", "service": "AI Interview Platform"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)