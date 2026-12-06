@echo off
setlocal EnableExtensions EnableDelayedExpansion

REM ============================================================================
REM Network, Security & Ethical Hacking Master Pipeline Launcher (ASCII Safe)
REM NOTE: Kept 100% ASCII so Windows cmd.exe byte-offset parser never corrupts
REM lines after chcp 65001. Persian UI banners are printed inside Python.
REM ============================================================================

chcp 65001 >nul 2>&1
set "PYTHONIOENCODING=utf-8"
set "PYTHONUTF8=1"

title Network, Security and Ethical Hacking Pipeline (12x Voice Engine)
color 0B

echo ============================================================================
echo    Network, Security ^& Ethical Hacking Zero-to-Hero Pipeline (12x TTS)
echo    Target Directory: D:\network_sec_project
echo ============================================================================
echo.

if not exist "D:\network_sec_project" (
    echo [INFO] Creating D:\network_sec_project directory...
    mkdir "D:\network_sec_project" >nul 2>&1
)

set "SCRIPT_NAME=network_sec_master_pipeline.py"
set "TARGET_SCRIPT=D:\network_sec_project\%SCRIPT_NAME%"

REM Automatically sync the newest downloaded network_sec_master_pipeline*.py from Downloads, Desktop, or current folder
set "NEWEST_SRC="
for /f "delims=" %%F in ('powershell -NoProfile -Command "$dirs = @('%~dp0', \"$env:USERPROFILE\Downloads\", \"$env:USERPROFILE\Desktop\"); $files = foreach ($d in $dirs) { if (Test-Path $d) { Get-ChildItem -LiteralPath $d -Filter 'network_sec_master_pipeline*.py' -File -ErrorAction SilentlyContinue } }; $latest = $files | Sort-Object LastWriteTime -Descending | Select-Object -First 1; if ($latest) { Write-Output $latest.FullName }" 2^>nul') do (
    set "NEWEST_SRC=%%F"
)

if defined NEWEST_SRC (
    if /I not "!NEWEST_SRC!"=="%TARGET_SCRIPT%" (
        echo [AUTO-UPDATE] Syncing latest downloaded script from:
        echo               "!NEWEST_SRC!"
        copy /Y "!NEWEST_SRC!" "%TARGET_SCRIPT%" >nul 2>&1
        echo [OK] Updated %TARGET_SCRIPT% to the latest version.
    )
)

if not exist "%TARGET_SCRIPT%" (
    if exist "%~dp0%SCRIPT_NAME%" (
        copy /Y "%~dp0%SCRIPT_NAME%" "%TARGET_SCRIPT%" >nul 2>&1
    ) else if exist "%USERPROFILE%\Downloads\%SCRIPT_NAME%" (
        copy /Y "%USERPROFILE%\Downloads\%SCRIPT_NAME%" "%TARGET_SCRIPT%" >nul 2>&1
    ) else if exist "%USERPROFILE%\Desktop\%SCRIPT_NAME%" (
        copy /Y "%USERPROFILE%\Desktop\%SCRIPT_NAME%" "%TARGET_SCRIPT%" >nul 2>&1
    ) else (
        color 0C
        echo [ERROR] Could not find %SCRIPT_NAME% in D:\network_sec_project, Downloads, or Desktop!
        echo Please place %SCRIPT_NAME% next to this .bat file or inside D:\network_sec_project.
        pause
        exit /b 1
    )
)

cd /d "D:\network_sec_project" 2>nul

echo [1/2] Checking Python and required packages (edge-tts, yt-dlp, rich, requests)...
python -m pip install --quiet --upgrade yt-dlp edge-tts rich requests >nul 2>&1

echo [2/2] Launching %TARGET_SCRIPT% ...
echo ============================================================================
echo.

python "%TARGET_SCRIPT%" %*

echo.
echo ============================================================================
echo [DONE] Network ^& Security Pipeline Execution Completed.
echo ============================================================================
pause
