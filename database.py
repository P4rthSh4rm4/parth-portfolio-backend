import os
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv

load_dotenv()

MONGO_DETAILS = os.getenv("MONGO_URI", "mongodb+srv://parthsharmaclg_db_user:wmFZCVrkEk1xa3dJ@cluster0.ll9nfdf.mongodb.net/portfolio?retryWrites=true&w=majority")
client = AsyncIOMotorClient(MONGO_DETAILS)
database = client.portfolio

# Collections
projects_collection = database.get_collection("projects")
contact_collection = database.get_collection("contacts")

# Helper methods to format data
def project_helper(project) -> dict:
    return {
        "id": str(project["_id"]),
        "title": project["title"],
        "description": project["description"],
        "cover_theme": project["cover_theme"],
        "cs_details": project["cs_details"],
        "song": project["song"],
        "album_theme": project["album_theme"],
        "github_url": project.get("github_url"),
        "live_url": project.get("live_url"),
    }
