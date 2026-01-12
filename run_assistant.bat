@echo off
REM =====================================================
REM Voice AI Assistant Launcher
REM This script activates venv and runs the assistant
REM =====================================================

echo.
echo ============================================================
echo VOICE AI ASSISTANT - LAUNCHER
echo ============================================================
echo.

REM Check if venv exists
if not exist "venv\" (
    echo ERROR: Virtual environment not found!
    echo Please run: python -m venv venv
    echo.
    pause
    exit /b 1
)

echo Activating virtual environment...
call venv\Scripts\activate.bat

echo.
echo Starting Voice AI Assistant...
echo.
echo Press Ctrl+C to stop the assistant
echo Say "goodbye" or "exit" to quit gracefully
echo.
echo ------------------------------------------------------------
echo.

REM Run the main program
python main.py

echo.
echo ------------------------------------------------------------
echo Assistant stopped.
echo.
pause
