@echo off
chcp 65001 >nul
title Network & Security Course Master Pipeline - D:\network_sec_project
echo ============================================================================
echo   راه انداز خودکار پایپلاین جامع مهندسی شبکه، فیلترینگ و امنیت (ویندوز)
echo ============================================================================
if not exist "D:\network_sec_project" mkdir "D:\network_sec_project"
echo [1/3] بررسی پیش‌نیازهای پایتون...
python -m pip install -U pip yt-dlp edge-tts requests pypdf imageio-ffmpeg google-genai
echo [2/3] اجرای پایپلاین اصلی دوره شبکه و امنیت...
python network_sec_master_pipeline.py
pause
