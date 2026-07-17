@echo off
echo Installing Python packages...
pip install -r requirements.txt

echo.
echo Checking for ffmpeg...
where ffmpeg >nul 2>&1
if %errorlevel% neq 0 (
    echo ffmpeg not found in PATH
    echo Please install ffmpeg:
    echo   winget install ffmpeg
    echo   OR download from https://ffmpeg.org/download.html
    echo.
    pause
    exit /b 1
) else (
    echo ffmpeg found!
)

echo.
echo Setup complete!
echo.
echo Usage:
echo   python youtube_ascii.py "https://youtube.com/watch?v=..." [width] [fps]
echo.
echo Example:
echo   python youtube_ascii.py "https://youtube.com/watch?v=dQw4w9WgXcQ" 120 30
echo.
pause