"""
High School Management System API

A super simple FastAPI application that allows students to view and sign up
for extracurricular activities at Mergington High School.
"""

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
import os
from pathlib import Path

app = FastAPI(title="Mergington High School API",
              description="API for viewing and signing up for extracurricular activities")

# Mount the static files directory
current_dir = Path(__file__).parent
app.mount("/static", StaticFiles(directory=os.path.join(Path(__file__).parent,
          "static")), name="static")

# In-memory activity database
activities = {
    "Chess Club": {
        "description": "Learn strategies and compete in chess tournaments",
        "schedule": "Fridays, 3:30 PM - 5:00 PM",
        "max_participants": 12,
        "participants": ["michael@mergington.edu", "daniel@mergington.edu"]
    },
    "Programming Class": {
        "description": "Learn programming fundamentals and build software projects",
        "schedule": "Tuesdays and Thursdays, 3:30 PM - 4:30 PM",
        "max_participants": 20,
        "participants": ["emma@mergington.edu", "sophia@mergington.edu"]
    },
    "Gym Class": {
        "description": "Physical education and sports activities",
        "schedule": "Mondays, Wednesdays, Fridays, 2:00 PM - 3:00 PM",
        "max_participants": 30,
        "participants": ["john@mergington.edu", "olivia@mergington.edu"]
    },
    "Soccer Team": {
        "description": "Practice soccer skills and compete against other schools",
        "schedule": "Mondays and Wednesdays, 4:00 PM - 6:00 PM",
        "max_participants": 22,
        "participants": ["liam@mergington.edu", "noah@mergington.edu"]
    },
    "Basketball Team": {
        "description": "Develop basketball skills and participate in team competitions",
        "schedule": "Tuesdays and Thursdays, 4:00 PM - 6:00 PM",
        "max_participants": 15,
        "participants": ["ava@mergington.edu", "mia@mergington.edu"]
    },
    "Volleyball Team": {
        "description": "Practice volleyball skills and compete in school matches",
        "schedule": "Mondays and Thursdays, 4:00 PM - 6:00 PM",
        "max_participants": 18,
        "participants": ["sophia.lee@mergington.edu", "ethan.kim@mergington.edu"]
    },
    "Track and Field": {
        "description": "Train for running, jumping, and throwing events",
        "schedule": "Tuesdays and Fridays, 3:30 PM - 5:00 PM",
        "max_participants": 25,
        "participants": ["maya.patel@mergington.edu", "lucas.brown@mergington.edu"]
    },
    "Drama Club": {
        "description": "Explore acting, stagecraft, and theatrical productions",
        "schedule": "Mondays and Thursdays, 3:30 PM - 5:00 PM",
        "max_participants": 20,
        "participants": ["isabella@mergington.edu", "lucas@mergington.edu"]
    },
    "Art Workshop": {
        "description": "Experiment with drawing, painting, and mixed media",
        "schedule": "Wednesdays, 3:30 PM - 5:00 PM",
        "max_participants": 18,
        "participants": ["amelia@mergington.edu", "ethan@mergington.edu"]
    },
    "Music Ensemble": {
        "description": "Develop musicianship and perform in concerts",
        "schedule": "Tuesdays and Thursdays, 3:30 PM - 5:00 PM",
        "max_participants": 24,
        "participants": ["zoe.williams@mergington.edu", "leo.jones@mergington.edu"]
    },
    "Photography Club": {
        "description": "Learn photography techniques and create visual stories",
        "schedule": "Wednesdays, 3:30 PM - 5:00 PM",
        "max_participants": 16,
        "participants": ["nora.garcia@mergington.edu", "owen.miller@mergington.edu"]
    },
    "Debate Team": {
        "description": "Practice public speaking and compete in debate tournaments",
        "schedule": "Tuesdays, 3:30 PM - 5:00 PM",
        "max_participants": 16,
        "participants": ["harper@mergington.edu", "jack@mergington.edu"]
    },
    "Science Club": {
        "description": "Conduct experiments and explore scientific discoveries",
        "schedule": "Fridays, 3:30 PM - 5:00 PM",
        "max_participants": 20,
        "participants": ["charlotte@mergington.edu", "henry@mergington.edu"]
    },
    "Math Olympiad": {
        "description": "Solve challenging problems and prepare for math competitions",
        "schedule": "Mondays, 3:30 PM - 5:00 PM",
        "max_participants": 20,
        "participants": ["lily.anderson@mergington.edu", "caleb.thomas@mergington.edu"]
    },
    "Robotics Club": {
        "description": "Design, build, and program robots for competitions",
        "schedule": "Thursdays, 3:30 PM - 5:30 PM",
        "max_participants": 18,
        "participants": ["ava.rodriguez@mergington.edu", "noah.wilson@mergington.edu"]
    },
    "Baseball Team": {
        "description": "Practice baseball skills and compete against other schools",
        "schedule": "Mondays and Wednesdays, 4:00 PM - 6:00 PM",
        "max_participants": 20,
        "participants": ["jackson.moore@mergington.edu", "emma.taylor@mergington.edu"]
    },
    "Swimming Team": {
        "description": "Train in swimming techniques and compete at meets",
        "schedule": "Tuesdays and Thursdays, 3:30 PM - 5:00 PM",
        "max_participants": 18,
        "participants": ["mia.jackson@mergington.edu", "henry.white@mergington.edu"]
    },
    "Creative Writing Club": {
        "description": "Write fiction and poetry and share work with fellow writers",
        "schedule": "Mondays, 3:30 PM - 5:00 PM",
        "max_participants": 16,
        "participants": ["isla.harris@mergington.edu", "eli.martin@mergington.edu"]
    },
    "Ceramics Studio": {
        "description": "Explore hand-building, wheel throwing, and ceramic design",
        "schedule": "Wednesdays, 3:30 PM - 5:30 PM",
        "max_participants": 14,
        "participants": ["grace.clark@mergington.edu", "theo.lewis@mergington.edu"]
    },
    "Astronomy Club": {
        "description": "Study celestial objects and observe the night sky",
        "schedule": "Fridays, 6:00 PM - 8:00 PM",
        "max_participants": 20,
        "participants": ["ruby.walker@mergington.edu", "samuel.hall@mergington.edu"]
    },
    "Model United Nations": {
        "description": "Research global issues and practice diplomatic debate",
        "schedule": "Thursdays, 3:30 PM - 5:00 PM",
        "max_participants": 24,
        "participants": ["chloe.young@mergington.edu", "daniel.king@mergington.edu"]
    }
}


@app.get("/")
def root():
    return RedirectResponse(url="/static/index.html")


@app.get("/activities")
def get_activities():
    return activities


@app.post("/activities/{activity_name}/signup")
def signup_for_activity(activity_name: str, email: str):
    """Sign up a student for an activity"""
    # Validate activity exists
    if activity_name not in activities:
        raise HTTPException(status_code=404, detail="Activity not found")

    # Get the specific activity
    activity = activities[activity_name]

    # Add student
    activity["participants"].append(email)
    return {"message": f"Signed up {email} for {activity_name}"}


@app.delete("/activities/{activity_name}/unregister")
def unregister_from_activity(activity_name: str, email: str):
    """Unregister a student from an activity"""
    if activity_name not in activities:
        raise HTTPException(status_code=404, detail="Activity not found")

    activity = activities[activity_name]
    if email not in activity["participants"]:
        raise HTTPException(status_code=404, detail="Student is not signed up for this activity")

    activity["participants"] = [participant for participant in activity["participants"] if participant != email]
    return {"message": f"Unregistered {email} from {activity_name}"}
