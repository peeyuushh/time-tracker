import win32gui
import win32process
import psutil

class WindowMonitor:
    def get_active_window_info(self):
        try:
            hwnd = win32gui.GetForegroundWindow()
            if not hwnd:
                return None, None

            window_title = win32gui.GetWindowText(hwnd)
            
            _, pid = win32process.GetWindowThreadProcessId(hwnd)
            try:
                process = psutil.Process(pid)
                app_name = process.name()
            except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                app_name = "Unknown"

            return app_name, window_title
        except Exception as e:
            print(f"Error getting active window: {e}")
            return None, None
