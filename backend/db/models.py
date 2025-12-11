from sqlalchemy import Column, ForeignKey, Table, Integer, String
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import declarative_base, relationship, Mapped, mapped_column

Base = declarative_base()

resume_jobs = Table(
    "resume_jobs",
    Base.metadata,
    Column("resume_id", Integer, ForeignKey("resumes.resume_id"), primary_key=True),
    Column("job_id", Integer, ForeignKey("jobs.job_id"), primary_key=True)
)


class User(Base):
    __tablename__ = "users"

    user_id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    username: Mapped[str] = mapped_column(String, nullable=False)
    password: Mapped[str] = mapped_column(String, nullable=False)
    resume = relationship("Resume", back_populates="user", uselist=False)

class Resume(Base):
    __tablename__ = "resumes"

    resume_id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    uploaded_file_name: Mapped[str] = mapped_column(String, nullable=False)
    parsed_data: Mapped[dict] = mapped_column(JSONB)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey('users.user_id'))
    user = relationship("User", back_populates="resume", uselist=False)
    jobs = relationship("Job", back_populates="resumes", secondary=resume_jobs)


class Job(Base):
    __tablename__ = "jobs"

    job_id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    job_title: Mapped[str] = mapped_column(String, nullable=False)
    employer_name: Mapped[str] = mapped_column(String, nullable=False)
    employer_website: Mapped[str] = mapped_column(String, nullable=False)
    job_employment_type: Mapped[str] = mapped_column(String, nullable=False)
    job_publisher: Mapped[str | None] = mapped_column(String, nullable=True)
    job_apply_link: Mapped[str | None] = mapped_column(String, nullable=True)
    job_description: Mapped[str | None] = mapped_column(String, nullable=True)
    job_location: Mapped[str | None] = mapped_column(String, nullable=True)
    resumes = relationship("Resume", back_populates="jobs", secondary=resume_jobs)