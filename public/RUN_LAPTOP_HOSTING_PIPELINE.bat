@echo off
setlocal EnableExtensions EnableDelayedExpansion

REM ============================================================================
REM Laptop Mastery, CMD, PowerShell & Web Hosting Pipeline Launcher (ASCII Safe)
REM Target Directory: D:\laptop_hosting_project
REM ============================================================================

chcp 65001 >nul 2>&1
set "PYTHONIOENCODING=utf-8"
set "PYTHONUTF8=1"

title Laptop Mastery, CMD, PowerShell and Online Web Hosting Pipeline
color 0A

echo ============================================================================
echo    Laptop Mastery, CMD (cd), PowerShell ^& Online Web Hosting Pipeline
echo    (Personal Laptop Server + Rented VPS + First-Principles Why/How Q^&A)
echo    Target Directory: D:\laptop_hosting_project
echo ============================================================================
echo.

if not exist "D:\laptop_hosting_project" (
    echo [INFO] Creating D:\laptop_hosting_project directory...
    mkdir "D:\laptop_hosting_project" >nul 2>&1
)

set "SCRIPT_NAME=laptop_admin_and_web_hosting_master_pipeline.py"
set "TARGET_SCRIPT=D:\laptop_hosting_project\%SCRIPT_NAME%"

REM ----------------------------------------------------------------------------
REM Smart Auto-Sync: Detect newest downloaded script even if named (1).py, (2).py
REM ----------------------------------------------------------------------------
set "LATEST_SOURCE="

REM 1. Check if a newer version was downloaded to %USERPROFILE%\Downloads
for /f "delims=" %%F in ('dir /b /o:-d /t:w "%USERPROFILE%\Downloads\laptop_admin_and_web_hosting_master_pipeline*.py" 2^>nul') do (
    if not defined LATEST_SOURCE set "LATEST_SOURCE=%USERPROFILE%\Downloads\%%F"
)

REM 2. Check %USERPROFILE%\Desktop
if not defined LATEST_SOURCE (
    for /f "delims=" %%F in ('dir /b /o:-d /t:w "%USERPROFILE%\Desktop\laptop_admin_and_web_hosting_master_pipeline*.py" 2^>nul') do (
        if not defined LATEST_SOURCE set "LATEST_SOURCE=%USERPROFILE%\Desktop\%%F"
    )
)

REM 3. Check current folder if run outside D:\laptop_hosting_project
if not defined LATEST_SOURCE (
    if exist "%~dp0%SCRIPT_NAME%" (
        if /I not "%~dp0"=="D:\laptop_hosting_project\" (
            set "LATEST_SOURCE=%~dp0%SCRIPT_NAME%"
        )
    )
)

if defined LATEST_SOURCE (
    echo [AUTO-UPDATE] Syncing latest downloaded script:
    echo              "!LATEST_SOURCE!"
    copy /Y "!LATEST_SOURCE!" "%TARGET_SCRIPT%" >nul 2>&1
    if exist "%TARGET_SCRIPT%" (
        echo [OK] Successfully updated %TARGET_SCRIPT%
    )
)

if not exist "%TARGET_SCRIPT%" (
    color 0C
    echo [ERROR] Could not find %SCRIPT_NAME% in D:\laptop_hosting_project, Downloads, or Desktop!
    echo Please download %SCRIPT_NAME% using the green button in your browser,
    echo or place it inside D:\laptop_hosting_project.
    pause
    exit /b 1
)

cd /d "D:\laptop_hosting_project" 2>nul

echo [1/2] Checking Python and required packages (edge-tts, yt-dlp, rich, requests)...
python -m pip install --quiet --upgrade yt-dlp edge-tts rich requests >nul 2>&1

echo [2/2] Launching %TARGET_SCRIPT% ...
echo ============================================================================
echo.

python "%TARGET_SCRIPT%" %*

echo.
echo ============================================================================
echo [DONE] Laptop Mastery ^& Web Hosting Pipeline Execution Completed.
echo ============================================================================
pause
