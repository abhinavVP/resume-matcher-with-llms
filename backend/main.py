from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.routes import resume, auth, jobs
from dotenv import load_dotenv




load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["*"]
)
app.include_router(resume.router, prefix="/resume")
app.include_router(auth.router, prefix="/auth")
app.include_router(jobs.router, prefix="/jobs")



@app.get("/")
async def root():
    return {"message": "Hello World"}
