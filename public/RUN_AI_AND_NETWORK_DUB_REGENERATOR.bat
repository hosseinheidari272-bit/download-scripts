@echo off
setlocal EnableExtensions EnableDelayedExpansion

REM ============================================================================
REM Farsi Dub Studio Audio Regenerator Launcher (ASCII Safe Mode + Smart Auto-Sync)
REM Targets: D:\ai_project and D:\network_sec_project
REM ============================================================================

chcp 65001 >nul 2>&1
set "PYTHONIOENCODING=utf-8"
set "PYTHONUTF8=1"

title Farsi Dub Studio Audio Regenerator (AI Course + Network Course)
color 0B

echo ============================================================================
echo    Farsi Dub Studio - Master Audio Regenerator ^& Auto-Stitch Pipeline
echo    (12x High-Speed Neural TTS Download -^> 100%% Offline WSOLA Timeline Fit)
echo    [LIVE PROGRESS %% + CROSS-VERSION AUTO-RESUME ENABLED]
echo    Targets: D:\ai_project ^& D:\network_sec_project
echo ============================================================================
echo.

set "SCRIPT_NAME=ai_and_network_dub_regenerator.py"
set "TARGET_DIR=D:\ai_project"
if not exist "D:\ai_project" (
    if exist "D:\network_sec_project" (
        set "TARGET_DIR=D:\network_sec_project"
    ) else (
        mkdir "D:\ai_project" >nul 2>&1
    )
)
set "TARGET_SCRIPT=%TARGET_DIR%\%SCRIPT_NAME%"

REM ----------------------------------------------------------------------------
REM Smart Auto-Sync: Detect newest downloaded script even if named (1).py, (2).py
REM ----------------------------------------------------------------------------
set "LATEST_SOURCE="

REM 1. Check if a newer version was downloaded to %USERPROFILE%\Downloads
for /f "delims=" %%F in ('dir /b /o:-d /t:w "%USERPROFILE%\Downloads\ai_and_network_dub_regenerator*.py" 2^>nul') do (
    if not defined LATEST_SOURCE set "LATEST_SOURCE=%USERPROFILE%\Downloads\%%F"
)

REM 2. Check %USERPROFILE%\Desktop
if not defined LATEST_SOURCE (
    for /f "delims=" %%F in ('dir /b /o:-d /t:w "%USERPROFILE%\Desktop\ai_and_network_dub_regenerator*.py" 2^>nul') do (
        if not defined LATEST_SOURCE set "LATEST_SOURCE=%USERPROFILE%\Desktop\%%F"
    )
)

REM 3. Check current folder if run outside target directory
if not defined LATEST_SOURCE (
    if exist "%~dp0%SCRIPT_NAME%" (
        if /I not "%~dp0"=="%TARGET_DIR%\" (
            set "LATEST_SOURCE=%~dp0%SCRIPT_NAME%"
        )
    )
)

if defined LATEST_SOURCE (
    echo [AUTO-UPDATE] Syncing latest downloaded regenerator script:
    echo              "!LATEST_SOURCE!"
    copy /Y "!LATEST_SOURCE!" "%TARGET_SCRIPT%" >nul 2>&1
    if exist "%TARGET_SCRIPT%" (
        echo [OK] Successfully updated %TARGET_SCRIPT%
    )
)

if not exist "%TARGET_SCRIPT%" (
    if exist "%~dp0%SCRIPT_NAME%" (
        set "TARGET_SCRIPT=%~dp0%SCRIPT_NAME%"
    ) else (
        color 0C
        echo [ERROR] Could not find %SCRIPT_NAME% in %TARGET_DIR%, Downloads, or Desktop!
        echo Please download %SCRIPT_NAME% and place it next to this .bat file.
        pause
        exit /b 1
    )
)

cd /d "%TARGET_DIR%" 2>nul

echo [1/2] Checking Python and required packages (edge-tts, rich, requests)...
python -m pip install --quiet --upgrade edge-tts rich requests >nul 2>&1

echo [2/2] Launching Farsi Dub Studio Regenerator...
echo ============================================================================
echo.

python "%TARGET_SCRIPT%" %*

echo.
echo ============================================================================
echo [DONE] Farsi Dub Studio Audio Regeneration Completed.
echo ============================================================================
pause
