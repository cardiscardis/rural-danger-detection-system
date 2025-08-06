@echo off
echo ========================================
echo  RDDS Lite Demo - Rural Danger Detection
echo ========================================
echo.
echo Creating virtual environment...
python -m venv venv
echo.
echo Activating virtual environment...
call venv\Scripts\activate.bat
echo.
echo Installing dependencies...
pip install -r requirements.txt
echo.
echo Starting the demo server...
echo Open your browser to: http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo.
python app.py
echo.
echo Deactivating virtual environment...
deactivate
pause