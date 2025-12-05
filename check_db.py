from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from tracker.storage import ActivityLog
import time

engine = create_engine('sqlite:///activity.db')
Session = sessionmaker(bind=engine)
session = Session()

print("Checking for logs...")
logs = session.query(ActivityLog).order_by(ActivityLog.timestamp.desc()).limit(5).all()

if not logs:
    print("No logs found yet.")
else:
    for log in logs:
        print(f"Time: {log.timestamp}, State: {log.state}, App: {log.app_name}, Input: {log.input_count}")

session.close()
