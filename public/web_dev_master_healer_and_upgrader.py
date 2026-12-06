#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
================================================================================
WEB DEVELOPMENT CLEAN ORGANIZER, DURATION AUDITOR & FARSI DUB STUDIO (v6.0)
================================================================================
Filename: web_dev_master_healer_and_upgrader.py
Version:  v6.0-WebMaster-CleanArch-VerifiedFarsi

بازطراحی کامل نسخه v6.0 برای رفع ریشه‌ای تمام مشکلات نسخه‌های قبلی:
  1. پاکسازی کامل و یک‌باره تمام صوت‌های دوبله قبلی، زیرنویس‌های فارسی قدیمی، کش‌ها
     و حافظه ترجمه مسموم قبلی (با پرچم v6_reset_done برای ادامه خودکار ضدکرش).
  2. ممیزی مدت‌زمان واقعی تمام ۳۰ قدم با ffprobe (حذف معیار اشتباه حجم مگابایتی):
     - ادغام استریم‌های جداشده (.f397.mp4 + .f140.m4a) در Step_01 و Step_06.
     - حذف تکرار Step_13/Step_14 و جایگزینی خودکار ویدیوهای چنددقیقه‌ای یا خراب
       با دوره‌های جامع و بلندمدت تاییدشده (با فیلتر اجباری duration در yt-dlp).
  3. نظم‌دهی استاندارد و یکدست در تمام پوشه‌ها (آماده پخش مستقیم در PotPlayer / VLC):
       web_project/Step_XX_.../
         ├── 01_<Clean_Course_Title>.mp4       (ویدیوی اصلی دست‌نخورده)
         ├── 01_<Clean_Course_Title>.fa.wav    (صوت دوبله فارسی دقیقاً هم‌نام کنار ویدیو)
         ├── 01_<Clean_Course_Title>.fa.srt    (زیرنویس فارسی تاییدشده هم‌نام کنار ویدیو)
         └── Subtitles_EN/                     (زیرنویس مرجع انگلیسی)
       web_project/_ARCHIVE_EXTRA/             (آرشیو امن تمام فایل‌های کوتاه/تکراری/اضافه و پوشه‌های قدیمی)
  4. موتور ترجمه واقعی فارسی با گیت سخت‌گیرانه تایید زبان (ZERO English/Finglish):
     - حذف کامل سقوط به آوانگاری انگلیسی به جای ترجمه!
     - ارسال POST در دسته‌های کوچک + clients5 + deep-translator + چرخش ۳ کلید Gemini.
  5. موتور استودیویی Farsi Dub Studio (۱۲ استریم همزمان Edge-TTS + WSOLA + گیت سلامت صوت).
