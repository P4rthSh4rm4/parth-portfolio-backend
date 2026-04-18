from fastapi import FastAPI, HTTPException, Body
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
import httpx
from database import contact_collection

app = FastAPI(title="Parth Sharma Portfolio API", description="Backend for the Interactive Audio-Visual Portfolio")

# Enable CORS for the frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, restrict to actual domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ContactModel(BaseModel):
    name: str = Field(...)
    email: str = Field(...)
    message: str = Field(...)

@app.get("/")
async def root():
    return {"message": "Welcome to Parth Sharma's API"}

@app.get("/api/github")
async def get_github_stats():
    # Mocking actual Github response or using public GitHub API (not authenticated)
    return {
        "username": "parthsharma",
        "total_stars": 125,
        "contributions_last_year": 948,
        "top_languages": ["Python", "JavaScript", "TypeScript", "C++"]
    }

@app.get("/api/projects")
async def get_projects():
    return [
        {
            "id": 1,
            "title": "AyuVedBot",
            "album_theme": {"primary": "#fb923c", "secondary": "#f97316", "accent": "#fdba74", "bg": "#431407"},
            "cs_details": "Trained Model on Ayurveda to help with gut health. 2026",
            "description": "Ayurveda Model."
        },
        {
            "id": 2,
            "title": "AgriBot",
            "album_theme": {"primary": "#a3e635", "secondary": "#84cc16", "accent": "#d9f99d", "bg": "#1a2e05"},
            "cs_details": "Trained Model on Agriculture for Crop Health. 2025",
            "description": "Agriculture Model."
        },
        {
            "id": 3,
            "title": "B R TechGeeks",
            "album_theme": {"primary": "#38bdf8", "secondary": "#0ea5e9", "accent": "#7dd3fc", "bg": "#082f49"},
            "cs_details": "Developed the backend of the Website and designed the UI.",
            "description": "Full-Stack Development."
        },
        {
            "id": 4,
            "title": "Mentor Tutor Web",
            "album_theme": {"primary": "#c084fc", "secondary": "#a855f7", "accent": "#d8b4fe", "bg": "#3b0764"},
            "cs_details": "Developer (2026). Platform bridging mentors and tutors.",
            "description": "Web Development."
        },
        {
            "id": 5,
            "title": "Menstruly",
            "album_theme": {"primary": "#f43f5e", "secondary": "#e11d48", "accent": "#fda4af", "bg": "#4c0519"},
            "cs_details": "UI for sensitive data, collaboration split, impactful design.",
            "description": "Menstruation/PCOS collabs."
        },
        {
            "id": 6,
            "title": "College Management System",
            "album_theme": {"primary": "#94a3b8", "secondary": "#64748b", "accent": "#cbd5e1", "bg": "#0f172a"},
            "cs_details": "Large dataset handling, role-based access.",
            "description": "College Management System."
        }
    ]

@app.post("/api/contact")
async def contact_form(contact: ContactModel):
    await contact_collection.insert_one(contact.model_dump())
    return {"status": "success", "message": f"Message received from {contact.name}. We will get back to you soon!"}
