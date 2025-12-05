import sys
import os

# Redirect stdout and stderr to a file for debugging and to prevent crashes in pythonw
sys.stdout = open(os.path.join(os.path.dirname(__file__), 'app.log'), 'a')
sys.stderr = sys.stdout

import pystray
from PIL import Image, ImageDraw
from tracker.activity_classifier import ActivityClassifier
from server import start_server
import threading
import webbrowser
import subprocess

# Create a simple icon
def create_image():
    width = 64
    height = 64
    color1 = "black"
    color2 = "white"
    image = Image.new('RGB', (width, height), color1)
    dc = ImageDraw.Draw(image)
    dc.rectangle((width // 2, 0, width, height // 2), fill=color2)
    dc.rectangle((0, height // 2, width // 2, height), fill=color2)
    return image

classifier = ActivityClassifier()

def on_open_dashboard(icon, item):
    webbrowser.open("http://localhost:18000")

def on_quit(icon, item):
    icon.stop()
    classifier.stop()
    # We should also stop the server and UI process if we were managing them strictly
    # But for now, we'll just exit
    os._exit(0)

def main():
    # Start the tracker
    classifier.start()

    # Start API Server in a separate thread
    api_thread = threading.Thread(target=start_server)
    api_thread.daemon = True
    api_thread.start()

    # Start UI (Vite Dev Server) - In production we would serve built files
    # For this dev setup, we'll assume the user runs `npm run dev` separately or we start it here
    # Let's try to start it here for convenience
    # Start UI (Vite Dev Server) - In production we would serve built files
    # For this dev setup, we'll assume the user runs `npm run dev` separately or we start it here
    # Let's try to start it here for convenience
    # ui_process = subprocess.Popen(["npm", "run", "dev"], cwd="ui", shell=True, creationflags=subprocess.CREATE_NO_WINDOW)

    # System Tray Setup
    icon = pystray.Icon("TimeTracker", create_image(), "Time Tracker", menu=pystray.Menu(
        pystray.MenuItem("Open Dashboard", on_open_dashboard),
        pystray.MenuItem("Quit", on_quit)
    ))

    icon.run()

if __name__ == "__main__":
    main()
