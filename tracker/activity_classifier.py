import time
import threading
from .input_monitor import InputMonitor
from .window_monitor import WindowMonitor
from .storage import Storage

class ActivityClassifier:
    def __init__(self):
        self.input_monitor = InputMonitor()
        self.window_monitor = WindowMonitor()
        self.storage = Storage()
        self._running = False
        self._thread = None
        
        # Configuration
        self.idle_threshold_seconds = 60 # 1 minute without input = Idle
        self.meeting_keywords = ["Zoom", "Teams", "Meet", "Webex", "Chime"]
        self.poll_interval = 5 # Check every 5 seconds

    def start(self):
        self.input_monitor.start()
        self._running = True
        self._thread = threading.Thread(target=self._loop)
        self._thread.daemon = True
        self._thread.start()

    def stop(self):
        self._running = False
        self.input_monitor.stop()
        if self._thread:
            self._thread.join()

    def _loop(self):
        last_check_time = time.time()
        
        while self._running:
            current_time = time.time()
            elapsed = current_time - last_check_time
            
            if elapsed >= self.poll_interval:
                self._process_interval(elapsed)
                last_check_time = current_time
            
            time.sleep(1)

    def _process_interval(self, duration):
        idle_time = self.input_monitor.get_idle_time()
        input_count = self.input_monitor.get_and_reset_input_count()
        app_name, window_title = self.window_monitor.get_active_window_info()
        
        state = "Active"
        
        if idle_time > self.idle_threshold_seconds:
            # It's either Idle or Passive (Meeting/Watching)
            is_meeting = False
            if window_title:
                for keyword in self.meeting_keywords:
                    if keyword.lower() in window_title.lower():
                        is_meeting = True
                        break
            
            if is_meeting:
                state = "Passive"
            else:
                state = "Idle"
        
        # Log to database
        # Note: In a real app, we might want to aggregate consecutive same-state entries
        # to avoid spamming the DB. For now, we log every interval.
        self.storage.log_activity(state, app_name, window_title, input_count, duration)
        # print(f"State: {state}, App: {app_name}, Title: {window_title}, Inputs: {input_count}")

