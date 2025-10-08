@echo off
chcp 65001 >nul
echo ========================================
echo   PDF zu Excel Extraktor
echo   Starte Anwendung...
echo ========================================
echo.

REM Prüfe ob Python installiert ist
python --version >nul 2>&1
if errorlevel 1 (
    echo FEHLER: Python ist nicht installiert!
    echo.
    echo Bitte installieren Sie Python von https://www.python.org/
    echo Stellen Sie sicher, dass "Add Python to PATH" aktiviert ist.
    echo.
    pause
    exit /b 1
)

echo [1/4] Python gefunden
python --version

REM Prüfe ob venv existiert
if not exist "venv" (
    echo.
    echo [2/4] Erstelle virtuelle Umgebung...
    python -m venv venv
    if errorlevel 1 (
        echo FEHLER: Konnte virtuelle Umgebung nicht erstellen!
        pause
        exit /b 1
    )
    echo Virtuelle Umgebung erstellt.
) else (
    echo.
    echo [2/4] Virtuelle Umgebung bereits vorhanden
)

REM Aktiviere venv
echo.
echo [3/4] Aktiviere virtuelle Umgebung...
call venv\Scripts\activate.bat

REM Installiere/Aktualisiere Abhängigkeiten
echo.
echo [4/4] Installiere Abhängigkeiten...
pip install --upgrade pip >nul 2>&1
pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo WARNUNG: Einige Pakete konnten nicht installiert werden.
    echo Versuche Installation einzeln...
    pip install PyMuPDF
    pip install openai
    pip install pandas
    pip install openpyxl
)

echo.
echo ========================================
echo   Alle Abhängigkeiten installiert!
echo   Starte Anwendung...
echo ========================================
echo.

REM Starte die Anwendung (Enhanced Version mit mehr Funktionen)
python app_enhanced.py

REM Wenn die App geschlossen wird
echo.
echo ========================================
echo   Anwendung beendet
echo ========================================
pause