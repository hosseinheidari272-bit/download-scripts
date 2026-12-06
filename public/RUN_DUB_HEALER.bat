@echo off
setlocal EnableExtensions EnableDelayedExpansion

REM ============================================================================
REM AI Course Dubbing Auditor & Auto-Healer Launcher (Pure ASCII Safe Mode)
REM NOTE: Kept 100% ASCII so Windows cmd.exe byte-offset parser never corrupts
REM lines after chcp 65001. Persian UI banners are printed inside Python.
REM ============================================================================

chcp 65001 >nul 2>&1
set "PYTHONIOENCODING=utf-8"
set "PYTHONUTF8=1"

title AI Course Dubbing Auditor and Auto-Healer (12x Ultra-Fast Edition)
color 0B

echo ============================================================================
echo    AI Course Dubbing Auditor ^& Auto-Healer (12x Concurrent Studio Engine)
echo    Target Directory: D:\ai_project
echo ============================================================================
echo.

if not exist "D:\ai_project" (
    echo [INFO] Creating D:\ai_project directory...
    mkdir "D:\ai_project" >nul 2>&1
)

set "SCRIPT_NAME=dub_audit_and_auto_healer.py"
set "TARGET_SCRIPT=D:\ai_project\%SCRIPT_NAME%"

set "NEWEST_SRC="
for /f "delims=" %%F in ('powershell -NoProfile -Command "$dirs = @('%~dp0', \"$env:USERPROFILE\Downloads\", \"$env:USERPROFILE\Desktop\"); $files = foreach ($d in $dirs) { if (Test-Path $d) { Get-ChildItem -LiteralPath $d -Filter 'dub_audit_and_auto_healer*.py' -File -ErrorAction SilentlyContinue } }; $latest = $files | Sort-Object LastWriteTime -Descending | Select-Object -First 1; if ($latest) { Write-Output $latest.FullName }" 2^>nul') do (
    set "NEWEST_SRC=%%F"
)

if not defined NEWEST_SRC (
    for /f "delims=" %%F in ('dir /b /o:-d /t:w "%USERPROFILE%\Downloads\dub_audit_and_auto_healer*.py" 2^>nul') do (
        if not defined NEWEST_SRC set "NEWEST_SRC=%USERPROFILE%\Downloads\%%F"
    )
)
if not defined NEWEST_SRC (
    for /f "delims=" %%F in ('dir /b /o:-d /t:w "%USERPROFILE%\Desktop\dub_audit_and_auto_healer*.py" 2^>nul') do (
        if not defined NEWEST_SRC set "NEWEST_SRC=%USERPROFILE%\Desktop\%%F"
    )
)
if not defined NEWEST_SRC (
    if exist "%~dp0%SCRIPT_NAME%" set "NEWEST_SRC=%~dp0%SCRIPT_NAME%"
)

if defined NEWEST_SRC (
    if /I not "!NEWEST_SRC!"=="%TARGET_SCRIPT%" (
        echo [AUTO-UPDATE] Syncing latest downloaded healer script:
        echo               "!NEWEST_SRC!"
        copy /Y "!NEWEST_SRC!" "%TARGET_SCRIPT%" >nul 2>&1
        echo [OK] Updated %TARGET_SCRIPT% (prior checkpoints ^& audio caches preserved)
    )
)

if not exist "%TARGET_SCRIPT%" (
    if exist "%~dp0%SCRIPT_NAME%" (
        set "TARGET_SCRIPT=%~dp0%SCRIPT_NAME%"
    ) else (
        color 0C
        echo [ERROR] Could not find %SCRIPT_NAME% in D:\ai_project, Downloads, or Desktop!
        echo Please place %SCRIPT_NAME% next to this .bat file or inside D:\ai_project.
        pause
        exit /b 1
    )
)

cd /d "D:\ai_project" 2>nul

echo [1/2] Checking Python and required packages (edge-tts, yt-dlp, rich)...
python -m pip install --quiet --upgrade edge-tts yt-dlp rich requests >nul 2>&1

echo [2/2] Launching %TARGET_SCRIPT% ...
echo ============================================================================
echo.

python "%TARGET_SCRIPT%" %*

echo.
echo ============================================================================
echo [DONE] Audit and Auto-Healing process finished.
echo Check D:\ai_project\DUB_AUDIT_REPORT_FA.txt for the full Persian report.
echo ============================================================================
pause
