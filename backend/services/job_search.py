import os
import time
import httpx
from backend.db.database import SessionLocal
from backend.db import models

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/generate")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "phi3:mini")
JSEARCH_API_URL = "https://jsearch.p.rapidapi.com/search"


def generate_search_query_with_retry(resume_data: dict, max_retries: int = 3) -> str:
    
    for attempt in range(max_retries):
        try:
            print(f"Attempting to generate search query (attempt {attempt + 1}/{max_retries})...")
            query = generate_search_query(resume_data)
            
            if query:
                print(f"Successfully generated search query on attempt {attempt + 1}: {query}")
                return query
            else:
                print(f"Query generation returned None on attempt {attempt + 1}")
                
        except Exception as e:
            print(f"Query generation failed on attempt {attempt + 1}: {e}")
        
        if attempt < max_retries - 1:
            wait_time = 2 ** attempt
            print(f"Waiting {wait_time} seconds before retry...")
            time.sleep(wait_time)
    
    print(f"Failed to generate search query after {max_retries} attempts. Giving up.")
    return ""


def generate_search_query(resume_data: dict) -> str:
    
    experience = resume_data.get("experience", "No experience listed.")
    skills = resume_data.get("skills", "No skills listed.")
    projects = resume_data.get("projects", "No projects listed.")

    prompt = f"""
    You are an expert technical recruiter creating a job search query.
    Based on the following resume sections, generate a concise and effective job search query string.

    Instructions:
    1. Identify the primary job title from the "Experience" section.
    2. Extract the 3-4 most important and specific technologies from the "Skills" and "Projects" sections.
    3. Combine them into a single search string, no more than 7 words.

    Resume Data:
    ---
    [EXPERIENCE]
    {experience}
    ---
    [SKILLS]
    {skills}
    ---
    [PROJECTS]
    {projects}
    ---

    Job Search Query:
    """

    try:
        payload = {
            "model": OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False
        }
        
        print(f"Generating search query via local LLM (Model: {OLLAMA_MODEL})...")
        with httpx.Client() as client:
            response = client.post(OLLAMA_URL, json=payload, timeout=60.0)
            response.raise_for_status()

        response_json = response.json()
        query = response_json.get("response", "").strip()
        
        if not query:
            raise ValueError("LLM returned an empty response.")

        print(f"Generated search query via local LLM: {query}")
        return query
        
    except httpx.ConnectError as e:
        print(f"ERROR: Connection to Ollama server at {OLLAMA_URL} failed. Is Ollama running?")
        print(f"Details: {e}")
    except httpx.HTTPStatusError as e:
        print(f"ERROR: Received bad status code from Ollama: {e.response.status_code}")
        print(f"Response: {e.response.text}")
    except Exception as e:
        print(f"ERROR: An unexpected error occurred while generating query with local LLM: {e}")

    return ""


def search_and_save_jobs(resume_id: int, resume_data: dict):
    """
    The main background task function: generates a query with retry logic, fetches jobs, and saves them.
    """
    
    db = SessionLocal()
    try:
        
        query = generate_search_query_with_retry(resume_data, max_retries=3)
        print("i am here")
        if not query:
            print(f"ERROR: Could not generate search query for resume_id={resume_id} after 3 attempts. Please try again later.")
            return
            
        jsearch_api_key = os.getenv("JSEARCH_API_KEY")
        if not jsearch_api_key:
            print("ERROR: JSEARCH_API_KEY environment variable not set. Skipping job search.")
            return

        headers = {
            "X-RapidAPI-Key": jsearch_api_key,
            "X-RapidAPI-Host": "jsearch.p.rapidapi.com"
        }
        params = {"query": query, "num_pages": "1"}


        print(f"Fetching jobs for resume_id={resume_id} with query: {query}...")
        with httpx.Client() as client:
            response = client.get(JSEARCH_API_URL, headers=headers, params=params, timeout=30.0)
            response.raise_for_status()
        
        api_jobs = response.json().get("data", [])
        print(f"Found {len(api_jobs)} jobs from API for resume_id={resume_id}.")

        
        resume = db.query(models.Resume).filter(models.Resume.resume_id == resume_id).first()
        if not resume:
            print(f"ERROR: Resume with id {resume_id} not found in background task.")
            return

        for job_data in api_jobs:
            
            job_link = job_data.get("job_apply_link")
            if not job_link:
                continue

            existing_job = db.query(models.Job).filter(models.Job.job_apply_link == job_link).first()
            
            job_to_link = existing_job
            if not existing_job:
                
                new_job = models.Job(
                    job_title=job_data.get("job_title"),
                    employer_name=job_data.get("employer_name"),
                    employer_website=job_data.get("employer_website"),
                    job_employment_type=job_data.get("job_employment_type"),
                    job_publisher=job_data.get("job_publisher"),
                    job_apply_link=job_link,
                    job_description=job_data.get("job_description"),
                    job_location=job_data.get("job_city")
                )
                db.add(new_job)
                db.flush()
                job_to_link = new_job
            

            if job_to_link and job_to_link not in resume.jobs:
                resume.jobs.append(job_to_link)

        db.commit()
        print(f"Successfully processed and saved jobs for resume_id={resume_id}.")

    except httpx.HTTPStatusError as e:
        print(f"HTTP ERROR: Could not fetch jobs from JSearch API: {e.response.status_code} - {e.response.text}")
    except Exception as e:
        print(f"CRITICAL ERROR: An unexpected error occurred in the background task for resume_id={resume_id}: {e}")
        db.rollback()
    finally:
        db.close()


