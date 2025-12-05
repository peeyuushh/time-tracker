from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import os

Base = declarative_base()

class ActivityLog(Base):
    __tablename__ = 'activity_log'

    id = Column(Integer, primary_key=True)
    timestamp = Column(DateTime, default=datetime.now)
    state = Column(String)  # Active, Passive, Idle
    app_name = Column(String)
    window_title = Column(String)
    input_count = Column(Integer)
    duration_seconds = Column(Float) # Duration of this specific state block

class Storage:
    def __init__(self, db_path='activity.db'):
        self.engine = create_engine(f'sqlite:///{db_path}')
        Base.metadata.create_all(self.engine)
        self.Session = sessionmaker(bind=self.engine)

    def log_activity(self, state, app_name, window_title, input_count, duration):
        session = self.Session()
        log = ActivityLog(
            timestamp=datetime.now(),
            state=state,
            app_name=app_name,
            window_title=window_title,
            input_count=input_count,
            duration_seconds=duration
        )
        session.add(log)
        session.commit()
        session.close()

    def get_daily_stats(self, date):
        # Placeholder for stats query
        pass
