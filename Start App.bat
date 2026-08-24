@echo off
setlocal EnableDelayedExpansion
title AI Chat - Startup
color 0A

echo ==============================================================
echo   AI Chat - Windows Startup Script (Was made by Oleh Datsyk)
echo ==============================================================
echo.

REM ------------------------------------------------------------------
REM 1. Move to the folder this script lives in, so it works no matter
REM    where the project folder is located on your computer.
REM ------------------------------------------------------------------
cd /d "%~dp0"
echo [INFO] Working directory: %cd%
echo.

REM ------------------------------------------------------------------
REM 2. Verify Python is installed and reachable.
REM ------------------------------------------------------------------
echo [1/6] Checking for Python...
where python >nul 2>nul
if errorlevel 1 (
    echo.
    echo [ERROR] Python was not found on your system, or it is not on your PATH.
    echo.
    echo   1. Download Python from https://www.python.org/downloads/
    echo   2. During installation, check the box "Add python.exe to PATH"
    echo   3. Restart this script after installing.
    echo.
    goto :fail
)
for /f "tokens=2 delims= " %%v in ('python --version 2^>^&1') do set PY_VERSION=%%v
echo [OK] Found Python %PY_VERSION%
echo.

REM ------------------------------------------------------------------
REM 3. Create the virtual environment if it doesn't already exist.
REM ------------------------------------------------------------------
echo [2/6] Checking virtual environment...
if not exist "venv\Scripts\activate.bat" (
    echo [INFO] No virtual environment found. Creating one now, this may take a moment...
    python -m venv venv
    if errorlevel 1 (
        echo [ERROR] Failed to create the virtual environment.
        goto :fail
    )
    echo [OK] Virtual environment created.
) else (
    echo [OK] Virtual environment already exists.
)
echo.

REM ------------------------------------------------------------------
REM 4. Activate the virtual environment.
REM ------------------------------------------------------------------
echo [3/6] Activating virtual environment...
call "venv\Scripts\activate.bat"
if errorlevel 1 (
    echo [ERROR] Failed to activate the virtual environment.
    goto :fail
)
echo [OK] Virtual environment active.
echo.

REM ------------------------------------------------------------------
REM 5. Install / update dependencies.
REM ------------------------------------------------------------------
echo [4/6] Installing dependencies from requirements.txt...
python -m pip install --upgrade pip >nul 2>nul
pip install -r requirements.txt
if errorlevel 1 (
    echo [ERROR] Failed to install one or more dependencies. Check your internet connection.
    goto :fail
)
echo [OK] Dependencies are installed and up to date.
echo.

REM ------------------------------------------------------------------
REM 6. Verify the .env file exists; offer to create it if missing.
REM ------------------------------------------------------------------
echo [5/6] Checking for .env configuration file...
if not exist ".env" (
    if exist ".env.example" (
        echo [INFO] No .env file found. Creating one from .env.example...
        copy /y ".env.example" ".env" >nul
        echo.
        echo [ACTION REQUIRED] A new .env file was created for you.
        echo   Open it in a text editor or VS Code and set your real
        echo   OPENAI_API_KEY value before continuing.
        echo   (See INSTRUCTION.md, Step 10-11, if you don't have a key yet.)
        echo.
        pause
    ) else (
        echo [ERROR] No .env or .env.example file found. Cannot continue.
        goto :fail
    )
) else (
    echo [OK] .env file found.
)
echo.

REM Basic sanity check that OPENAI_API_KEY looks like it was set.
findstr /C:"OPENAI_API_KEY=" ".env" >nul
if errorlevel 1 (
    echo [WARNING] Could not find OPENAI_API_KEY in your .env file.
    echo   The app will show an error until this is set. See INSTRUCTION.md.
    echo.
)

REM ------------------------------------------------------------------
REM 7. Launch the application.
REM ------------------------------------------------------------------
echo [6/6] Starting AI Chat...
echo.
echo ============================================
echo   The app will open at: http://127.0.0.1:8000
echo   Press CTRL+C in this window to stop it.
echo ============================================
echo.

python app.py

REM If app.py exits (normally via Ctrl+C, or due to an error), pause so
REM the window doesn't vanish before the user can read any error output.
echo.
echo ============================================
echo   AI Chat has stopped.
echo ============================================
pause
exit /b 0

:fail
echo.
echo ============================================
echo   Setup did not complete successfully.
echo   Review the messages above, fix the issue,
echo   then double-click this file again.
echo ============================================
pause
exit /b 1
