from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# In-memory database to store counts for the day
stats = {
    "underweight": 0,
    "normal": 0,
    "overweight": 0,
    "obese": 0,
    "total": 0
}

# Define what data the server expects to receive
class ParticipantData(BaseModel):
    name: str
    weight: float
    height: float  # accepts cm or meters

@app.get("/")
def home():
    return {"message": "Welcome to the Wellness Camp API Server! Send a POST request to /screen to process data."}

@app.post("/screen")
def screen_participant(data: ParticipantData):
    # Normalize height to meters
    height_m = data.height / 100.0 if data.height > 3.0 else data.height
    
    # Error checking
    if height_m <= 0 or data.weight <= 0:
        return {"error": "Height and weight must be greater than zero."}
    
    # Calculate BMI
    bmi = round(data.weight / (height_m ** 2), 1)
    
    # Categorize Health Band
    if bmi < 18.5:
        band = "Underweight"
        stats["underweight"] += 1
    elif 18.5 <= bmi <= 24.9:
        band = "Normal Weight"
        stats["normal"] += 1
    elif 25.0 <= bmi <= 29.9:
        band = "Overweight"
        stats["overweight"] += 1
    else:
        band = "Obese"
        stats["obese"] += 1
        
    stats["total"] += 1
    
    return {
        "name": data.name,
        "bmi": bmi,
        "health_band": band,
        "routing": f"Route to {band} Counselor Desk"
    }

@app.get("/summary")
def get_summary():
    return {"day_summary": stats}