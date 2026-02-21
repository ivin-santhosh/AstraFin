@echo off
echo ======================================================================
echo   ASTRAFIN - SMART DEPENDENCY INSTALLER
echo ======================================================================
echo.
echo Detecting your Python environment...
echo.

REM Check if running in Anaconda
python -c "import sys; print('Anaconda' if 'anaconda' in sys.executable.lower() or 'conda' in sys.executable.lower() else 'Standard Python')"

echo.
echo ======================================================================
echo   INSTALLING DEPENDENCIES
echo ======================================================================
echo.

REM Run the intelligent dependency manager
python dependency_manager.py

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ======================================================================
    echo   SUCCESS! All dependencies installed.
    echo ======================================================================
    echo.
    echo You can now run AstraFin using:
    echo   - run_app.bat
    echo   - python launcher.py
    echo.
) else (
    echo.
    echo ======================================================================
    echo   INSTALLATION FAILED
    echo ======================================================================
    echo.
    echo Please check dependency_install.log for details.
    echo.
    echo Manual installation options:
    echo.
    echo For Anaconda users:
    echo   python -m pip install passlib bcrypt matplotlib numpy
    echo.
    echo For standard Python:
    echo   python -m pip install -r requirements.txt
    echo.
)

pause

