@echo off
echo ======================================
echo Starting AstraFin Application
echo ======================================
echo.

REM Use smart launcher with dependency checking
python launcher.py

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo ======================================
    echo Application failed to start
    echo ======================================
    echo.
    echo Try running install_dependencies.bat first
    echo.
)

pause
