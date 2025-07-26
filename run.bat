@echo off
echo Speech-to-Text Transcription Tool
echo ================================
echo.

echo Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.7+ and add it to your PATH
    pause
    exit /b 1
)

echo Python found!
echo.

echo Installing required packages...
pip install -r requirements.txt
if errorlevel 1 (
    echo Error installing packages
    pause
    exit /b 1
)

echo.
echo Installation complete!
echo.

echo Choose an option:
echo 1. Run GUI Application
echo 2. Run Command Line Version
echo 3. Run Demo
echo 4. Transcribe Audio File
echo 5. Exit
echo.

set /p choice=Enter your choice (1-5): 

if "%choice%"=="1" (
    echo Starting GUI application...
    python speech_to_text_gui.py
) else if "%choice%"=="2" (
    echo Starting command line version...
    python speech_to_text.py
) else if "%choice%"=="3" (
    echo Running demo...
    python demo.py
) else if "%choice%"=="4" (
    echo Starting audio file transcriber...
    python audio_file_transcriber.py
) else if "%choice%"=="5" (
    echo Goodbye!
    exit /b 0
) else (
    echo Invalid choice
)

pause
