# Time Tracker

A smart desktop application that tracks your daily activity, distinguishing between Active work, Passive meetings, and Idle time. It includes a System Tray icon and a local Web Dashboard for visualization.

## Features

- **Smart Tracking**: Automatically detects if you are active (mouse/keyboard), in a meeting (Zoom, Teams, etc.), or idle.
- **Privacy First**: All data is stored locally in a SQLite database (`activity.db`).
- **Web Dashboard**: View your daily timeline and activity statistics.
- **Date Navigation**: Review activity from previous days.

## Prerequisites

- **Python 3.7+**
- **Node.js 20.8.0** (or compatible version for Vite 5)

## Setup

1.  **Clone the repository**:
    ```bash
    git clone <repository-url>
    cd time-tracker
    ```

2.  **Backend Setup**:
    Install the required Python dependencies.
    ```bash
    pip install -r requirements.txt
    ```
    *Note: If you encounter permission issues, use `pip install --user -r requirements.txt`.*

3.  **Frontend Setup**:
    Navigate to the `ui` directory and install Node dependencies.
    ```bash
    cd ui
    npm install
    ```

## Running the Application

### Option 1: Easy Start (Recommended)
Simply double-click `run.bat`. This script will:
1.  Install Python requirements (if not already installed).
2.  Install Node.js dependencies (if not already installed).
3.  Start the application.

### Option 2: Manual Start
1.  **Start the Application**:
    From the root directory (`time-tracker`), run:
    ```bash
    python main.py
    ```

    This command will:
    - Start the background tracking service.
    - Start the API server.
    - Launch the Web Dashboard (via `npm run dev`).
    - Show a **Time Tracker** icon in your system tray.

2.  **Access the Dashboard**:
    The dashboard should open automatically in your browser at `http://localhost:5173`.
    You can also right-click the system tray icon and select **Open Dashboard**.

## Troubleshooting

-   **"localhost refused to connect"**: Ensure that `main.py` is running. If `npm run dev` fails, check your Node.js version. This project is configured for Node 20.8.0.
-   **Multiple Python Processes**: If the app doesn't seem to update or behaves erratically, check your Task Manager for multiple `python.exe` processes and end them before restarting.

## Project Structure

-   `main.py`: Entry point. Manages the system tray, tracker, and API.
-   `tracker/`: Core logic for input monitoring and activity classification.
-   `server.py`: FastAPI backend for the dashboard.
-   `ui/`: React + Vite frontend.
