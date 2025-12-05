@echo off
setlocal

echo ==========================================
echo      Time Tracker Setup and Run
echo ==========================================

REM Check for Python dependencies
if exist ".python_setup_done" (
    echo [INFO] Python dependencies marker found. Skipping installation.
) else (
    echo [INFO] Installing Python dependencies...
    pip install -r requirements.txt
    if %errorlevel% neq 0 (
        echo [ERROR] Failed to install Python dependencies.
        pause
        exit /b %errorlevel%
    )
    echo. > .python_setup_done
    echo [SUCCESS] Python dependencies installed.
)

REM Check for Node dependencies
if exist "ui\node_modules" (
    echo [INFO] Node modules found. Skipping npm install.
) else (
    echo [INFO] Installing Node dependencies...
    cd ui
    call npm install
    if %errorlevel% neq 0 (
        echo [ERROR] Failed to install Node dependencies.
        cd ..
        pause
        exit /b %errorlevel%
    )
    cd ..
    echo [SUCCESS] Node dependencies installed.
)

REM Check if UI is built
if exist "ui\dist\index.html" (
    echo [INFO] UI build found. Skipping build.
) else (
    echo [INFO] Building UI...
    cd ui
    call npm run build
    if %errorlevel% neq 0 (
        echo [ERROR] Failed to build UI.
        cd ..
        pause
        exit /b %errorlevel%
    )
    cd ..
    echo [SUCCESS] UI built.
)

echo.
echo [INFO] Cleaning up existing instances...
taskkill /F /IM python.exe >nul 2>&1
taskkill /F /IM pythonw.exe >nul 2>&1
taskkill /F /IM node.exe >nul 2>&1

echo.
echo [INFO] Starting Application in Background...

REM Launch pythonw using python to ensure correct path and detached process
python -c "import sys, subprocess; pythonw = sys.executable.replace('python.exe', 'pythonw.exe'); subprocess.Popen([pythonw, 'main.py'], creationflags=0x00000008)"

echo [SUCCESS] Application started. You can close this window.
pause
