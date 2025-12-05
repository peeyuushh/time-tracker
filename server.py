from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from tracker.storage import Storage, ActivityLog
from datetime import datetime, timedelta
from sqlalchemy import func
import uvicorn
import threading

app = FastAPI()

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

storage = Storage()

@app.get("/activity/{date_str}")
def get_activity(date_str: str):
    try:
        target_date = datetime.strptime(date_str, "%Y-%m-%d").date()
    except ValueError:
        return {"error": "Invalid date format. Use YYYY-MM-DD"}

    session = storage.Session()
    start_of_day = datetime.combine(target_date, datetime.min.time())
    end_of_day = datetime.combine(target_date, datetime.max.time())
    
    logs = session.query(ActivityLog).filter(
        ActivityLog.timestamp >= start_of_day,
        ActivityLog.timestamp <= end_of_day
    ).all()
    
    summary = {
        "Active": 0,
        "Passive": 0,
        "Idle": 0
    }
    
    timeline = []
    
    for log in logs:
        summary[log.state] = summary.get(log.state, 0) + log.duration_seconds
        timeline.append({
            "timestamp": log.timestamp,
            "state": log.state,
            "app": log.app_name,
            "title": log.window_title,
            "duration": log.duration_seconds
        })
        
    session.close()
    return {"summary": summary, "timeline": timeline}

from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

# Mount static files
app.mount("/assets", StaticFiles(directory="ui/dist/assets"), name="assets")

@app.get("/")
async def read_index():
    return FileResponse('ui/dist/index.html')

def start_server():
    # Configure logging to file
    import logging
    logging.basicConfig(filename='server.log', level=logging.INFO)
    
    config = uvicorn.Config(app, host="127.0.0.1", port=18000, log_level="info")
    server = uvicorn.Server(config)
    server.run()

if __name__ == "__main__":
    start_server()
