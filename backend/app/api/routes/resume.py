from fastapi import APIRouter, UploadFile, File, HTTPException, status, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.models.resume import Resume
from app.schemas.request import ResumeUploadRequest
from app.schemas.response import ResumeAnalysisResponse
from app.services.resume_service import ResumeService
from app.core.supabase_client import upload_file_to_storage, get_supabase_client
import uuid
import logging

router = APIRouter()
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Upload resume and get analysis
@router.post("/upload-resume", response_model=ResumeAnalysisResponse, status_code=201)
async def upload_resume(
    file: UploadFile = File(...),
    db: AsyncSession = Depends(get_db)
):
    # Validate file type
    if file.content_type != "application/pdf":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only PDF files are allowed"
        )

    # Read file content
    file_content = await file.read()

    # Upload to Supabase storage
    file_path = f"resumes/{uuid.uuid4()}.pdf"
    try:
        file_url = upload_file_to_storage("resume-storage", file_path, file_content)
    except Exception as e:
        logger.error(f"Failed to upload file to storage: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to upload file"
        )

    # Process resume
    resume_service = ResumeService()
    try:
        analysis = await resume_service.analyze_resume(file_content)
    except Exception as e:
        logger.error(f"Failed to analyze resume: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to analyze resume"
        )

    # Save to database
    resume = Resume(
        file_url=file_url,
        extracted_text=analysis["extracted_text"],
        ats_score=analysis["ats_score"],
        missing_skills=analysis["missing_skills"],
        recommended_roles=analysis["recommended_roles"],
        parsed_at=analysis["parsed_at"]
    )
    db.add(resume)
    await db.commit()
    await db.refresh(resume)

    return ResumeAnalysisResponse(**analysis)

# Get resume analysis by ID
@router.get("/resume-analysis/{resume_id}", response_model=ResumeAnalysisResponse)
async def get_resume_analysis(resume_id: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(Resume).where(Resume.id == uuid.UUID(resume_id))
    )
    resume = result.scalar_one_or_none()

    if not resume:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resume not found"
        )

    return ResumeAnalysisResponse(
        ats_score=resume.ats_score,
        missing_skills=resume.missing_skills,
        recommended_roles=resume.recommended_roles,
        skill_gaps=[]  # Implement if needed
    )

# Get all resumes for user (implementation pending)
@router.get("/resumes")
async def get_resumes():
    return []

# Delete resume
@router.delete("/resume/{resume_id}")
async def delete_resume(resume_id: str):
    # Implementation pending
    return {"message": "Resume deleted"}