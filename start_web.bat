@echo off
echo ================================
echo  PDF zu Excel Extraktor - Web
echo ================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python ist nicht installiert!
    echo Bitte installieren Sie Python von https://www.python.org/
    pause
    exit /b 1
)

echo [1/3] Pruefe virtuelle Umgebung...
if not exist "venv\" (
    echo Erstelle virtuelle Umgebung...
    python -m venv venv
)

echo [2/3] Aktiviere virtuelle Umgebung...
call venv\Scripts\activate.bat

echo [3/3] Installiere/Aktualisiere Abhangigkeiten...
pip install -r web_requirements.txt --quiet

echo.
echo ================================
echo  Starte Web-Server...
echo ================================
echo.
echo Die Anwendung startet auf: http://localhost:5000
echo.
echo Druecken Sie Strg+C zum Beenden
echo.

python web_app.py

pause