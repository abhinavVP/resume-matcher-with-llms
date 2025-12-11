from fastapi import APIRouter, UploadFile, File, Depends, HTTPException, Form, BackgroundTasks
from sqlalchemy.orm import Session
from backend.services.data_segmentation import parse_resume
from backend.services.job_search import search_and_save_jobs
from backend.db.database import get_db
from backend.db import models

router = APIRouter()

@router.post("/upload")
async def upload_file(
    background_tasks: BackgroundTasks,
    file: UploadFile = File(...),
    user_id: str = Form(...),
    db: Session = Depends(get_db)
):
    """
    Upload and parse resume, then start background job search.
    
    This endpoint demonstrates:
    - File handling and validation
    - Data parsing and processing
    - Database transactions
    - Background task processing
    - Comprehensive error handling
    """
    try:
        user_id_int = int(user_id)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid user ID format")

    user = db.query(models.User).filter(models.User.user_id == user_id_int).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    if not file.filename:
        raise HTTPException(status_code=400, detail="No file provided")
    
    if not file.content_type or not file.content_type.startswith('application/pdf'):
        raise HTTPException(status_code=400, detail="Only PDF files are supported")

    try:
        file_contents = await file.read()
        resume_data = parse_resume(file_contents)
        
        if not resume_data:
            raise HTTPException(status_code=400, detail="Failed to parse resume content")
            
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error parsing resume: {str(e)}")

    try:
        resume = models.Resume(
            uploaded_file_name=file.filename,
            parsed_data=resume_data,
            user_id=user_id_int
        )

        db.add(resume)
        db.commit()
        db.refresh(resume)

        background_tasks.add_task(
            search_and_save_jobs, 
            resume.resume_id, 
            resume_data
        )

        return {
            "message": "Resume uploaded successfully. Job search started in background.",
            "resume_id": resume.resume_id,
            "data": resume_data,
            "status": "processing",
            "job_search_status": "started"
        }
        
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Failed to save resume: {str(e)}")

@router.get("/get/{user_id}")
async def get_user_resume(user_id: int, db: Session = Depends(get_db)):
    """
    Get resume data for a user.
    """
    resume = db.query(models.Resume).filter(models.Resume.user_id == user_id).first()
    if not resume:
        raise HTTPException(status_code=404, detail="No resume found for this user")

    return {
        "resume_id": resume.resume_id,
        "uploaded_file_name": resume.uploaded_file_name,
        "parsed_data": resume.parsed_data,
        "user_id": resume.user_id
    }

@router.get("/status/{user_id}")
async def get_resume_status(user_id: int, db: Session = Depends(get_db)):
    """
    Get the status of resume processing and job search for a user.
    Useful for checking if background job search has completed.
    """
    resume = db.query(models.Resume).filter(models.Resume.user_id == user_id).first()
    if not resume:
        raise HTTPException(status_code=404, detail="No resume found for this user")

    # Check if jobs have been found and linked to this resume
    jobs_count = len(resume.jobs) if hasattr(resume, 'jobs') and resume.jobs else 0
    
    return {
        "resume_id": resume.resume_id,
        "user_id": resume.user_id,
        "job_search_status": "completed" if jobs_count > 0 else "processing",
        "jobs_found": jobs_count,
        "message": f"Found {jobs_count} matching jobs" if jobs_count > 0 else "Job search in progress..."
    }
