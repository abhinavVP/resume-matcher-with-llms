SECTION_HEADINGS = {
    "personal_info": [
        "personal information", "personal info", "contact", "contact information",
        "contact details", "bio", "about me", "profile", "summary", "objective",
        "career objective", "career summary", "professional summary"
    ],
    "education": [
        "education", "educational background", "academic background", "academic qualifications",
        "academic history", "qualifications", "academics", "scholastics",
        "educational details", "academic profile", "education and training",
        "educational qualifications", "educational summary"
    ],
    "experience": [
        "experience", "work experience", "employment history", "employment",
        "professional experience", "career history", "work history",
        "professional background", "career experience", "job history",
        "work profile", "career profile"
    ],
    "skills": [
        "skills", "technical skills", "professional skills", "key skills",
        "core competencies", "competencies", "strengths", "areas of expertise",
        "expertise", "abilities", "skill set", "technologies"
    ],
    "projects": [
        "projects", "academic projects", "personal projects", "major projects",
        "minor projects", "notable projects", "key projects", "research projects",
        "capstone project", "capstone projects", "project work", "project experience"
    ],
    "certifications": [
        "certifications", "certification", "licenses", "courses", "training",
        "trainings", "online courses", "professional courses", "professional certifications",
        "credentials", "specializations"
    ],
    "internships": [
        "internship", "internships", "internship experience", "internship experiences",
        "internship & training", "training & internship", "training", "trainings",
        "industrial training", "vocational training", "summer internship",
        "summer internships", "summer training", "winter internship", "winter training",
        "internship roles", "internship projects", "practical training",
        "in-plant training", "cooperative education", "co-op experience",
        "cooperative training", "student training", "internship programs"
    ],
    "achievements": [
        "achievements", "accomplishments", "awards", "honors", "honours",
        "recognition", "scholarships", "distinctions"
    ],
    "publications": [
        "publications", "papers", "research", "research publications",
        "articles", "journals", "conference papers", "books"
    ],
    "extracurricular": [
        "extracurricular", "extracurricular activities", "extra-curricular",
        "activities", "other activities", "hobbies", "interests",
        "volunteering", "volunteer experience", "community service",
        "co-curricular", "co-curricular activities", "leadership activities"
    ],
    "languages": [
        "languages", "language proficiency", "known languages",
        "spoken languages", "linguistic skills"
    ],
    "references": [
        "references", "referees", "recommendations", "recommendation"
    ]
}

HEADING_MAP = {}
for section, synonyms in SECTION_HEADINGS.items():
    for synonym in synonyms:
        HEADING_MAP[synonym] = section
