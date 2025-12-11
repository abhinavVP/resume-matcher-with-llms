from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from backend.db.database import get_db
from backend.db import models

router = APIRouter()

@router.get("/user/{user_id}")
async def get_user_jobs(user_id: int, db: Session = Depends(get_db)):
    """
    Get all jobs associated with a user's resume.
    """
    resume = db.query(models.Resume).filter(models.Resume.user_id == user_id).first()
    if not resume:
        raise HTTPException(status_code=404, detail="No resume found for this user")

    jobs = db.query(models.Job).join(models.resume_jobs).filter(
        models.resume_jobs.c.resume_id == resume.resume_id
    ).all()
    
    jobs_data = []
    for job in jobs:
        jobs_data.append({
            "job_id": job.job_id,
            "job_title": job.job_title,
            "employer_name": job.employer_name,
            "job_employment_type": job.job_employment_type,
            "job_publisher": job.job_publisher,
            "job_apply_link": job.job_apply_link,
            "job_location": job.job_location
        })

    return {
        "user_id": user_id,
        "resume_id": resume.resume_id,
        "jobs": jobs_data,
        "total_jobs": len(jobs_data),
        "status": "completed" if jobs_data else "no_jobs_found"
    }