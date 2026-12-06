@echo off
setlocal EnableExtensions EnableDelayedExpansion

REM ============================================================================
REM Harvard CS50 Offline Healer, Completer & Farsi Dub Studio (Pure ASCII Safe)
REM Auto-detects J:\cs50_project or D:\cs50_project and auto-syncs newest .py
REM ============================================================================

chcp 65001 >nul 2>&1
set "PYTHONIOENCODING=utf-8"
set "PYTHONUTF8=1"

title Harvard CS50 Clean Organizer, Duration Auditor and Farsi Dub Studio (v6.0)
color 0B

echo ===============================================================================
echo    HARVARD CS50 CLEAN ORGANIZER ^& FARSI DUB STUDIO (v6.0)
echo    [FFPROBE DURATION GUARD + VERIFIED PERSIAN GATE + _ARCHIVE_EXTRA]
echo    Audits J:\cs50_project or D:\cs50_project - Clean Matching-Stem Output
echo ===============================================================================
echo.

set "SCRIPT_NAME=cs50_healer_and_completer.py"
set "TARGET_DIR=J:\cs50_project"
if not exist "J:\cs50_project" (
    if exist "D:\cs50_project" (
        set "TARGET_DIR=D:\cs50_project"
    ) else if exist "J:\" (
        set "TARGET_DIR=J:\cs50_project"
    ) else (
        set "TARGET_DIR=D:\cs50_project"
    )
)
if not exist "%TARGET_DIR%" mkdir "%TARGET_DIR%" >nul 2>&1
set "TARGET_SCRIPT=%TARGET_DIR%\%SCRIPT_NAME%"

set "NEWEST_SRC="
for /f "delims=" %%F in ('powershell -NoProfile -Command "$dirs = @('%~dp0', \"$env:USERPROFILE\Downloads\", \"$env:USERPROFILE\Desktop\"); $files = foreach ($d in $dirs) { if (Test-Path $d) { Get-ChildItem -LiteralPath $d -Filter 'cs50_healer_and_completer*.py' -File -ErrorAction SilentlyContinue } }; $latest = $files | Sort-Object LastWriteTime -Descending | Select-Object -First 1; if ($latest) { Write-Output $latest.FullName }" 2^>nul') do (
    set "NEWEST_SRC=%%F"
)

if not defined NEWEST_SRC (
    for /f "delims=" %%F in ('dir /b /o:-d /t:w "%USERPROFILE%\Downloads\cs50_healer_and_completer*.py" 2^>nul') do (
        if not defined NEWEST_SRC set "NEWEST_SRC=%USERPROFILE%\Downloads\%%F"
    )
)
if not defined NEWEST_SRC (
    for /f "delims=" %%F in ('dir /b /o:-d /t:w "%USERPROFILE%\Desktop\cs50_healer_and_completer*.py" 2^>nul') do (
        if not defined NEWEST_SRC set "NEWEST_SRC=%USERPROFILE%\Desktop\%%F"
    )
)
if not defined NEWEST_SRC (
    if exist "%~dp0%SCRIPT_NAME%" set "NEWEST_SRC=%~dp0%SCRIPT_NAME%"
)

if defined NEWEST_SRC (
    if /I not "!NEWEST_SRC!"=="%TARGET_SCRIPT%" (
        echo [AUTO-UPDATE] Syncing latest CS50 v6.0 script:
        echo               "!NEWEST_SRC!"
        copy /Y "!NEWEST_SRC!" "%TARGET_SCRIPT%" >nul 2>&1
        echo [OK] Updated %TARGET_SCRIPT%
    )
)

if not exist "%TARGET_SCRIPT%" (
    if exist "%~dp0%SCRIPT_NAME%" (
        set "TARGET_SCRIPT=%~dp0%SCRIPT_NAME%"
    ) else (
        color 0C
        echo [ERROR] Could not find %SCRIPT_NAME% in %TARGET_DIR%, Downloads, or Desktop!
        pause
        exit /b 1
    )
)

echo [1/2] Checking Python packages (yt-dlp, edge-tts, deep-translator, numpy, rich, requests)...
python -m pip install --quiet --upgrade yt-dlp edge-tts deep-translator numpy rich requests >nul 2>&1

echo [2/2] Launching %TARGET_SCRIPT% ...
echo ===============================================================================
echo.

python "%TARGET_SCRIPT%" %*

echo.
echo ===============================================================================
echo [DONE] CS50 Offline Healer ^& Completer finished.
echo ===============================================================================
pause