================================================================================
"""

from __future__ import annotations

import array
import asyncio
import concurrent.futures
import ctypes
import hashlib
import json
import math
import os
import random
import re
import shutil
import socket
import struct
import subprocess
import sys
import threading
import time
import urllib.parse
import urllib.request
import wave
from datetime import datetime
from operator import mul
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

try:
    import numpy as _np  # type: ignore
except Exception:
    _np = None

try:
    from deep_translator import GoogleTranslator as _DeepGoogleTranslator  # type: ignore
except Exception:
    _DeepGoogleTranslator = None

PIPELINE_VERSION = "v6.0-WebMaster-CleanArch-VerifiedFarsi"


def resolve_web_project_root() -> Path:
    for candidate in [
        Path(r"J:\web_project"),
        Path(r"D:\web_project"),
        Path(r"E:\web_project"),
        Path(r"C:\web_project"),
    ]:
        if candidate.exists():
            return candidate
    return Path(r"J:\web_project")


BASE_DIR: Path = resolve_web_project_root()
CHECKPOINT_FILE_NAME: str = ".web_healer_v6_checkpoint.json"
MEMORY_FILE_NAME: str = "web_v6_verified_fa_memory.json"
LEGACY_MEMORY_FILES: List[str] = [
    "web_subflow_translation_memory.json",
    ".web_healer_checkpoint.json",
]

EDGE_TTS_VOICE: str = "fa-IR-FaridNeural"
DUB_SAMPLE_RATE: int = 24000
DUB_CHANNELS: int = 1
DUB_SAMPLE_WIDTH: int = 2
BATCH_CONCURRENCY: int = 12
TRANSLATION_CONCURRENCY: int = 4
_WEB_MEMORY_CACHE: Optional[Dict[str, str]] = None

API_KEYS: List[str] = [
    os.environ.get("GEMINI_API_KEY_1", "AQ.Ab8RN6Iirv167VCVtvVvnfK7081HQ87QDsZjm8D9aj6-npqXnA"),
    os.environ.get("GEMINI_API_KEY_2", "AQ.Ab8RN6JP5Mpwnm5BQFL3kxjc9BF8ZSy0fNW_pD1PREQBUqVQLw"),
    os.environ.get("GEMINI_API_KEY_3", "AQ.Ab8RN6I2zCdHmjog_HVl5RY9EEgBCoS_QphrPp1vtsfsB4OUGw"),
]
TRANSLATION_MODELS: List[str] = [
    "gemini-2.5-flash",
    "gemini-2.5-flash-lite",
    "gemma-3-27b-it",
]

PRINT_LOCK = threading.Lock()
CHECKPOINT_LOCK = threading.RLock()
MEMORY_LOCK = threading.Lock()
ARCHIVE_LOG_LOCK = threading.Lock()
ARCHIVED_ITEMS_LOG: List[str] = []


# ==============================================================================
# ۱. کاتالوگ جامع دوره‌های عمیق و ریشه‌ای با حداقل مدت‌زمان واقعی (بر حسب ثانیه)
# ==============================================================================
DEFAULT_SINGLE_COURSE_MIN_SEC = 2100  # حداقل ۳۵ دقیقه برای دوره‌های تک‌ویدیویی
DEFAULT_PLAYLIST_EPISODE_MIN_SEC = 300  # حداقل ۵ دقیقه برای هر قسمت پلی‌لیست‌های چندقسمتی

MULTI_EPISODE_STEPS: Dict[str, Dict[str, Any]] = {
    "Step_27_WordPress_Theme_Development": {
        "playlist_url": "https://www.youtube.com/playlist?list=PLriKzYyLb28nUFbe0Y9d-19uVkOnhYxFE",
        "min_episode_sec": 300,
        "min_episodes": 18,
        "playlist_end": 22,
    },
    "Step_28_WordPress_Plugin_Development": {
        "playlist_url": "https://www.youtube.com/playlist?list=PLriKzYyLb28lHMKeJ8Kk4iKkrhslvFk6N",
        "min_episode_sec": 300,
        "min_episodes": 10,
        "playlist_end": 15,
    },
}

FIRST_PRINCIPLES_WEB_UPGRADES: Dict[str, Dict[str, Any]] = {
    "Step_01_HTML_CSS_Responsive": {
        "persian_title": "دوره کامل HTML5 و CSS3 ریسپانسیو از صفر",
        "primary_urls": ["https://www.youtube.com/watch?v=mU6anWqZJcc"],
        "fallback_queries": [
            "ytsearch10:HTML and CSS Full Course freeCodeCamp",
            "ytsearch10:Learn HTML5 and CSS3 From Scratch Full Course",
        ],
        "min_duration_sec": 3600,
    },
    "Step_06_React": {
        "persian_title": "دوره جامع React.js از صفر تا پروژه عملی",
        "primary_urls": ["https://www.youtube.com/watch?v=bMknfKXIFA8"],
        "fallback_queries": [
            "ytsearch10:React Course Beginner Tutorial for React JavaScript Library freeCodeCamp",
        ],
        "min_duration_sec": 3600,
    },
    "Step_09_AI_Workflow": {
        "persian_title": "مهندسی نرم‌افزار و طراحی سایت با هوش مصنوعی، Cursor و MCP",
        "primary_urls": ["https://www.youtube.com/watch?v=3289vhOUdKA"],
        "fallback_queries": [
            "ytsearch10:Cursor AI Coding Full Course Web Development Tutorial",
            "ytsearch10:Model Context Protocol MCP Full Course AI Coding freeCodeCamp",
        ],
        "min_duration_sec": 2400,
    },
    "Step_13_Nodejs": {
        "persian_title": "دوره جامع Node.js از صفر تا بک‌اند عملیاتی",
        "primary_urls": ["https://www.youtube.com/watch?v=f2EqECiTBL8"],
        "fallback_queries": [
            "ytsearch10:Node.js Full Course for Beginners Complete Tutorial Dave Gray",
        ],
        "min_duration_sec": 3600,
    },
    "Step_14_Expressjs": {
        "persian_title": "معماری عمیق بک‌اند با Express.js، میان‌افزارها و REST API",
        "primary_urls": ["https://www.youtube.com/watch?v=Oe421EPjeBE"],
        "fallback_queries": [
            "ytsearch10:Node.js and Express.js Full Course freeCodeCamp John Smilga",
            "ytsearch10:Express JS Full Course Backend API Development Tutorial",
        ],
        "min_duration_sec": 3000,
    },
    "Step_18_Auth_Security": {
        "persian_title": "احراز هویت و امنیت وب از صفر (Sessions, Cookies, JWT, OAuth2, CSRF, XSS)",
        "primary_urls": ["https://www.youtube.com/watch?v=2PPSXonhIck"],
        "fallback_queries": [
            "ytsearch10:User Authentication in Web Apps Node.js JWT Cookies Full Course freeCodeCamp",
            "ytsearch10:Web Security and Authentication Full Course JWT OAuth2",
        ],
        "min_duration_sec": 2400,
    },
    "Step_19_Testing": {
        "persian_title": "دوره جامع تست‌نویسی وب (Unit, Integration, Vitest/Jest و Playwright E2E)",
        "primary_urls": ["https://www.youtube.com/watch?v=8Xwq35cPwYg"],
        "fallback_queries": [
            "ytsearch10:React Testing Library and Jest Full Course freeCodeCamp",
            "ytsearch10:Playwright End to End Testing Full Course Tutorial",
        ],
        "min_duration_sec": 2400,
    },
    "Step_21_Linux_CLI": {
        "persian_title": "دوره کامل خط فرمان لینوکس، Bash و مدیریت سرور برای مهندسان وب",
        "primary_urls": ["https://www.youtube.com/watch?v=sWbUDq4S6Y8"],
        "fallback_queries": [
            "ytsearch10:The 5 Hour Linux Course freeCodeCamp",
            "ytsearch10:Linux Command Line and Bash Scripting Full Course",
        ],
        "min_duration_sec": 3000,
    },
    "Step_25_Web_Performance": {
        "persian_title": "موتور رندرینگ مرورگر، Critical Rendering Path و Core Web Vitals",
        "primary_urls": ["https://www.youtube.com/watch?v=0kF6zH4y-nI"],
        "fallback_queries": [
            "ytsearch10:Web Performance Optimization Full Course Core Web Vitals",
            "ytsearch10:How Browsers Work Critical Rendering Path Web Performance Course",
        ],
        "min_duration_sec": 1800,
    },
    "Step_26_Technical_SEO": {
        "persian_title": "دوره جامع سئوی تکنیکال، خزش، SSR/ISR و Schema.org",
        "primary_urls": ["https://www.youtube.com/watch?v=xsVTqzratPs"],
        "fallback_queries": [
            "ytsearch10:Complete SEO Course for Beginners Ahrefs Full Course",
            "ytsearch10:Technical SEO Full Course Web Developers freeCodeCamp",
        ],
        "min_duration_sec": 2400,
    },
    "Step_30_Specialization_Production": {
        "persian_title": "معماری سیستم‌های وب مقیاس‌پذیر (System Design, Reverse Proxy, Load Balancing, CI/CD)",
        "primary_urls": ["https://www.youtube.com/watch?v=F2FmTdLtb_4"],
        "fallback_queries": [
            "ytsearch10:System Design for Beginners Course freeCodeCamp",
            "ytsearch10:Full Stack Production Deployment Docker Nginx CI CD Full Course",
        ],
        "min_duration_sec": 2400,
    },
}


# ==============================================================================
# ۲. دیکشنری فونتیک و اعراب‌گذاری تخصصی طراحی وب (فقط درون جملات واقعی فارسی!)
# ==============================================================================
PHONETIC_WEB_MAP: Dict[str, str] = {
    "html": "اِچ تی اِم اِل",
    "html5": "اِچ تی اِم اِل فایو",
    "css": "سی اِس اِس",
    "css3": "سی اِس اِس تری",
    "flexbox": "فِلِکس باکس",
    "grid": "گِرید",
    "responsive": "ریسپانسیو",
    "media query": "مِدیا کوئری",
    "javascript": "جاوا اسکریپت",
    "ecmascript": "اِکما اسکریپت",
    "typescript": "تایپ اسکریپت",
    "dom": "دام",
    "bom": "بام",
    "event loop": "ایوِنت لوپ",
    "call stack": "کال اِستَک",
    "callback": "کال‌بَک",
    "promise": "پرامیس",
    "async": "اِی‌سینک",
    "await": "اِوِیت",
    "fetch": "فِچ",
    "axios": "آکسیوس",
    "react": "ری‌اَکت",
    "jsx": "جِی اِس اِکس",
    "tsx": "تی اِس اِکس",
    "usestate": "یوز اِستِیت",
    "useeffect": "یوز اِفِکت",
    "useref": "یوز رِف",
    "usememo": "یوز مِمو",
    "usecallback": "یوز کال‌بَک",
    "usecontext": "یوز کانتِکست",
    "virtual dom": "ویرچوآل دام",
    "hydration": "هایدرِیشِن",
    "nextjs": "نِکست جِی‌اِس",
    "next.js": "نِکست جِی‌اِس",
    "app router": "اَپ روتِر",
    "server components": "سِروِر کامپونِنتس",
    "server actions": "سِروِر اَکشِنز",
    "ssr": "اِس اِس آر",
    "ssg": "اِس اِس جی",
    "isr": "آی اِس آر",
    "csr": "سی اِس آر",
    "tailwind": "تِیلویند",
    "tailwindcss": "تِیلویند سی اِس اِس",
    "figma": "فیگما",
    "lunacy": "لوناسی",
    "ui": "یو آی",
    "ux": "یو اِکس",
    "three.js": "تری جِی‌اِس",
    "threejs": "تری جِی‌اِس",
    "webgl": "وِب جی‌اِل",
    "shader": "شِیدِر",
    "node.js": "نود جِی‌اِس",
    "nodejs": "نود جِی‌اِس",
    "npm": "اِن پی اِم",
    "pnpm": "پی اِن پی اِم",
    "yarn": "یارن",
    "express": "اِکس‌پِرِس",
    "express.js": "اِکس‌پِرِس جِی‌اِس",
    "middleware": "میدِل‌وِیر",
    "rest api": "رِست اِی پی آی",
    "graphql": "گراف کیو اِل",
    "postgresql": "پُست‌گِرِس کیو اِل",
    "postgres": "پُست‌گِرِس",
    "mongodb": "مونگو دی‌بی",
    "mongoose": "مانگوس",
    "prisma": "پریزما",
    "orm": "اُو آر اِم",
    "jwt": "جِی دَبلیو تی",
    "oauth": "اُو آث",
    "oauth2": "اُو آث دو",
    "cookie": "کوکی",
    "session": "سِشِن",
    "cors": "کورز",
    "csrf": "سی اِس آر اِف",
    "xss": "اِکس اِس اِس",
    "sql injection": "اِس کیو اِل اینجِکشِن",
    "bcrypt": "بی‌کریپت",
    "argon2": "آرگون دو",
    "jest": "جِست",
    "vitest": "وایتِست",
    "playwright": "پِلِی‌رایت",
    "cypress": "سایپرِس",
    "docker": "داکِر",
    "dockerfile": "داکِرفایل",
    "docker compose": "داکِر کامپوز",
    "container": "کانتِینِر",
    "nginx": "اِنجین‌اِکس",
    "caddy": "کَدی",
    "apache": "آپاچی",
    "redis": "رِدیس",
    "websocket": "وِب‌ساکِت",
    "socket.io": "ساکِت آی‌اُو",
    "wordpress": "وُردپِرِس",
    "woocommerce": "ووکامِرس",
    "elementor": "اِلِمِنتور",
    "php": "پی اِچ پی",
    "mysql": "مای اِس کیو اِل",
    "wp-admin": "دَبلیو پی اَدمین",
    "functions.php": "فانکشِنز دات پی اِچ پی",
    "style.css": "اِستایل دات سی اِس اِس",
    "index.php": "ایندِکس دات پی اِچ پی",
    "seo": "سِئو",
    "sitemap": "سایت‌مَپ",
    "robots.txt": "روباتس دات تی‌اِکس‌تی",
    "canonical": "کَنونیکال",
    "lcp": "اِل سی پی",
    "cls": "سی اِل اِس",
    "inp": "آی اِن پی",
    "ttfb": "تی تی اِف بی",
    "cdn": "سی دی اِن",
    "cloudflare": "کلاودفِلِر",
    "github actions": "گیت‌هاب اَکشِنز",
    "ci/cd": "سی آی سی دی",
}

_SORTED_WEB_KEYS = sorted(PHONETIC_WEB_MAP.keys(), key=len, reverse=True)
_WEB_PHONETIC_REGEX = re.compile(
    r"(?<![A-Za-z0-9])(" + "|".join(re.escape(k) for k in _SORTED_WEB_KEYS) + r")(?![A-Za-z0-9])",
    re.IGNORECASE,
)

PERSIAN_HOMOGRAPH_DIACRITICS: Dict[str, str] = {
    "سرور": "سِروِر",
    "سرورها": "سِروِرها",
    "پورت": "پُرت",
    "کد": "کُد",
    "کدها": "کُدها",
    "کدنویسی": "کُدنویسی",
    "مدل": "مُدل",
    "متغیر": "مُتَغَیِّر",
    "تابع": "تابِع",
    "توابع": "تَوابِع",
    "قالب": "قالِب",
    "افزونه": "اَفزونه",
    "صفحه": "صَفحه",
    "مرورگر": "مُرورگَر",
    "شبکه": "شَبَکه",
}

_EN_LETTER_MAP: Dict[str, str] = {
    "a": "اِی", "b": "بی", "c": "سی", "d": "دی", "e": "ئی",
    "f": "اِف", "g": "جی", "h": "اِیچ", "i": "آی", "j": "جِی",
    "k": "کِی", "l": "اِل", "m": "اِم", "n": "اِن", "o": "اُو",
    "p": "پی", "q": "کیو", "r": "آر", "s": "اِس", "t": "تی",
    "u": "یو", "v": "وی", "w": "دَبلیو", "x": "اِکس", "y": "وای", "z": "زِد",
}

_G2P_DIGRAPHS: List[Tuple[str, str]] = [
    ("tion", "شِن"), ("sion", "ژِن"), ("ture", "چِر"), ("ment", "مِنت"),
    ("ness", "نِس"), ("able", "اِیبِل"), ("ible", "ایبِل"), ("less", "لِس"),
    ("ight", "ایت"), ("ph", "ف"), ("sh", "ش"), ("ch", "چ"), ("th", "ت"),
    ("gh", "گ"), ("ck", "ک"), ("qu", "کو"), ("ng", "نگ"),
    ("oo", "و"), ("ee", "ی"), ("ea", "ی"), ("ai", "اِی"), ("ay", "اِی"),
    ("ou", "آو"), ("ow", "اُو"), ("er", "ِر"), ("ir", "ِر"), ("ur", "ِر"),
    ("ar", "آر"), ("or", "اور"),
]

_G2P_CHARS: Dict[str, str] = {
    "a": "َ", "b": "ب", "c": "ک", "d": "د", "e": "ِ", "f": "ف",
    "g": "گ", "h": "ه", "i": "ی", "j": "ج", "k": "ک", "l": "ل",
    "m": "م", "n": "ن", "o": "ُ", "p": "پ", "q": "ک", "r": "ر",
    "s": "س", "t": "ت", "u": "و", "v": "و", "w": "و", "x": "کس",
    "y": "ی", "z": "ز",
}

_PERSIAN_COMMON_WORDS = {
    "است", "هست", "بود", "شد", "شود", "می", "این", "آن", "در", "به", "از", "با",
    "برای", "که", "را", "و", "یا", "اما", "اگر", "چون", "تا", "بر", "روی", "داخل",
    "ما", "شما", "من", "او", "آنها", "خود", "همه", "یک", "دو", "سه", "چند", "خیلی",
    "فقط", "هم", "نیز", "پس", "حالا", "اینجا", "آنجا", "چطور", "چرا", "چه", "کجا",
    "وقتی", "قبل", "بعد", "دارد", "داریم", "دارید", "کنیم", "کنید", "کند", "می‌کنیم",
    "می‌توانیم", "می‌شود", "ببینیم", "بیایید", "خوش", "آمدید", "سلام", "مثال",
    "برنامه", "کد", "داده", "تابع", "متغیر", "فایل", "صفحه", "سایت", "کار", "استفاده",
    "نشان", "اجرا", "ایجاد", "ساخت", "تغییر", "مقدار", "عدد", "رشته", "لیست",
    "بله", "خیر", "نه", "خوب", "درست", "غلط", "بسیار", "واقعاً", "دقیقاً",
}


# ==============================================================================
# ۳. کنسول، نوار پیشرفت، چک‌پوینت و آرشیو امن
# ==============================================================================
def configure_windows_console() -> None:
    if os.name == "nt":
        try:
            os.system("chcp 65001 >nul 2>&1")
        except Exception:
            pass
        try:
            kernel32 = ctypes.windll.kernel32  # type: ignore[attr-defined]
            h_out = kernel32.GetStdHandle(-11)
            mode = ctypes.c_uint32()
            if kernel32.GetConsoleMode(h_out, ctypes.byref(mode)):
                kernel32.SetConsoleMode(h_out, mode.value | 0x0004)
        except Exception:
            pass
        for stream in (sys.stdout, sys.stderr):
            try:
                reconf = getattr(stream, "reconfigure", None)
                if callable(reconf):
                    reconf(encoding="utf-8", errors="replace")
            except Exception:
                pass


def set_console_window_title(title_text: str) -> None:
    if os.name == "nt":
        try:
            ctypes.windll.kernel32.SetConsoleTitleW(title_text[:240])  # type: ignore[attr-defined]
        except Exception:
            pass


def clean_console(text: str) -> str:
    if os.name == "nt":
        return text.replace("\u200c", " ")
    return text


def log_info(msg: str) -> None:
    with PRINT_LOCK:
        ts = datetime.now().strftime("%H:%M:%S")
        print(clean_console(f"[{ts}] [INFO] {msg}"), flush=True)


def log_ok(msg: str) -> None:
    with PRINT_LOCK:
        ts = datetime.now().strftime("%H:%M:%S")
        print(clean_console(f"[{ts}] [OK]   ✓ {msg}"), flush=True)


def log_warn(msg: str) -> None:
    with PRINT_LOCK:
        ts = datetime.now().strftime("%H:%M:%S")
        print(clean_console(f"[{ts}] [WARN] ! {msg}"), flush=True)


def log_err(msg: str) -> None:
    with PRINT_LOCK:
        ts = datetime.now().strftime("%H:%M:%S")
        print(clean_console(f"[{ts}] [ERR]  ✗ {msg}"), flush=True)


class WebLiveProgressMonitor:
    def __init__(self) -> None:
        self._lock = threading.Lock()
        self.overall_done: int = 0
        self.overall_total: int = 1
        self.stage: str = "BOOT"
        self.item: str = "Initializing"
        self.stage_pct: float = 0.0
        self.detail: str = "Scanning web_project..."
        self.last_print_at: float = 0.0
        self.last_json_at: float = 0.0

    def set_totals(self, done: int, total: int) -> None:
        with self._lock:
            self.overall_done = max(0, done)
            self.overall_total = max(1, total)
        self.emit(force=True)

    def advance(self, step: int = 1) -> None:
        with self._lock:
            self.overall_done = min(self.overall_total, self.overall_done + step)
        self.emit(force=True)

    def update(
        self,
        item: Optional[str] = None,
        stage: Optional[str] = None,
        pct: Optional[float] = None,
        detail: Optional[str] = None,
        force: bool = False,
    ) -> None:
        with self._lock:
            if item is not None:
                self.item = item
            if stage is not None:
                self.stage = stage
            if pct is not None:
                self.stage_pct = max(0.0, min(100.0, float(pct)))
            if detail is not None:
                self.detail = detail
        self.emit(force=force)

    def emit(self, force: bool = False) -> None:
        now = time.time()
        with self._lock:
            if not force and (now - self.last_print_at) < 1.6:
                return
            self.last_print_at = now
            ov_done = self.overall_done
            ov_tot = max(1, self.overall_total)
            ov_pct = min(100.0, (ov_done / float(ov_tot)) * 100.0)
            filled = int(round((ov_pct / 100.0) * 18))
            bar = "#" * filled + "-" * max(0, 18 - filled)
            title_str = f"WebDev v6 {ov_pct:5.1f}% ({ov_done}/{ov_tot}) | {self.stage} {self.stage_pct:4.1f}% | {self.item}"
            ts = datetime.now().strftime("%H:%M:%S")
            line = (
                f"[{ts}] [WEB {bar} {ov_pct:5.1f}% | {ov_done}/{ov_tot}] "
                f"[{self.stage} {self.stage_pct:5.1f}% | {self.item} | {self.detail}]"
            )
            snapshot = None
            if force or (now - self.last_json_at) >= 3.0:
                self.last_json_at = now
                snapshot = {
                    "version": PIPELINE_VERSION,
                    "overall_done": ov_done,
                    "overall_total": ov_tot,
                    "overall_pct": round(ov_pct, 2),
                    "stage": self.stage,
                    "stage_pct": round(self.stage_pct, 2),
                    "item": self.item,
                    "detail": self.detail,
                    "updated_at": datetime.now().isoformat(),
                }
        set_console_window_title(title_str)
        with PRINT_LOCK:
            print(clean_console(line), flush=True)
        if snapshot is not None and BASE_DIR.exists():
            try:
                sf = BASE_DIR / ".live_status.json"
                tf = BASE_DIR / ".live_status.tmp.json"
                tf.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2), encoding="utf-8")
                tf.replace(sf)
            except Exception:
                pass


LIVE_MONITOR = WebLiveProgressMonitor()


def load_web_checkpoint() -> Dict[str, Any]:
    cp = BASE_DIR / CHECKPOINT_FILE_NAME
    if cp.exists():
        try:
            data = json.loads(cp.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                data.setdefault("v6_reset_done", False)
                data.setdefault("completed_steps", {})
                return data
        except Exception:
            pass
    return {"version": PIPELINE_VERSION, "v6_reset_done": False, "completed_steps": {}}


def save_web_checkpoint(state: Dict[str, Any]) -> None:
    with CHECKPOINT_LOCK:
        cp = BASE_DIR / CHECKPOINT_FILE_NAME
        tmp_cp = cp.with_suffix(".tmp.json")
        try:
            cp.parent.mkdir(parents=True, exist_ok=True)
            state["version"] = PIPELINE_VERSION
            state["updated_at"] = datetime.now().isoformat()
            tmp_cp.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
            tmp_cp.replace(cp)
        except Exception:
            tmp_cp.unlink(missing_ok=True)


def check_internet_connection(timeout: float = 3.5) -> bool:
    for host, port in [("www.google.com", 443), ("1.1.1.1", 443), ("www.youtube.com", 443)]:
        try:
            with socket.create_connection((host, port), timeout=timeout):
                return True
        except OSError:
            continue
    return False


def wait_for_internet() -> None:
    if check_internet_connection():
        return
    LIVE_MONITOR.update(stage="WAIT_NET", pct=0.0, detail="Waiting for internet...")
    log_warn("اینترنت قطع است؛ در انتظار اتصال مجدد برای ادامه خودکار...")
    while not check_internet_connection():
        time.sleep(4.0)
    log_ok("اینترنت وصل شد! ادامه خودکار عملیات...")


def archive_to_extra(src: Path, archive_root: Path, reason: str = "") -> Optional[Path]:
    if not src.exists():
        return None
    try:
        if archive_root in src.parents or src == archive_root:
            return None
        archive_root.mkdir(parents=True, exist_ok=True)
        dest = archive_root / src.name
        if dest.exists():
            stamp = datetime.now().strftime("%H%M%S")
            if src.is_file():
                dest = archive_root / f"{src.stem}_{stamp}_{random.randint(100,999)}{src.suffix}"
            else:
                dest = archive_root / f"{src.name}_{stamp}_{random.randint(100,999)}"
        shutil.move(str(src), str(dest))
        with ARCHIVE_LOG_LOCK:
            ARCHIVED_ITEMS_LOG.append(f"{src.name} -> {dest} ({reason})")
        return dest
    except Exception as exc:
        log_warn(f"انتقال به آرشیو برای {src.name} انجام نشد: {exc}")
        return None


def sanitize_clean_stem(raw_title: str, max_len: int = 72) -> str:
    s = re.sub(r'[<>:"/\\|?*\x00-\x1f]+', " ", raw_title or "Course")
    s = re.sub(r"\s+", "_", s.strip())
    s = re.sub(r"_+", "_", s).strip("._-")
    if not s:
        s = "Course"
    return s[:max_len].rstrip("._-")


# ==============================================================================
# ۴. ممیزی دقیق مدت‌زمان واقعی با ffprobe / ffmpeg
# ==============================================================================
def resolve_ffmpeg() -> str:
    for cand in [
        BASE_DIR / "abzarha" / "ffmpeg.exe",
        Path(r"J:\cs50_project\cs50\abzarha\ffmpeg.exe"),
        Path(r"D:\ai_project\ffmpeg.exe"),
    ]:
        if cand.exists():
            return str(cand)
    found = shutil.which("ffmpeg")
    if found:
        return found
    try:
        import imageio_ffmpeg  # type: ignore
        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        return "ffmpeg"


def resolve_ffprobe() -> Optional[str]:
    found = shutil.which("ffprobe")
    if found:
        return found
    ff = Path(resolve_ffmpeg())
    if ff.exists():
        sib = ff.parent / ("ffprobe.exe" if os.name == "nt" else "ffprobe")
        if sib.exists():
            return str(sib)
    for cand in [
        BASE_DIR / "abzarha" / "ffprobe.exe",
        Path(r"J:\cs50_project\cs50\abzarha\ffprobe.exe"),
        Path(r"D:\ai_project\ffprobe.exe"),
    ]:
        if cand.exists():
            return str(cand)
    return None


def probe_video_info(video_path: Path) -> Dict[str, Any]:
    res: Dict[str, Any] = {
        "valid": False,
        "duration_sec": 0.0,
        "has_video": False,
        "has_audio": False,
        "size_mb": 0.0,
    }
    if not video_path.exists() or not video_path.is_file():
        return res
    sz = video_path.stat().st_size
    res["size_mb"] = sz / (1024.0 * 1024.0)
    if sz < 500_000:
        return res

    ff_flags = 0x00004000 if os.name == "nt" else 0
    ffprobe_bin = resolve_ffprobe()
    if ffprobe_bin:
        try:
            proc = subprocess.run(
                [
                    ffprobe_bin,
                    "-v", "error",
                    "-print_format", "json",
                    "-show_format",
                    "-show_streams",
                    str(video_path),
                ],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=20,
                creationflags=ff_flags,
            )
            if proc.returncode == 0 and proc.stdout.strip():
                meta = json.loads(proc.stdout)
                streams = meta.get("streams", []) or []
                fmt = meta.get("format", {}) or {}
                has_v = any(s.get("codec_type") == "video" for s in streams)
                has_a = any(s.get("codec_type") == "audio" for s in streams)
                dur = 0.0
                if fmt.get("duration"):
                    dur = float(fmt["duration"])
                else:
                    for s in streams:
                        if s.get("duration"):
                            dur = max(dur, float(s["duration"]))
                res["duration_sec"] = dur
                res["has_video"] = has_v
                res["has_audio"] = has_a
                res["valid"] = bool(has_v and has_a and dur > 10.0)
                return res
        except Exception:
            pass

    ffmpeg_bin = resolve_ffmpeg()
    try:
        proc = subprocess.run(
            [ffmpeg_bin, "-hide_banner", "-i", str(video_path)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=20,
            creationflags=ff_flags,
        )
        out = (proc.stderr or "") + "\n" + (proc.stdout or "")
        m_dur = re.search(r"Duration:\s*(\d{2}):(\d{2}):(\d{2}(?:\.\d+)?)", out)
        if m_dur:
            dur = int(m_dur.group(1)) * 3600 + int(m_dur.group(2)) * 60 + float(m_dur.group(3))
            has_v = bool(re.search(r"Stream\s+#\d+:\d+.*Video:", out))
            has_a = bool(re.search(r"Stream\s+#\d+:\d+.*Audio:", out))
            res["duration_sec"] = dur
            res["has_video"] = has_v
            res["has_audio"] = has_a
            res["valid"] = bool(has_v and has_a and dur > 10.0)
    except Exception:
        pass
    return res


def format_duration_hms(sec: float) -> str:
    s = max(0, int(round(sec)))
    h = s // 3600
    m = (s % 3600) // 60
    rem = s % 60
    if h > 0:
        return f"{h:02d}:{m:02d}:{rem:02d}"
    return f"{m:02d}:{rem:02d}"


def quick_file_fingerprint(path: Path) -> str:
    if not path.exists() or not path.is_file():
        return ""
    sz = path.stat().st_size
    h = hashlib.sha256()
    h.update(str(sz).encode("ascii"))
    try:
        with open(path, "rb") as fh:
            h.update(fh.read(65536))
            if sz > 131072:
                fh.seek(sz - 65536)
                h.update(fh.read(65536))
    except Exception:
        return ""
    return h.hexdigest()


# ==============================================================================
# ۵. پاکسازی یک‌باره (v6 Clean Purge) صوت‌ها، زیرنویس‌های فارسی و حافظه مسموم قبلی
# ==============================================================================
def purge_legacy_web_dubs_and_subtitles_once(cp_state: Dict[str, Any], force: bool = False) -> None:
    if cp_state.get("v6_reset_done") and not force:
        log_ok("[AUTO-RESUME v6.0] پاکسازی اولیه قبلاً انجام شده است؛ ادامه از چک‌پوینت تمیز v6.0...")
        return

    LIVE_MONITOR.update(item="PURGE_OLD_DUBS", stage="PURGE_OLD_DUBS", pct=10.0, detail="Purging legacy WAV/FA subs/memory...", force=True)
    log_info("شروع پاکسازی کامل صوت‌ها، زیرنویس‌های فارسی قبلی و حافظه ترجمه مسموم طراحی سایت...")

    removed_wav = 0
    removed_fa_sub = 0
    removed_cache = 0

    for leg_name in LEGACY_MEMORY_FILES + [MEMORY_FILE_NAME]:
        p = BASE_DIR / leg_name
        if p.exists():
            try:
                p.unlink(missing_ok=True)
            except Exception:
                pass

    global _WEB_MEMORY_CACHE
    with MEMORY_LOCK:
        _WEB_MEMORY_CACHE = {}

    if BASE_DIR.exists():
        for step_dir in BASE_DIR.glob("Step_*"):
            if not step_dir.is_dir():
                continue
            for d in list(step_dir.rglob("_dub_cache_*")):
                if d.is_dir():
                    shutil.rmtree(d, ignore_errors=True)
                    removed_cache += 1

            for tar_dir in list(step_dir.rglob("tarjome")):
                if tar_dir.is_dir() and "_ARCHIVE_EXTRA" not in tar_dir.parts:
                    for f in tar_dir.rglob("*"):
                        if f.is_file():
                            removed_fa_sub += 1
                    shutil.rmtree(tar_dir, ignore_errors=True)

            for f in list(step_dir.rglob("*")):
                if not f.is_file() or "_ARCHIVE_EXTRA" in f.parts:
                    continue
                low = f.name.lower()
                if low.endswith(".wav"):
                    f.unlink(missing_ok=True)
                    removed_wav += 1
                elif low.endswith((".fa.vtt", ".fa.srt", "_fa.vtt", "_fa.srt")) or "tarjome" in low:
                    f.unlink(missing_ok=True)
                    removed_fa_sub += 1

    cp_state["v6_reset_done"] = True
    cp_state["completed_steps"] = {}
    cp_state["reset_at"] = datetime.now().isoformat()
    save_web_checkpoint(cp_state)
    log_ok(
        f"پاکسازی اولیه v6.0 کامل شد: {removed_wav} فایل صوتی قدیمی، {removed_fa_sub} زیرنویس فارسی قدیمی و {removed_cache} پوشه کش حذف شدند."
    )


# ==============================================================================
# ۶. موتور نرمال‌سازی متن و گیت سخت‌گیرانه تایید زبان فارسی (ZERO English Leakage)
# ==============================================================================
_DIACRITICS_RX = re.compile(r"[\u064B-\u065F\u0670\u0640]")


def _strip_diacritics(text: str) -> str:
    return _DIACRITICS_RX.sub("", text or "")


def _transliterate_en_token(token: str) -> str:
    w = token.strip()
    if not w:
        return ""
    if (w.isupper() and len(w) <= 5) or (any(c.isdigit() for c in w) and len(w) <= 6):
        return " ".join(_EN_LETTER_MAP.get(ch, ch) for ch in w.lower() if ch.isalnum())

    low = w.lower()
    if low in PHONETIC_WEB_MAP:
        return PHONETIC_WEB_MAP[low]

    i, n = 0, len(low)
    out: List[str] = []
    if low[0] in "aeiou":
        out.append({"a": "اَ", "e": "اِ", "i": "ای", "o": "اُ", "u": "آ"}.get(low[0], "اَ"))
        i = 1
    while i < n:
        matched = False
        for dg, fa_rep in _G2P_DIGRAPHS:
            if low.startswith(dg, i):
                out.append(fa_rep)
                i += len(dg)
                matched = True
                break
        if matched:
            continue
        ch = low[i]
        if i + 1 < n and low[i + 1] == ch and ch not in "aeiou":
            i += 1
            continue
        if ch == "e" and i == n - 1 and n > 3:
            i += 1
            continue
        out.append(_G2P_CHARS.get(ch, ""))
        i += 1
    return "".join(out).strip() or w


def strip_double_parentheses(text: str) -> str:
    if not text:
        return ""
    cleaned = text
    for _ in range(3):
        cleaned = re.sub(r"\([^()]*\(\([\s\S]*?\)\)[^()]*\)", " ", cleaned)
        cleaned = re.sub(r"\(\([\s\S]*?\)\)", " ", cleaned)
        cleaned = re.sub(r"\(\s*[A-Za-z0-9_.\-+/#\s]{1,50}\s*\)", " ", cleaned)
        cleaned = re.sub(r"\(\s*\)", " ", cleaned)
    return re.sub(r"\s{2,}", " ", cleaned).strip()


def is_silent_cue(text: str) -> bool:
    if not text:
        return True
    cleaned = re.sub(r"\[[\s\S]*?\]|\([\s\S]*?\)|♪|♫|♬", "", text).strip()
    if not cleaned:
        return True
    if cleaned.lower() in {"music", "applause", "laughter", "silence", "موزیک", "موسیقی", "تشویق", "سکوت"}:
        return True
    return False


def is_untranslated_english_cue(text: str) -> bool:
    if not text or is_silent_cue(text):
        return False
    without_tech = strip_double_parentheses(text)
    fa_chars = len(re.findall(r"[\u0600-\u06FF]", _strip_diacritics(without_tech)))
    en_chars = len(re.findall(r"[A-Za-z]", without_tech))
    if fa_chars == 0 and en_chars >= 3:
        return True
    if en_chars > fa_chars and en_chars >= 10:
        return True
    return False


def _naive_g2p_fingerprint(en_text: str) -> str:
    toks = re.findall(r"[A-Za-z]+", en_text or "")
    return _strip_diacritics(" ".join(_transliterate_en_token(t) for t in toks)).replace(" ", "")


def is_verified_persian_translation(en_src: str, fa_cand: str) -> bool:
    """
    گیت سخت‌گیرانه تایید ترجمه واقعی فارسی (ضد متن انگلیسی و ضد آوانگاری جعلی).
    """
    if is_silent_cue(en_src):
        return True
    src_clean = strip_double_parentheses(en_src or "").strip()
    src_en_words = re.findall(r"[A-Za-z]{2,}", src_clean)
    if not src_en_words:
        return bool((fa_cand or "").strip())

    cand_clean = strip_double_parentheses(fa_cand or "").strip()
    if not cand_clean or cand_clean.lower() == src_clean.lower():
        return False

    cand_no_diac = _strip_diacritics(cand_clean)
    fa_chars = len(re.findall(r"[\u0600-\u06FF]", cand_no_diac))
    en_chars = len(re.findall(r"[A-Za-z]", cand_no_diac))
    total_alpha = fa_chars + en_chars
    if fa_chars < 2 or total_alpha == 0:
        return False

    fa_ratio = fa_chars / float(total_alpha)
    if len(src_en_words) >= 4:
        if fa_ratio < 0.55:
            return False
    else:
        if fa_ratio < 0.45 and en_chars > fa_chars:
            return False

    g2p_fp = _naive_g2p_fingerprint(src_clean)
    cand_fp = re.sub(r"[^\u0600-\u06FF]", "", cand_no_diac)
    if len(src_en_words) >= 3 and g2p_fp and cand_fp == g2p_fp:
        return False

    if len(src_en_words) >= 7:
        fa_words = set(re.findall(r"[\u0600-\u06FF\u200c]+", cand_no_diac))
        if not (fa_words & _PERSIAN_COMMON_WORDS):
            if g2p_fp and cand_fp:
                overlap = sum(1 for a, b in zip(cand_fp, g2p_fp) if a == b)
                if overlap / float(max(1, max(len(cand_fp), len(g2p_fp)))) > 0.72:
                    return False

    return True


def normalize_persian_for_tts(text: str) -> str:
    out = strip_double_parentheses(text)
    out = re.sub(r"\[[^\]]*\]", " ", out)
    out = re.sub(r"<[^>]+>", " ", out)

    def _replace_dotted(m: re.Match) -> str:
        full_tok = m.group(0).lower()
        if full_tok in PHONETIC_WEB_MAP:
            return PHONETIC_WEB_MAP[full_tok]
        stem, ext = m.group(1), m.group(2)
        s_fa = PHONETIC_WEB_MAP.get(stem.lower(), _transliterate_en_token(stem))
        e_fa = PHONETIC_WEB_MAP.get(ext.lower(), _transliterate_en_token(ext))
        return f"{s_fa} دات {e_fa}"

    out = re.sub(
        r"\b([A-Za-z0-9_-]+)\.(html|css|js|jsx|ts|tsx|php|py|sql|json|yml|yaml|md|env|sh|conf|xml)\b",
        _replace_dotted,
        out,
        flags=re.IGNORECASE,
    )
    out = _WEB_PHONETIC_REGEX.sub(lambda m: PHONETIC_WEB_MAP.get(m.group(0).lower(), m.group(0)), out)
    out = re.sub(r"[A-Za-z]{2,}", lambda m: _transliterate_en_token(m.group(0)), out)
    out = re.sub(
        r"(?<![A-Za-z])([A-Za-z])(?![A-Za-z])",
        lambda m: _EN_LETTER_MAP.get(m.group(1).lower(), m.group(1)),
        out,
    )
    out = out.replace("ي", "ی").replace("ك", "ک")
    for bare_fa, vowelized_fa in PERSIAN_HOMOGRAPH_DIACRITICS.items():
        out = re.sub(rf"(?<![\u0600-\u06FF]){re.escape(bare_fa)}(?![\u0600-\u06FF])", vowelized_fa, out)
    out = re.sub(r"[()\[\]{}\"'`«»]", " ", out)
    return re.sub(r"\s+", " ", out).strip()


# ==============================================================================
# ۷. پردازش زیرنویس و موتور ترجمه واقعی فارسی (POST + Multi-Backend + Gate)
# ==============================================================================
class SubtitleCue:
    def __init__(self, index: int, start_ms: int, end_ms: int, text: str, translated_text: str = "") -> None:
        self.index = index
        self.start_ms = start_ms
        self.end_ms = end_ms
        self.text = text
        self.translated_text = translated_text or ""


def parse_timestamp_to_ms(ts: str) -> int:
    ts = ts.strip().replace(",", ".")
    parts = ts.split(":")
    try:
        if len(parts) == 3:
            h, m, s = int(parts[0]), int(parts[1]), float(parts[2])
        elif len(parts) == 2:
            h, m, s = 0, int(parts[0]), float(parts[1])
        else:
            return 0
        return int(round((h * 3600 + m * 60 + s) * 1000))
    except Exception:
        return 0


def format_ms_to_vtt_timestamp(ms: int) -> str:
    ms = max(0, int(ms))
    h = ms // 3600000
    rem = ms % 3600000
    m = rem // 60000
    rem = rem % 60000
    s = rem // 1000
    millis = rem % 1000
    return f"{h:02d}:{m:02d}:{s:02d}.{millis:03d}"


def format_ms_to_srt_timestamp(ms: int) -> str:
    return format_ms_to_vtt_timestamp(ms).replace(".", ",")


def merge_boundary_word_overlap(prev_text: str, curr_text: str) -> str:
    p_clean = prev_text.strip()
    c_clean = curr_text.strip()
    if not p_clean:
        return c_clean
    if not c_clean:
        return p_clean
    p_words = p_clean.split()
    c_words = c_clean.split()
    max_k = min(4, len(p_words), len(c_words))
    overlap = 0
    for k in range(max_k, 0, -1):
        p_slice = [re.sub(r"[^\w\u0600-\u06FF]", "", w).lower() for w in p_words[-k:]]
        c_slice = [re.sub(r"[^\w\u0600-\u06FF]", "", w).lower() for w in c_words[:k]]
        if p_slice == c_slice and any(p_slice):
            overlap = k
            break
    if overlap > 0:
        return " ".join(p_words + c_words[overlap:])
    return f"{p_clean} {c_clean}"


def parse_and_optimize_subtitles(sub_file: Path, is_already_translated: bool = False) -> List[SubtitleCue]:
    if not sub_file.exists():
        return []
    lines = sub_file.read_text(encoding="utf-8", errors="ignore").splitlines()
    raw_cues: List[SubtitleCue] = []
    arrow = re.compile(r"((?:\d{1,2}:)?\d{2}:\d{2}[\.,]\d{1,3})\s*-->\s*((?:\d{1,2}:)?\d{2}:\d{2}[\.,]\d{1,3})")

    i, n = 0, len(lines)
    while i < n:
        m = arrow.search(lines[i].strip())
        if m:
            s_ms = parse_timestamp_to_ms(m.group(1))
            e_ms = parse_timestamp_to_ms(m.group(2))
            i += 1
            buf: List[str] = []
            while i < n and lines[i].strip() != "" and not arrow.search(lines[i]):
                line_s = lines[i].strip()
                if not line_s.startswith(("WEBVTT", "Kind:", "Language:", "NOTE")):
                    t = re.sub(r"<[^>]+>", "", line_s)
                    t = re.sub(r"\{[^}]*\}", "", t)
                    t = t.replace("&nbsp;", " ").replace("&amp;", "&").replace("&gt;", ">").replace("&lt;", "<")
                    t = re.sub(r"\s+", " ", t).strip()
                    if t and not t.isdigit():
                        if not buf or t.lower() != buf[-1].lower():
                            buf.append(t)
                i += 1
            merged_txt = strip_double_parentheses(" ".join(buf).strip())
            if merged_txt and e_ms > s_ms:
                raw_cues.append(
                    SubtitleCue(
                        len(raw_cues) + 1,
                        s_ms,
                        e_ms,
                        merged_txt,
                        merged_txt if is_already_translated else "",
                    )
                )
        else:
            i += 1

    deduped: List[SubtitleCue] = []
    for cue in raw_cues:
        if (cue.end_ms - cue.start_ms) < 80 and deduped:
            continue
        if deduped:
            prev = deduped[-1]
            c_low = cue.text.lower()
            p_low = prev.text.lower()
            if c_low == p_low or c_low in p_low:
                prev.end_ms = max(prev.end_ms, cue.end_ms)
                continue
            if c_low.startswith(p_low):
                prev.text = cue.text
                if is_already_translated:
                    prev.translated_text = cue.text
                prev.end_ms = max(prev.end_ms, cue.end_ms)
                continue
        deduped.append(cue)

    compacted: List[SubtitleCue] = []
    endings = (".", "?", "!", "؟", "؛", ":", ";")
    for cue in deduped:
        if compacted:
            prev = compacted[-1]
            gap_ms = max(0, cue.start_ms - prev.end_ms)
            merged_cand = merge_boundary_word_overlap(prev.text, cue.text)
            if gap_ms <= 1000 and len(merged_cand) <= 200 and not prev.text.endswith(endings):
                prev.text = merged_cand
                if is_already_translated:
                    prev.translated_text = merged_cand
                prev.end_ms = max(prev.end_ms, cue.end_ms)
                continue
        compacted.append(cue)

    for idx, c in enumerate(compacted, 1):
        c.index = idx
    return compacted


_KEY_IDX = 0
_KEY_LOCK = threading.Lock()


def _google_translate_post(text: str, timeout: float = 12.0) -> Optional[str]:
    try:
        url = "https://translate.googleapis.com/translate_a/single?client=gtx&sl=en&tl=fa&dt=t"
        body = urllib.parse.urlencode({"q": text}).encode("utf-8")
        req = urllib.request.Request(
            url,
            data=body,
            headers={
                "Content-Type": "application/x-www-form-urlencoded; charset=utf-8",
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
            },
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            arr = json.loads(resp.read().decode("utf-8"))
            if isinstance(arr, list) and arr and isinstance(arr[0], list):
                trans = "".join([seg[0] for seg in arr[0] if seg and seg[0]]).strip()
                if trans:
                    return trans.replace("ي", "ی").replace("ك", "ک")
    except Exception:
        pass
    return None


def _google_clients5_post(text: str, timeout: float = 12.0) -> Optional[str]:
    try:
        url = "https://clients5.google.com/translate_a/t?client=dict-chrome-ex&sl=en&tl=fa"
        body = urllib.parse.urlencode({"q": text}).encode("utf-8")
        req = urllib.request.Request(
            url,
            data=body,
            headers={
                "Content-Type": "application/x-www-form-urlencoded; charset=utf-8",
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/126.0.0.0",
            },
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            if isinstance(data, list) and data:
                first = data[0]
                if isinstance(first, list) and first:
                    trans = str(first[0]).strip()
                elif isinstance(first, str):
                    trans = first.strip()
                else:
                    trans = ""
                if trans:
                    return trans.replace("ي", "ی").replace("ك", "ک")
    except Exception:
        pass
    return None


def _deep_translator_single(text: str) -> Optional[str]:
    if _DeepGoogleTranslator is None:
        return None
    try:
        res = _DeepGoogleTranslator(source="en", target="fa").translate(text)
        if isinstance(res, str) and res.strip():
            return res.strip().replace("ي", "ی").replace("ك", "ک")
    except Exception:
        pass
    return None


def _gemini_translate_single(text: str) -> Optional[str]:
    global _KEY_IDX
    for _ in range(len(API_KEYS)):
        with _KEY_LOCK:
            key = API_KEYS[_KEY_IDX % len(API_KEYS)].strip()
            model = TRANSLATION_MODELS[_KEY_IDX % len(TRANSLATION_MODELS)]
            _KEY_IDX += 1
        if not key:
            continue
        try:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={urllib.parse.quote(key)}"
            prompt = (
                "Translate the following web development lecture subtitle line into natural, fluent Persian (Farsi) for voiceover.\n"
                "Rules: Translate the full meaning into real Persian. Do NOT transliterate English sentences into Persian letters. Do NOT use ((...)). Return ONLY the Persian translation:\n\n"
                f"{text}"
            )
            payload = json.dumps(
                {
                    "contents": [{"parts": [{"text": prompt}]}],
                    "generationConfig": {"temperature": 0.15, "maxOutputTokens": 300},
                }
            ).encode("utf-8")
            req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=15.0) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                cand = (
                    data.get("candidates", [{}])[0]
                    .get("content", {})
                    .get("parts", [{}])[0]
                    .get("text", "")
                    .strip()
                )
                cand = strip_double_parentheses(cand).replace("ي", "ی").replace("ك", "ک")
                if cand and is_verified_persian_translation(text, cand):
                    return cand
        except Exception:
            continue
    return None


def translate_single_verified_fa(text: str) -> Optional[str]:
    clean_in = strip_double_parentheses(text).strip()
    if not clean_in or is_silent_cue(clean_in):
        return ""
    backends = [_google_translate_post, _google_clients5_post, _deep_translator_single, _gemini_translate_single]
    for attempt in range(3):
        for fn in backends:
            cand = fn(clean_in)
            if cand:
                cand = strip_double_parentheses(cand)
                if is_verified_persian_translation(clean_in, cand):
                    return cand
        if attempt == 0:
            time.sleep(0.8 + random.uniform(0.1, 0.5))
        else:
            wait_for_internet()
            time.sleep(2.0 * attempt + random.uniform(0.2, 0.8))
    return None


def _parse_tagged_batch_output(raw_out: str, count: int) -> Optional[List[str]]:
    results: Dict[int, str] = {}
    matches = list(re.finditer(r"\[\[\s*(\d+)\s*\]\]", raw_out))
    if len(matches) >= count:
        for i, m in enumerate(matches):
            idx = int(m.group(1))
            start = m.end()
            end = matches[i + 1].start() if i + 1 < len(matches) else len(raw_out)
            val = strip_double_parentheses(raw_out[start:end].strip())
            if 0 <= idx < count and val:
                results[idx] = val
        if len(results) == count:
            return [results[i] for i in range(count)]

    lines = [strip_double_parentheses(l.strip()) for l in raw_out.splitlines() if l.strip()]
    if len(lines) == count:
        return [re.sub(r"^\[\[\s*\d+\s*\]\]\s*", "", l).strip() for l in lines]
    return None


def translate_batch_verified_fa(texts: List[str]) -> List[Optional[str]]:
    if not texts:
        return []
    tagged = "\n".join(f"[[{i}]] {strip_double_parentheses(t)}" for i, t in enumerate(texts))
    parsed: Optional[List[str]] = None

    for backend in (_google_translate_post, _google_clients5_post):
        raw_fa = backend(tagged, timeout=14.0)
        if raw_fa:
            cand_list = _parse_tagged_batch_output(raw_fa, len(texts))
            if cand_list and len(cand_list) == len(texts):
                parsed = cand_list
                break
        time.sleep(0.25)

    out: List[Optional[str]] = [None] * len(texts)
    for i, src in enumerate(texts):
        if is_silent_cue(src):
            out[i] = ""
            continue
        if parsed and i < len(parsed) and is_verified_persian_translation(src, parsed[i]):
            out[i] = parsed[i]
        else:
            out[i] = translate_single_verified_fa(src)
    return out


def _get_web_translation_memory() -> Tuple[Path, Dict[str, str]]:
    global _WEB_MEMORY_CACHE
    mem_path = BASE_DIR / MEMORY_FILE_NAME
    with MEMORY_LOCK:
        if _WEB_MEMORY_CACHE is None:
            loaded: Dict[str, str] = {}
            if mem_path.exists():
                try:
                    data = json.loads(mem_path.read_text(encoding="utf-8"))
                    if isinstance(data, dict):
                        for k, v in data.items():
                            if isinstance(k, str) and isinstance(v, str) and is_verified_persian_translation(k, v):
                                loaded[k] = v
                except Exception:
                    loaded = {}
            _WEB_MEMORY_CACHE = loaded
        return mem_path, _WEB_MEMORY_CACHE


def _flush_web_translation_memory() -> None:
    mem_path = BASE_DIR / MEMORY_FILE_NAME
    tmp_m = mem_path.with_suffix(".tmp.json")
    with MEMORY_LOCK:
        if not _WEB_MEMORY_CACHE:
            return
        try:
            mem_path.parent.mkdir(parents=True, exist_ok=True)
            tmp_m.write_text(json.dumps(_WEB_MEMORY_CACHE, ensure_ascii=False), encoding="utf-8")
            tmp_m.replace(mem_path)
        except Exception:
            tmp_m.unlink(missing_ok=True)


def _chunk_indices_by_chars(cues: List[SubtitleCue], indices: List[int], max_items: int = 8, max_chars: int = 1050) -> List[List[int]]:
    batches: List[List[int]] = []
    cur: List[int] = []
    cur_len = 0
    for idx in indices:
        t_len = len(cues[idx].text) + 12
        if cur and (len(cur) >= max_items or cur_len + t_len > max_chars):
            batches.append(cur)
            cur = []
            cur_len = 0
        cur.append(idx)
        cur_len += t_len
    if cur:
        batches.append(cur)
    return batches


def audit_cues_persian_quality(cues: List[SubtitleCue]) -> Tuple[float, List[int]]:
    voiced = 0
    bad_indices: List[int] = []
    for i, c in enumerate(cues):
        if is_silent_cue(c.text):
            continue
        voiced += 1
        if not c.translated_text or not is_verified_persian_translation(c.text, c.translated_text):
            bad_indices.append(i)
    if voiced == 0:
        return 1.0, []
    return (voiced - len(bad_indices)) / float(voiced), bad_indices


def translate_sub_to_verified_fa_srt(en_sub: Path, fa_srt_dest: Path, label: str) -> Tuple[List[SubtitleCue], float]:
    cues = parse_and_optimize_subtitles(en_sub, is_already_translated=False)
    if not cues:
        return [], 0.0

    if fa_srt_dest.exists() and fa_srt_dest.stat().st_size > 1000:
        existing = parse_and_optimize_subtitles(fa_srt_dest, is_already_translated=True)
        if existing and len(existing) >= max(5, int(len(cues) * 0.7)):
            ok_cnt = sum(
                1 for c in existing
                if not is_silent_cue(c.text) and not is_untranslated_english_cue(c.translated_text or c.text)
            )
            voiced_cnt = sum(1 for c in existing if not is_silent_cue(c.text))
            if voiced_cnt > 0 and (ok_cnt / float(voiced_cnt)) >= 0.95:
                return existing, (ok_cnt / float(voiced_cnt))

    _, memory = _get_web_translation_memory()
    untranslated_idxs: List[int] = []
    with MEMORY_LOCK:
        for i, c in enumerate(cues):
            if is_silent_cue(c.text):
                c.translated_text = ""
                continue
            key = c.text.strip().lower()
            cached = memory.get(key)
            if cached and is_verified_persian_translation(c.text, cached):
                c.translated_text = cached
            else:
                untranslated_idxs.append(i)

    if untranslated_idxs:
        total_tr = len(untranslated_idxs)
        cached_tr = len(cues) - total_tr
        log_info(f"ترجمه واقعی فارسی برای {label} ({total_tr} خط جدید | {cached_tr} از حافظه تمیز)...")
        LIVE_MONITOR.update(item=label, stage="TRANSLATE_FA", pct=0.0, detail=f"0/{total_tr} lines", force=True)
        batches = _chunk_indices_by_chars(cues, untranslated_idxs, max_items=8, max_chars=1050)
        done_lines = 0
        t0 = time.time()
        tr_lock = threading.Lock()

        def _tr_worker(b_idxs: List[int]) -> None:
            nonlocal done_lines
            wait_for_internet()
            raw_lines = [cues[idx].text for idx in b_idxs]
            fa_lines = translate_batch_verified_fa(raw_lines)
            with MEMORY_LOCK:
                for loc_i, cue_idx in enumerate(b_idxs):
                    fa_val = fa_lines[loc_i] if loc_i < len(fa_lines) else None
                    if fa_val and is_verified_persian_translation(cues[cue_idx].text, fa_val):
                        cues[cue_idx].translated_text = fa_val
                        memory[cues[cue_idx].text.strip().lower()] = fa_val
            with tr_lock:
                done_lines += len(b_idxs)
                cur_done = done_lines
            tr_pct = (cur_done / float(max(1, total_tr))) * 100.0
            spd = cur_done / max(0.1, time.time() - t0)
            eta = int(max(0, total_tr - cur_done) / spd) if spd > 0.05 else 0
            LIVE_MONITOR.update(
                item=label,
                stage="TRANSLATE_FA",
                pct=tr_pct,
                detail=f"{cur_done}/{total_tr} lines | {spd:4.1f} l/s | ETA {eta//60:02d}:{eta%60:02d}",
                force=(cur_done >= total_tr),
            )

        with concurrent.futures.ThreadPoolExecutor(max_workers=TRANSLATION_CONCURRENCY) as pool:
            list(pool.map(_tr_worker, batches))
        _flush_web_translation_memory()

    ok_ratio, bad_idxs = audit_cues_persian_quality(cues)
    if bad_idxs:
        log_warn(f"[{label}] گیت فارسی {len(bad_idxs)} خط نامعتبر یافت؛ تلاش مجدد اختصاصی...")
        for bi in bad_idxs:
            fixed = translate_single_verified_fa(cues[bi].text)
            if fixed and is_verified_persian_translation(cues[bi].text, fixed):
                cues[bi].translated_text = fixed
                with MEMORY_LOCK:
                    memory[cues[bi].text.strip().lower()] = fixed
        _flush_web_translation_memory()
        ok_ratio, bad_idxs = audit_cues_persian_quality(cues)

    if ok_ratio < 0.85:
        log_err(f"[{label}] نسبت ترجمه فارسی واقعی فقط {ok_ratio*100:.1f}% شد (< 85%). از ساخت صوت خراب جلوگیری شد!")
        return cues, ok_ratio

    srt_blocks = [
        f"{c.index}\n{format_ms_to_srt_timestamp(c.start_ms)} --> {format_ms_to_srt_timestamp(c.end_ms)}\n{c.translated_text}\n"
        for c in cues
        if c.translated_text
    ]
    fa_srt_dest.parent.mkdir(parents=True, exist_ok=True)
    tmp_s = fa_srt_dest.with_suffix(".tmp.srt")
    tmp_s.write_text("\n".join(srt_blocks), encoding="utf-8-sig")
    tmp_s.replace(fa_srt_dest)
    log_ok(f"زیرنویس فارسی تاییدشده ({ok_ratio*100:.1f}% فارسی واقعی) ذخیره شد: {fa_srt_dest.name}")
    return cues, ok_ratio


# ==============================================================================
# ۸. موتور صوتی استودیویی Farsi Dub Studio (12x Edge-TTS + NumPy WSOLA)
# ==============================================================================
def is_valid_voiced_wav(wav_path: Path, min_rms: float = 42.0, quick: bool = False) -> bool:
    if not wav_path.exists() or wav_path.stat().st_size <= 800:
        return False
    try:
        if quick:
            with open(wav_path, "rb") as fh:
                hdr = fh.read(16)
                return len(hdr) >= 12 and hdr[:4] == b"RIFF" and hdr[8:12] == b"WAVE"
        with wave.open(str(wav_path), "rb") as wf:
            frames = wf.getnframes()
            if frames <= 120:
                return False
            raw = wf.readframes(frames)
            cnt = len(raw) // 2
            if cnt == 0:
                return False
            samples = struct.unpack(f"<{cnt}h", raw[: cnt * 2])
            step = max(1, cnt // 400)
            sub = samples[::step]
            rms = math.sqrt(sum(float(s) * float(s) for s in sub) / max(1, len(sub)))
            return rms >= min_rms
    except Exception:
        return False


def is_valid_cached_mp3(mp3_path: Path) -> bool:
    try:
        return mp3_path.exists() and mp3_path.stat().st_size > 350
    except Exception:
        return False


def time_stretch_wsola_pcm16(samples: array.array, speed_ratio: float, sample_rate: int = DUB_SAMPLE_RATE) -> array.array:
    in_len = len(samples)
    if in_len == 0 or abs(speed_ratio - 1.0) < 0.03:
        return array.array("h", samples)
    speed_ratio = max(1.0, min(1.38, float(speed_ratio)))
    win_size = int(sample_rate * 0.030)
    if win_size % 2 != 0:
        win_size += 1
    half_win = win_size // 2
    search_tol = int(sample_rate * 0.012)
    if in_len <= win_size * 2:
        return array.array("h", samples)

    out_len = max(win_size, int(round(in_len / speed_ratio)))

    if _np is not None:
        arr_in = _np.frombuffer(samples, dtype=_np.int16).astype(_np.float64)
        out_buf = _np.zeros(out_len + win_size + 16, dtype=_np.float64)
        norm_buf = _np.zeros(out_len + win_size + 16, dtype=_np.float64)
        hann = 0.5 * (1.0 - _np.cos(2.0 * _np.pi * _np.arange(win_size, dtype=_np.float64) / float(win_size)))

        in_pos = 0.0
        out_pos = 0
        prev_chosen_end = -1
        step_k = 4

        while out_pos + win_size < out_len and int(in_pos) + win_size < in_len:
            center = int(round(in_pos))
            best_pos = center
            if prev_chosen_end > 0 and 0 <= prev_chosen_end + half_win < in_len:
                s_min = max(0, center - search_tol)
                s_max = min(in_len - win_size - 1, center + search_tol)
                if s_max > s_min:
                    ref = arr_in[prev_chosen_end : prev_chosen_end + half_win : step_k]
                    cands = list(range(s_min, s_max + 1, 2))
                    idx_grid = _np.arange(0, half_win, step_k)[None, :] + _np.asarray(cands)[:, None]
                    corrs = arr_in[idx_grid] @ ref
                    best_pos = cands[int(_np.argmax(corrs))]

            best_pos = max(0, min(in_len - win_size, best_pos))
            out_buf[out_pos : out_pos + win_size] += arr_in[best_pos : best_pos + win_size] * hann
            norm_buf[out_pos : out_pos + win_size] += hann
            prev_chosen_end = best_pos + half_win
            out_pos += half_win
            in_pos += half_win * speed_ratio

        ob = out_buf[:out_len]
        nb = norm_buf[:out_len]
        vals = _np.where(nb > 1e-4, ob / nb, ob)
        vals = _np.clip(_np.rint(vals), -32768, 32767).astype(_np.int16)
        fade_len = min(int(sample_rate * 0.004), out_len // 8)
        if fade_len > 0:
            gains = _np.arange(fade_len, dtype=_np.float64) / float(max(1, fade_len))
            vals[:fade_len] = _np.rint(vals[:fade_len].astype(_np.float64) * gains).astype(_np.int16)
            vals[out_len - fade_len : out_len] = _np.rint(
                vals[out_len - fade_len : out_len].astype(_np.float64) * gains[::-1]
            ).astype(_np.int16)
        res = array.array("h")
        res.frombytes(vals.tobytes())
        return res

    f_samples = [float(x) for x in samples]
    out_buf = [0.0] * (out_len + win_size + 16)
    norm_buf = [0.0] * (out_len + win_size + 16)
    hann = [0.5 * (1.0 - math.cos(2.0 * math.pi * k / float(win_size))) for k in range(win_size)]

    in_pos = 0.0
    out_pos = 0
    prev_chosen_end = -1
    step_k = 4

    while out_pos + win_size < out_len and int(in_pos) + win_size < in_len:
        center = int(round(in_pos))
        best_pos = center
        if prev_chosen_end > 0 and 0 <= prev_chosen_end + half_win < in_len:
            s_min = max(0, center - search_tol)
            s_max = min(in_len - win_size - 1, center + search_tol)
            if s_max > s_min:
                best_corr = -1e30
                ref_slice = f_samples[prev_chosen_end : prev_chosen_end + half_win : step_k]
                for cand in range(s_min, s_max + 1, 2):
                    corr = sum(map(mul, ref_slice, f_samples[cand : cand + half_win : step_k]))
                    if corr > best_corr:
                        best_corr = corr
                        best_pos = cand

        best_pos = max(0, min(in_len - win_size, best_pos))
        seg_slice = f_samples[best_pos : best_pos + win_size]
        for k in range(win_size):
            w = hann[k]
            out_buf[out_pos + k] += seg_slice[k] * w
            norm_buf[out_pos + k] += w

        prev_chosen_end = best_pos + half_win
        out_pos += half_win
        in_pos += half_win * speed_ratio

    result = array.array("h", [0] * out_len)
    for i in range(out_len):
        nv = norm_buf[i]
        val = out_buf[i] / nv if nv > 1e-4 else out_buf[i]
        result[i] = max(-32768, min(32767, int(round(val))))
    fade_len = min(int(sample_rate * 0.004), out_len // 8)
    for i in range(fade_len):
        gain = float(i) / float(max(1, fade_len))
        result[i] = int(round(result[i] * gain))
        result[out_len - 1 - i] = int(round(result[out_len - 1 - i] * gain))
    return result


async def _synthesize_cues_12x(
    tasks: List[Tuple[int, str, Path, Path]],
    label: str,
    total_voiced: int = 0,
    already_cached: int = 0,
) -> None:
    if not tasks:
        return
    try:
        import edge_tts  # type: ignore
        has_edge = True
    except ImportError:
        has_edge = False

    ff_flags = 0x00004000 if os.name == "nt" else 0
    sem = asyncio.Semaphore(BATCH_CONCURRENCY)
    total_all = total_voiced if total_voiced >= len(tasks) else len(tasks)
    done_all = already_cached
    t0 = time.time()

    async def _worker(cue_idx: int, spoken_txt: str, mp3_p: Path, wav_p: Path) -> None:
        nonlocal done_all
        if is_valid_voiced_wav(wav_p, quick=True) or is_valid_cached_mp3(mp3_p):
            done_all += 1
            return
        tmp_mp3 = mp3_p.with_suffix(".tmp.mp3")
        async with sem:
            for attempt in range(5):
                try:
                    tmp_mp3.unlink(missing_ok=True)
                    if has_edge:
                        comm = edge_tts.Communicate(spoken_txt, EDGE_TTS_VOICE, rate="+0%")
                        await asyncio.wait_for(comm.save(str(tmp_mp3)), timeout=20.0)
                    else:
                        proc = await asyncio.create_subprocess_exec(
                            sys.executable, "-m", "edge_tts",
                            "--voice", EDGE_TTS_VOICE,
                            "--rate=+0%",
                            "--text", spoken_txt,
                            "--write-media", str(tmp_mp3),
                            stdout=asyncio.subprocess.DEVNULL,
                            stderr=asyncio.subprocess.DEVNULL,
                            creationflags=ff_flags,
                        )
                        await asyncio.wait_for(proc.communicate(), timeout=20.0)

                    if tmp_mp3.exists() and tmp_mp3.stat().st_size > 350:
                        tmp_mp3.replace(mp3_p)
                        break
                except Exception:
                    tmp_mp3.unlink(missing_ok=True)
                    if attempt >= 2 and not await asyncio.to_thread(check_internet_connection):
                        await asyncio.to_thread(wait_for_internet)
                    else:
                        await asyncio.sleep(1.5 * (attempt + 1))

            done_all += 1
            if done_all % 8 == 0 or done_all >= total_all:
                pct = (done_all / float(max(1, total_all))) * 100.0
                elapsed = max(0.1, time.time() - t0)
                newly_done = max(0, done_all - already_cached)
                spd = newly_done / elapsed
                eta = int(max(0, total_all - done_all) / spd) if spd > 0.05 else 0
                LIVE_MONITOR.update(
                    item=label,
                    stage="TTS_12X",
                    pct=pct,
                    detail=f"{done_all}/{total_all} cues (Cached:{already_cached}) | {spd:4.1f}/s | ETA {eta//60:02d}:{eta%60:02d}",
                    force=(done_all >= total_all),
                )

    LIVE_MONITOR.update(
        item=label,
        stage="TTS_12X",
        pct=(done_all / float(max(1, total_all))) * 100.0,
        detail=f"{done_all}/{total_all} cues (Cached:{already_cached})",
        force=True,
    )
    await asyncio.gather(*(_worker(idx, txt, m_p, w_p) for idx, txt, m_p, w_p in tasks))


def convert_cached_mp3s_to_wav_parallel(cache_dir: Path, label: str = "") -> None:
    if not cache_dir.exists():
        return
    mp3s = sorted(p for p in cache_dir.glob("seg_*.mp3") if not p.name.endswith(".tmp.mp3") and p.stat().st_size > 350)
    pending = [(m, m.with_suffix(".wav")) for m in mp3s if not is_valid_voiced_wav(m.with_suffix(".wav"), quick=True)]
    if not pending:
        return
    ffmpeg_bin = resolve_ffmpeg()
    ff_flags = 0x00004000 if os.name == "nt" else 0
    workers = min(max(4, (os.cpu_count() or 4)), 12)
    done_c = 0
    c_lock = threading.Lock()
    tot_c = len(pending)

    def _conv(pair: Tuple[Path, Path]) -> None:
        nonlocal done_c
        m_p, w_p = pair
        tmp_w = w_p.with_suffix(".tmp.wav")
        try:
            subprocess.run(
                [ffmpeg_bin, "-threads", "1", "-y", "-i", str(m_p), "-ac", "1", "-ar", str(DUB_SAMPLE_RATE), "-sample_fmt", "s16", str(tmp_w)],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                check=False,
                timeout=14,
                creationflags=ff_flags,
            )
            if tmp_w.exists() and tmp_w.stat().st_size > 1000:
                tmp_w.replace(w_p)
                m_p.unlink(missing_ok=True)
        finally:
            tmp_w.unlink(missing_ok=True)
            with c_lock:
                done_c += 1
                n_now = done_c
            if n_now % 20 == 0 or n_now == tot_c:
                LIVE_MONITOR.update(item=label, stage="OFFLINE_WAV", pct=(n_now / float(tot_c)) * 100.0, detail=f"Decoded {n_now}/{tot_c}", force=(n_now == tot_c))

    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(_conv, pending))


def cache_cues_mp3_12x_only(cues: List[SubtitleCue], dest_wav: Path, cache_dir: Path, label: str) -> bool:
    if not cues:
        return False
    if dest_wav.exists() and is_valid_voiced_wav(dest_wav, min_rms=35.0):
        return True

    cache_dir.mkdir(parents=True, exist_ok=True)
    for stale in list(cache_dir.glob("*.tmp.mp3")) + list(cache_dir.glob("*.tmp.wav")):
        stale.unlink(missing_ok=True)

    tasks: List[Tuple[int, str, Path, Path]] = []
    cached_cnt = 0
    total_voiced = 0
    for cue in cues:
        fa_t = (cue.translated_text or "").strip()
        if not fa_t or is_silent_cue(fa_t) or is_untranslated_english_cue(fa_t):
            continue
        spoken = normalize_persian_for_tts(fa_t)
        if not spoken:
            continue
        total_voiced += 1
        wav_p = cache_dir / f"seg_{cue.index:05d}.wav"
        mp3_p = cache_dir / f"seg_{cue.index:05d}.mp3"
        if is_valid_voiced_wav(wav_p, quick=True) or is_valid_cached_mp3(mp3_p):
            cached_cnt += 1
        else:
            tasks.append((cue.index, spoken, mp3_p, wav_p))

    if total_voiced == 0:
        log_err(f"[{label}] هیچ خط فارسی تاییدشده‌ای برای تولید صوت وجود ندارد!")
        return False

    if tasks:
        try:
            asyncio.run(_synthesize_cues_12x(tasks, label, total_voiced=total_voiced, already_cached=cached_cnt))
        except RuntimeError:
            loop = asyncio.new_event_loop()
            try:
                loop.run_until_complete(_synthesize_cues_12x(tasks, label, total_voiced=total_voiced, already_cached=cached_cnt))
            finally:
                loop.close()
    return True


def stitch_cached_cues_to_wav_offline(cues: List[SubtitleCue], dest_wav: Path, cache_dir: Path, label: str) -> bool:
    if not cues:
        return False
    if dest_wav.exists() and is_valid_voiced_wav(dest_wav, min_rms=35.0):
        return True

    convert_cached_mp3s_to_wav_parallel(cache_dir, label)

    total_duration_ms = max(c.end_ms for c in cues) + 2000
    total_samples = int((total_duration_ms / 1000.0) * DUB_SAMPLE_RATE)
    master_timeline = array.array("h", [0]) * total_samples

    sorted_cues = sorted(cues, key=lambda c: c.start_ms)
    total_cues = len(sorted_cues)
    placed = 0
    LIVE_MONITOR.update(item=label, stage="WSOLA_STITCH", pct=0.0, detail=f"0/{total_cues} cues", force=True)
    for idx_c, cue in enumerate(sorted_cues):
        if idx_c > 0 and (idx_c % max(1, total_cues // 6) == 0 or idx_c + 1 == total_cues):
            st_pct = ((idx_c + 1) / float(max(1, total_cues))) * 100.0
            LIVE_MONITOR.update(item=label, stage="WSOLA_STITCH", pct=st_pct, detail=f"{idx_c+1}/{total_cues} cues stitched")
        wav_p = cache_dir / f"seg_{cue.index:05d}.wav"
        if not wav_p.exists() or wav_p.stat().st_size <= 200:
            continue
        try:
            with wave.open(str(wav_p), "rb") as wf:
                seg = array.array("h")
                seg.frombytes(wf.readframes(wf.getnframes()))
        except Exception:
            continue

        next_start = sorted_cues[idx_c + 1].start_ms if idx_c + 1 < len(sorted_cues) else total_duration_ms
        allowed_ms = max(350, min(cue.end_ms - cue.start_ms + 300, next_start - cue.start_ms - 40))
        slot_samples = int((allowed_ms / 1000.0) * DUB_SAMPLE_RATE)
        if len(seg) > slot_samples and slot_samples > 100:
            ratio = min(1.35, len(seg) / float(slot_samples))
            fitted = time_stretch_wsola_pcm16(seg, ratio, DUB_SAMPLE_RATE)
        else:
            fitted = seg

        start_idx = int((cue.start_ms / 1000.0) * DUB_SAMPLE_RATE)
        copy_len = min(len(fitted), total_samples - start_idx)
        if copy_len > 0:
            master_timeline[start_idx : start_idx + copy_len] = fitted[:copy_len]
            placed += 1

    dest_wav.parent.mkdir(parents=True, exist_ok=True)
    tmp_wav = dest_wav.with_suffix(".tmp.wav")
    try:
        with wave.open(str(tmp_wav), "wb") as out_wf:
            out_wf.setnchannels(DUB_CHANNELS)
            out_wf.setsampwidth(DUB_SAMPLE_WIDTH)
            out_wf.setframerate(DUB_SAMPLE_RATE)
            out_wf.writeframes(master_timeline.tobytes())
        if tmp_wav.exists() and is_valid_voiced_wav(tmp_wav, min_rms=35.0) and placed > 0:
            tmp_wav.replace(dest_wav)
            shutil.rmtree(cache_dir, ignore_errors=True)
            LIVE_MONITOR.update(item=label, stage="DUB_DONE", pct=100.0, detail=f"{placed} cues OK", force=True)
            log_ok(f"صوت استودیویی هم‌نام ساخته و تایید شد: {dest_wav.name} ({placed} قطعه)")
            return True
    finally:
        tmp_wav.unlink(missing_ok=True)
    return False


# ==============================================================================
# ۹. دانلود با فیلتر اجباری مدت‌زمان، ادغام استریم‌ها و نظم‌دهی ساختار تمیز
# ==============================================================================
def get_cookie_args() -> List[str]:
    for c in [
        BASE_DIR / "cookies.txt",
        Path(r"D:\ai_project\cookies.txt"),
        Path(r"J:\cs50_project\cookies.txt"),
    ]:
        if c.exists() and c.stat().st_size > 100:
            return ["--cookies", str(c)]
    return []


def run_ytdlp_streamed_with_progress(cmd: List[str], item_label: str) -> int:
    dl_rx = re.compile(
        r"\[download\]\s+(\d+(?:\.\d+)?)%\s+of\s+([^\s]+)(?:\s+at\s+([^\s]+))?(?:\s+ETA\s+([^\s]+))?"
    )
    ff_flags = 0x00004000 if os.name == "nt" else 0
    try:
        proc = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding="utf-8",
            errors="replace",
            bufsize=1,
            creationflags=ff_flags,
        )
        assert proc.stdout is not None
        for raw_line in proc.stdout:
            line = raw_line.strip()
            if not line:
                continue
            m = dl_rx.search(line)
            if m:
                pct = float(m.group(1))
                tot_sz = m.group(2) or "?"
                spd = m.group(3) or "..."
                eta = m.group(4) or "--:--"
                LIVE_MONITOR.update(
                    item=item_label,
                    stage="YT_DLP_DL",
                    pct=pct,
                    detail=f"{pct:5.1f}% of {tot_sz} @ {spd} ETA {eta}",
                    force=(pct >= 99.5),
                )
            elif "[Merger]" in line or "Merging formats" in line:
                LIVE_MONITOR.update(item=item_label, stage="FFMPEG_MUX", pct=99.0, detail="Merging video+audio MP4...", force=True)
        return proc.wait()
    except Exception:
        return 1


def merge_unmerged_streams_and_clean_clutter() -> None:
    """
    ادغام استریم‌های جداشده (.f397.mp4 + .f140.m4a) در تمام پوشه‌ها
    و انتقال پوشه‌های خالی second_Step_* به _ARCHIVE_EXTRA.
    """
    ffmpeg_bin = resolve_ffmpeg()
    root_archive = BASE_DIR / "_ARCHIVE_EXTRA"

    # انتقال پوشه‌های خالی یا اضافه second_Step_* به آرشیو
    for sec_dir in BASE_DIR.glob("second_Step_*"):
        if sec_dir.is_dir():
            if any(sec_dir.rglob("*.*")):
                archive_to_extra(sec_dir, root_archive / "second_steps", reason="legacy_second_step_dir")
            else:
                shutil.rmtree(sec_dir, ignore_errors=True)

    # ادغام هر جفت .f397.mp4 + .f140.m4a موجود بدون مصرف اینترنت
    for f_vid in list(BASE_DIR.rglob("*.f397.mp4")) + list(BASE_DIR.rglob("*.f136.mp4")) + list(BASE_DIR.rglob("*.f137.mp4")):
        if "_ARCHIVE_EXTRA" in f_vid.parts:
            continue
        base_stem = re.sub(r"\.f\d+$", "", f_vid.stem)
        f_aud = f_vid.parent / f"{base_stem}.f140.m4a"
        merged_mp4 = f_vid.parent / f"{base_stem}.mp4"
        if f_aud.exists() and not merged_mp4.exists():
            log_info(f"ادغام فوری استریم‌های جداشده با FFmpeg: {base_stem}.mp4 ...")
            subprocess.run(
                [ffmpeg_bin, "-y", "-i", str(f_vid), "-i", str(f_aud), "-c", "copy", str(merged_mp4)],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                check=False,
            )
            info = probe_video_info(merged_mp4)
            if info["valid"]:
                log_ok(f"ادغام موفق: {merged_mp4.name} ({format_duration_hms(info['duration_sec'])})")
                archive_to_extra(f_vid, root_archive / "merged_raw_streams", reason="merged_into_mp4")
                archive_to_extra(f_aud, root_archive / "merged_raw_streams", reason="merged_into_mp4")


def deduplicate_step13_and_step14() -> None:
    s13 = BASE_DIR / "Step_13_Nodejs"
    s14 = BASE_DIR / "Step_14_Expressjs"
    if not s13.exists() or not s14.exists():
        return
    s13_hashes = {
        quick_file_fingerprint(p)
        for p in s13.rglob("*.mp4")
        if "_ARCHIVE_EXTRA" not in p.parts and p.stat().st_size > 10_000_000
    }
    s13_hashes.discard("")
    for p14 in list(s14.rglob("*.mp4")):
        if "_ARCHIVE_EXTRA" in p14.parts:
            continue
        fp = quick_file_fingerprint(p14)
        if (fp and fp in s13_hashes) or ("node.js full course" in p14.name.lower() and "express" not in p14.name.lower()):
            log_warn(f"[Step_14_Expressjs] فایل تکراری Node.js به _ARCHIVE_EXTRA منتقل شد: {p14.name}")
            archive_to_extra(p14, BASE_DIR / "_ARCHIVE_EXTRA" / "Step_14_duplicate_nodejs", reason="duplicate_of_Step_13")


def get_step_min_duration_sec(step_name: str) -> int:
    if step_name in MULTI_EPISODE_STEPS:
        return int(MULTI_EPISODE_STEPS[step_name]["min_episode_sec"])
    if step_name in FIRST_PRINCIPLES_WEB_UPGRADES:
        return int(FIRST_PRINCIPLES_WEB_UPGRADES[step_name]["min_duration_sec"])
    return DEFAULT_SINGLE_COURSE_MIN_SEC


def _find_matching_english_sub(mp4_stem: str, en_subs_pool: List[Path]) -> Optional[Path]:
    if not en_subs_pool:
        return None
    norm_mp4 = re.sub(r"[^a-z0-9]+", "", mp4_stem.lower())
    best: Optional[Tuple[int, Path]] = None
    for s in en_subs_pool:
        if not s.exists():
            continue
        norm_s = re.sub(r"[^a-z0-9]+", "", s.stem.lower())
        score = 0
        if norm_mp4[:20] and norm_mp4[:20] in norm_s:
            score += 100
        m_num_v = re.match(r"^(\d{1,2})\b", mp4_stem.strip())
        m_num_s = re.match(r"^(\d{1,2})\b", s.stem.strip())
        if m_num_v and m_num_s and int(m_num_v.group(1)) == int(m_num_s.group(1)):
            score += 80
        if len(en_subs_pool) == 1:
            score += 50
        if score > 0 and (best is None or score > best[0]):
            best = (score, s)
    return best[1] if best else None


def organize_and_audit_single_web_step(step_dir: Path) -> List[Tuple[Path, Optional[Path], float]]:
    """
    ممیزی مدت‌زمان واقعی تمام ویدیوهای یک قدم، انتقال ویدیوهای کوتاه/خراب/تکراری و پوشه‌های
    تودرتوی قدیمی (play/، video - Copy) به _ARCHIVE_EXTRA و چیدمان تمیز:
      Step_XX/01_<CleanStem>.mp4 + Subtitles_EN/01_<CleanStem>.en.vtt
    """
    step_name = step_dir.name
    min_dur = get_step_min_duration_sec(step_name)
    archive_dir = BASE_DIR / "_ARCHIVE_EXTRA" / step_name
    subs_en_dir = step_dir / "Subtitles_EN"
    subs_en_dir.mkdir(parents=True, exist_ok=True)

    # جمع‌آوری کل ویدیوها و زیرنویس‌های انگلیسی موجود در زیرشاخه‌ها
    all_mp4s: List[Path] = []
    for p in step_dir.rglob("*.mp4"):
        if "_ARCHIVE_EXTRA" in p.parts:
            continue
        if re.search(r"\.f\d+\.mp4$", p.name, re.IGNORECASE):
            archive_to_extra(p, archive_dir / "raw_streams", reason="unmerged_fragment")
            continue
        all_mp4s.append(p)

    all_en_subs: List[Path] = []
    for ext in ("*.vtt", "*.srt"):
        for s in step_dir.rglob(ext):
            if "_ARCHIVE_EXTRA" in s.parts:
                continue
            low = s.name.lower()
            if low.endswith((".fa.vtt", ".fa.srt", "_fa.vtt", "_fa.srt")) or "tarjome" in low:
                continue
            if s.stat().st_size > 1000:
                all_en_subs.append(s)

    # اولویت با فایل‌های تمیز ریشه، سپس بزرگ‌ترها
    all_mp4s.sort(key=lambda x: (0 if x.parent == step_dir else 1, x.name.lower()))
    seen_hashes: Dict[str, Path] = {}
    valid_entries: List[Tuple[Path, Optional[Path], float]] = []

    for mp4 in all_mp4s:
        info = probe_video_info(mp4)
        if not info["valid"] or info["duration_sec"] < min_dur:
            log_warn(
                f"[{step_name}] ویدیوی کوتاه/ناقص به آرشیو منتقل شد: {mp4.name} "
                f"(مدت: {format_duration_hms(info['duration_sec'])} < حداقل {min_dur//60} دقیقه)"
            )
            archive_to_extra(mp4, archive_dir / "short_or_corrupt_videos", reason=f"dur_{int(info['duration_sec'])}s")
            continue

        fp = quick_file_fingerprint(mp4)
        if fp and fp in seen_hashes:
            log_warn(f"[{step_name}] ویدیوی تکراری به آرشیو منتقل شد: {mp4.name}")
            archive_to_extra(mp4, archive_dir / "duplicate_videos", reason="duplicate_hash")
            continue

        matched_sub = _find_matching_english_sub(mp4.stem, all_en_subs)
        seen_hashes[fp] = mp4
        valid_entries.append((mp4, matched_sub, info["duration_sec"]))

    # انتقال و نام‌گذاری یکدست: 01_<CleanTitle>.mp4 و Subtitles_EN/01_<CleanTitle>.en.vtt
    cleaned_entries: List[Tuple[Path, Optional[Path], float]] = []
    for idx, (src_mp4, src_sub, dur_sec) in enumerate(valid_entries, 1):
        raw_stem = re.sub(r"^\d{2}[_\-\s]+", "", src_mp4.stem)
        clean_stem = f"{idx:02d}_{sanitize_clean_stem(raw_stem)}"
        dest_mp4 = step_dir / f"{clean_stem}.mp4"
        if src_mp4.resolve() != dest_mp4.resolve():
            if dest_mp4.exists():
                archive_to_extra(dest_mp4, archive_dir / "replaced_videos", reason="replaced_clean_name")
            shutil.move(str(src_mp4), str(dest_mp4))

        dest_sub: Optional[Path] = None
        if src_sub and src_sub.exists():
            dest_sub = subs_en_dir / f"{clean_stem}.en{src_sub.suffix.lower()}"
            if src_sub.resolve() != dest_sub.resolve():
                shutil.move(str(src_sub), str(dest_sub))
        else:
            for ext_c in (".en.vtt", ".en.srt"):
                cand = subs_en_dir / f"{clean_stem}{ext_c}"
                if cand.exists() and cand.stat().st_size > 1000:
                    dest_sub = cand
                    break

        cleaned_entries.append((dest_mp4, dest_sub, dur_sec))

    # آرشیوکردن پوشه‌های بهم‌ریخته قدیمی (play، video_*، video - Copy، ...)
    for child in list(step_dir.iterdir()):
        if child.is_dir() and child.name not in {"Subtitles_EN", "_ARCHIVE_EXTRA"}:
            if any(child.rglob("*.*")):
                archive_to_extra(child, archive_dir / "legacy_folders", reason="replaced_by_clean_v6_structure")
            else:
                shutil.rmtree(child, ignore_errors=True)
        elif child.is_file() and child.suffix.lower() in {".part", ".ytdl", ".m4a", ".webm", ".vtt"}:
            archive_to_extra(child, archive_dir / "extra_files", reason="legacy_clutter")

    return cleaned_entries


def download_verified_web_course_for_step(step_dir: Path) -> bool:
    """
    دانلود دوره جامع و بلندمدت تاییدشده برای قدمی که ویدیوی کامل ندارد یا ویدیوی آن کوتاه بوده است.
    با فیلتر اجباری مدت‌زمان (--match-filter) در yt-dlp و تایید مجدد با ffprobe!
    """
    step_name = step_dir.name
    cookie_args = get_cookie_args()
    archive_dir = BASE_DIR / "_ARCHIVE_EXTRA" / step_name / "rejected_downloads"

    # الف) قدم‌های پلی‌لیستی وردپرس (Step_27 و Step_28)
    if step_name in MULTI_EPISODE_STEPS:
        cfg = MULTI_EPISODE_STEPS[step_name]
        min_ep = int(cfg["min_episode_sec"])
        LIVE_MONITOR.update(item=step_name, stage="YT_DLP_DL", pct=0.0, detail="Downloading verified playlist...", force=True)
        log_info(f"[{step_name}] دریافت جلسات کامل پلی‌لیست (حداقل {min_ep//60} دقیقه برای هر قسمت)...")
        wait_for_internet()
        run_ytdlp_streamed_with_progress(
            [
                sys.executable, "-m", "yt_dlp",
                "-f", "bestvideo[height<=720][ext=mp4]+bestaudio[ext=m4a]/best[height<=720][ext=mp4]/18/best",
                "--merge-output-format", "mp4",
                "--match-filter", f"duration >= {min_ep} & !is_live",
                "--continue", "--no-overwrites",
                "--newline", "--progress",
                "--write-subs", "--write-auto-subs",
                "--sub-langs", "en.*,en",
                "--sub-format", "vtt",
                "--concurrent-fragments", "12",
                "--playlist-end", str(cfg["playlist_end"]),
                "--ignore-errors",
                "-o", str(step_dir / "%(playlist_index)02d_%(title)s.%(ext)s"),
                cfg["playlist_url"],
            ] + cookie_args,
            step_name,
        )
        return True

    # ب) قدم‌های تک‌دوره عمیق و بلندمدت
    spec = FIRST_PRINCIPLES_WEB_UPGRADES.get(step_name)
    if not spec:
        topic_clean = re.sub(r"^Step_\d+_", "", step_name).replace("_", " ")
        spec = {
            "persian_title": f"دوره جامع و کامل {topic_clean}",
            "primary_urls": [],
            "fallback_queries": [
                f"ytsearch10:{topic_clean} full course tutorial freeCodeCamp",
                f"ytsearch10:{topic_clean} complete course tutorial",
            ],
            "min_duration_sec": DEFAULT_SINGLE_COURSE_MIN_SEC,
        }

    min_dur = int(spec["min_duration_sec"])
    targets = list(spec.get("primary_urls", [])) + list(spec.get("fallback_queries", []))

    log_info(f"[{step_name}] دانلود دوره کامل و تاییدشده (حداقل {min_dur//60} دقیقه): {spec['persian_title']}...")
    wait_for_internet()

    for target in targets:
        cmd = [
            sys.executable, "-m", "yt_dlp",
            "-f", "bestvideo[height<=720][ext=mp4]+bestaudio[ext=m4a]/best[height<=720][ext=mp4]/18/best",
            "--merge-output-format", "mp4",
            "--match-filter", f"duration >= {min_dur} & !is_live",
            "--continue", "--no-overwrites",
            "--newline", "--progress",
            "--write-subs", "--write-auto-subs",
            "--sub-langs", "en.*,en",
            "--sub-format", "vtt",
            "--concurrent-fragments", "12",
            "--retries", "8",
            "--max-downloads", "1",
            "--extractor-args", "youtube:player_client=android,web",
            "--ignore-errors",
            "-o", str(step_dir / "%(title)s.%(ext)s"),
            target,
        ] + cookie_args
        run_ytdlp_streamed_with_progress(cmd, step_name)

        for cand_mp4 in list(step_dir.glob("*.mp4")):
            info = probe_video_info(cand_mp4)
            if info["valid"] and info["duration_sec"] >= min_dur:
                log_ok(
                    f"[{step_name}] دوره کامل تایید شد: {cand_mp4.name} | مدت: {format_duration_hms(info['duration_sec'])}"
                )
                return True
            else:
                archive_to_extra(cand_mp4, archive_dir, reason=f"rejected_short_{int(info['duration_sec'])}s")

    log_warn(f"[{step_name}] دانلود دوره کامل در این نوبت تکمیل نشد.")
    return False


def heal_web_abzarha() -> None:
    abzar_dir = BASE_DIR / "abzarha"
    if not abzar_dir.exists():
        return
    lunacy = abzar_dir / "LunacySetup.exe"
    if lunacy.exists() and lunacy.stat().st_size < 5 * 1024 * 1024:
        log_warn("فایل ناقص LunacySetup.exe شناسایی شد؛ انتقال به آرشیو و دانلود نسخه کامل...")
        wait_for_internet()
        archive_to_extra(lunacy, BASE_DIR / "_ARCHIVE_EXTRA" / "abzarha", reason="corrupt_small_installer")
        subprocess.run(
            ["curl.exe", "-L", "-C", "-", "--retry", "5", "-o", str(lunacy), "https://lcdn.icons8.com/setup/LunacySetup.exe"],
            check=False,
        )


# ==============================================================================
# ۱۰. اجرای جامع v6.0 + گزارش ممیزی نهایی
# ==============================================================================
def write_web_audit_report(rows: List[Dict[str, Any]]) -> None:
    report_path = BASE_DIR / "WEB_V6_AUDIT_REPORT_FA.txt"
    lines = [
        "=" * 88,
        f"گزارش جامع سلامت، مدت‌زمان و دوبله فارسی دوره طراحی سایت ({PIPELINE_VERSION})",
        f"تاریخ: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | مسیر: {BASE_DIR}",
        "=" * 88,
        "",
    ]
    for r in rows:
        wav_p = Path(r["wav_path"]) if r.get("wav_path") else None
        wav_ok = bool(wav_p and wav_p.exists() and wav_p.stat().st_size > 1_000_000)
        st = "کامل ✓" if (r["video_ok"] and wav_ok and r["fa_ratio"] >= 0.85) else "نیازمند بررسی !"
        lines.append(
            f"• {r['step']}/{r['video_name']} | مدت: {r['duration_hms']} | فارسی: {r['fa_ratio']*100:5.1f}% | صوت هم‌نام: {'OK' if wav_ok else 'MISSING'} -> [{st}]"
        )
    lines.append("")
    lines.append(f"تعداد موارد منتقل‌شده به _ARCHIVE_EXTRA: {len(ARCHIVED_ITEMS_LOG)}")
    for a in ARCHIVED_ITEMS_LOG[:200]:
        lines.append(f"  - {a}")
    try:
        report_path.write_text("\n".join(lines), encoding="utf-8-sig")
        log_ok(f"گزارش کامل ممیزی در {report_path} ذخیره شد.")
    except Exception:
        pass


def run_full_web_healer_and_upgrader(force_reset: bool = False, skip_downloads: bool = False) -> None:
    log_info(f"شروع موتور تمیزکاری، ممیزی مدت‌زمان و دوبله واقعی طراحی سایت ({PIPELINE_VERSION}) در: {BASE_DIR}")
    cp_state = load_web_checkpoint()
    step_dirs = sorted([d for d in BASE_DIR.glob("Step_*") if d.is_dir()], key=lambda p: p.name)
    for req_step in list(FIRST_PRINCIPLES_WEB_UPGRADES.keys()) + list(MULTI_EPISODE_STEPS.keys()):
        sd = BASE_DIR / req_step
        if not sd.exists():
            sd.mkdir(parents=True, exist_ok=True)
    step_dirs = sorted([d for d in BASE_DIR.glob("Step_*") if d.is_dir()], key=lambda p: p.name)

    LIVE_MONITOR.set_totals(0, max(1, len(step_dirs) + 2))
    purge_legacy_web_dubs_and_subtitles_once(cp_state, force=force_reset)
    LIVE_MONITOR.advance(1)

    LIVE_MONITOR.update(item="PRE_CLEANUP", stage="ARCHIVE_CLEANUP", pct=30.0, detail="Merging streams & dedup Step_13/14...", force=True)
    merge_unmerged_streams_and_clean_clutter()
    deduplicate_step13_and_step14()
    if not skip_downloads:
        heal_web_abzarha()
    LIVE_MONITOR.advance(1)

    offline_queue: List[Tuple[str, List[SubtitleCue], Path, Path, str]] = []
    report_rows: List[Dict[str, Any]] = []
    completed_steps = cp_state.setdefault("completed_steps", {})

    for s_idx, step_dir in enumerate(step_dirs, 1):
        step_name = step_dir.name
        LIVE_MONITOR.update(item=f"[{s_idx}/{len(step_dirs)}] {step_name}", stage="AUDIT_STEP", pct=15.0, detail="Checking duration & layout...", force=True)
        entries = organize_and_audit_single_web_step(step_dir)

        need_dl = False
        if step_name in MULTI_EPISODE_STEPS:
            if len(entries) < int(MULTI_EPISODE_STEPS[step_name]["min_episodes"]):
                need_dl = True
        else:
            if not entries:
                need_dl = True

        if need_dl and not skip_downloads:
            download_verified_web_course_for_step(step_dir)
            entries = organize_and_audit_single_web_step(step_dir)

        pending_for_step = 0
        if not entries:
            report_rows.append(
                {
                    "step": step_name,
                    "video_name": "MISSING",
                    "video_ok": False,
                    "duration_hms": "00:00",
                    "fa_ratio": 0.0,
                    "wav_path": "",
                }
            )
            LIVE_MONITOR.advance(1)
            continue

        for mp4_p, en_sub, dur_sec in entries:
            stem = mp4_p.stem
            fa_srt = step_dir / f"{stem}.fa.srt"
            fa_wav = step_dir / f"{stem}.fa.wav"
            label = f"{step_name}/{stem[:28]}"

            row = {
                "step": step_name,
                "video_name": mp4_p.name,
                "video_ok": True,
                "duration_hms": format_duration_hms(dur_sec),
                "fa_ratio": 0.0,
                "wav_path": str(fa_wav),
            }

            if not en_sub or not en_sub.exists():
                log_warn(f"[{label}] زیرنویس انگلیسی برای ویدیو یافت نشد؛ رد شدن از دوبله این فایل.")
                report_rows.append(row)
                continue

            cues, fa_ratio = translate_sub_to_verified_fa_srt(en_sub=en_sub, fa_srt_dest=fa_srt, label=label)
            row["fa_ratio"] = fa_ratio

            if fa_wav.exists() and is_valid_voiced_wav(fa_wav, min_rms=35.0):
                log_ok(f"[{label}] ویدیو ({row['duration_hms']})، زیرنویس فارسی و صوت هم‌نام آماده است.")
            elif cues and fa_ratio >= 0.85:
                cache_dir = step_dir / f"_dub_cache_{sanitize_clean_stem(stem, 24)}"
                if cache_cues_mp3_12x_only(cues=cues, dest_wav=fa_wav, cache_dir=cache_dir, label=label):
                    offline_queue.append((step_name, cues, fa_wav, cache_dir, label))
                    pending_for_step += 1

            report_rows.append(row)

        if pending_for_step == 0:
            completed_steps[step_name] = {"version": PIPELINE_VERSION, "completed_at": datetime.now().isoformat()}
            save_web_checkpoint(cp_state)
            LIVE_MONITOR.advance(1)

    if offline_queue:
        print("\n" + "=" * 84)
        log_info(f"[PHASE 2/2 - 100% OFFLINE] ادغام هم‌زمان {len(offline_queue)} ویدیو با WSOLA پرسرعت...")
        print("=" * 84)
        step_totals: Dict[str, int] = {}
        for s_name, *_ in offline_queue:
            step_totals[s_name] = step_totals.get(s_name, 0) + 1
        step_done: Dict[str, int] = {}
        step_lock = threading.Lock()
        workers = min(max(2, (os.cpu_count() or 4)), 6)

        def _finish_item(entry: Tuple[str, List[SubtitleCue], Path, Path, str]) -> None:
            s_name, cues, dest_wav, cache_dir, vid_label = entry
            stitch_cached_cues_to_wav_offline(cues=cues, dest_wav=dest_wav, cache_dir=cache_dir, label=vid_label)
            advance_step = False
            with step_lock:
                step_done[s_name] = step_done.get(s_name, 0) + 1
                if step_done[s_name] >= step_totals.get(s_name, 1):
                    advance_step = True
            if advance_step:
                with CHECKPOINT_LOCK:
                    completed_steps[s_name] = {"version": PIPELINE_VERSION, "completed_at": datetime.now().isoformat()}
                    save_web_checkpoint(cp_state)
                LIVE_MONITOR.advance(1)

        with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as off_pool:
            list(off_pool.map(_finish_item, offline_queue))

    write_web_audit_report(report_rows)
    LIVE_MONITOR.update(item="ALL_WEB_STEPS", stage="COMPLETED", pct=100.0, detail="100% Complete", force=True)
    print("\n" + "=" * 84)
    log_ok("تمامی قدم‌های طراحی سایت با ساختار تمیز، ویدیوهای کامل تاییدشده، زیرنویس و صوت فارسی هم‌نام آماده شدند!")
    print("=" * 84)


def print_web_audit_report_only() -> None:
    print("\n" + "=" * 84)
    print(clean_console(f"   گزارش ممیزی مدت‌زمان واقعی (ffprobe) دوره طراحی سایت در: {BASE_DIR}"))
    print("=" * 84)
    step_dirs = sorted([d for d in BASE_DIR.glob("Step_*") if d.is_dir()], key=lambda p: p.name)
    for sd in step_dirs:
        min_dur = get_step_min_duration_sec(sd.name)
        full_cnt = 0
        short_cnt = 0
        dubs = 0
        for mp4 in sd.rglob("*.mp4"):
            if "_ARCHIVE_EXTRA" in mp4.parts or re.search(r"\.f\d+\.mp4$", mp4.name):
                continue
            info = probe_video_info(mp4)
            if info["valid"] and info["duration_sec"] >= min_dur:
                full_cnt += 1
            else:
                short_cnt += 1
        dubs = sum(1 for w in sd.glob("*.fa.wav") if w.stat().st_size > 1_000_000)
        print(
            clean_console(
                f"  • {sd.name:<36} | کامل: {full_cnt:02d} | کوتاه/خراب: {short_cnt:02d} | دوبله v6: {dubs:02d} (حداقل {min_dur//60}m)"
            )
        )
    print("=" * 84)


def main() -> None:
    global BASE_DIR
    configure_windows_console()
    print("=" * 84)
    print(clean_console(f"   موتور تمیزکاری، ممیزی مدت‌زمان و دوبله واقعی دوره طراحی سایت ({PIPELINE_VERSION})"))
    print(clean_console(f"   مسیر شناسایی‌شده: {BASE_DIR}"))
    print("=" * 84)
    print(clean_console("  [1] اجرای کامل خودکار v6.0 (پاکسازی صوت/زیرنویس قدیمی + ممیزی مدت‌زمان + نظم‌دهی + جایگزینی ویدیوهای کوتاه + ترجمه واقعی + دوبله هم‌نام)"))
    print(clean_console("  [2] فقط نمایش گزارش ممیزی مدت‌زمان واقعی (ffprobe) بدون تغییر فایل‌ها"))
    print(clean_console("  [3] بازنشانی کامل v6.0 و اجرای مجدد از صفر مطلق"))
    print(clean_console("  [4] تغییر مسیر پوشه web_project"))
    print(clean_console("  [5] خروج"))
    print("-" * 84)

    try:
        choice = sys.argv[1].strip() if len(sys.argv) > 1 else input(clean_console("انتخاب شما [پیش‌فرض=1]: ")).strip() or "1"
    except EOFError:
        choice = "1"

    if choice == "5":
        return
    if choice == "4":
        custom = input(clean_console("مسیر دقیق پوشه web_project را وارد کنید (مثلاً J:\\web_project): ")).strip()
        if custom:
            BASE_DIR = Path(custom)
        run_full_web_healer_and_upgrader()
        return
    if choice == "3":
        run_full_web_healer_and_upgrader(force_reset=True)
        return
    if choice == "2":
        print_web_audit_report_only()
        return

    run_full_web_healer_and_upgrader()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print()
        log_warn("اجرای برنامه متوقف شد؛ در اجرای بعدی دقیقاً از همین نقطه ادامه می‌یابد (بدون پاکسازی مجدد).")
    except Exception as exc:
        log_err(f"خطای غیرمنتظره: {exc}")
    finally:
        try:
            input("\n[DONE] Press Enter to close...")
        except Exception:
            pass
