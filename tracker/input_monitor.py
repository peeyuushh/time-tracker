import time
from pynput import mouse, keyboard
import threading

class InputMonitor:
    def __init__(self):
        self.last_activity_time = time.time()
        self.mouse_listener = None
        self.keyboard_listener = None
        self._running = False
        self.input_count = 0
        self._lock = threading.Lock()

    def _on_move(self, x, y):
        self._update_activity()

    def _on_click(self, x, y, button, pressed):
        self._update_activity()

    def _on_scroll(self, x, y, dx, dy):
        self._update_activity()

    def _on_press(self, key):
        self._update_activity()

    def _update_activity(self):
        with self._lock:
            self.last_activity_time = time.time()
            self.input_count += 1

    def start(self):
        if self._running:
            return
        
        self._running = True
        self.mouse_listener = mouse.Listener(
            on_move=self._on_move,
            on_click=self._on_click,
            on_scroll=self._on_scroll
        )
        self.keyboard_listener = keyboard.Listener(
            on_press=self._on_press
        )
        
        self.mouse_listener.start()
        self.keyboard_listener.start()

    def stop(self):
        if not self._running:
            return
            
        self._running = False
        if self.mouse_listener:
            self.mouse_listener.stop()
        if self.keyboard_listener:
            self.keyboard_listener.stop()

    def get_idle_time(self):
        return time.time() - self.last_activity_time

    def get_and_reset_input_count(self):
        with self._lock:
            count = self.input_count
            self.input_count = 0
            return count
