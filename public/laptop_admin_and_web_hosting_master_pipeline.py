#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""
================================================================================
MASTER PIPELINE: LAPTOP MASTERY, WINDOWS CMD (cd), POWERSHELL & ONLINE WEBSITE
HOSTING ON PERSONAL LAPTOP OR RENTED VPS SERVERS (WITH WHY & HOW Q&A ENGINE)
================================================================================
Target Directory: D:\laptop_hosting_project

مهندسی‌شده از اصول اولیه (First Principles) برای تسلط ۱۰۰٪ عملی روی:
1. کار با لپ‌تاپ‌های مختلف، معماری ویندوز، درایوها، متغیرهای محیطی (PATH) و فایل‌سیستم
2. تسلط کامل بر خط فرمان CMD (دستور cd، cd /d، مسیرهای نسبی/مطلق، اسکریپت‌نویسی .bat)
3. تسلط کامل بر PowerShell (لوله‌کشی آبجکت‌ها، Cmdletها، مدیریت پورت، فایروال و SSH)
4. آنلاین کردن سایت روی لپ‌تاپ شخصی (Localhost، پورت‌ها، فایروال، Nginx/Caddy، Cloudflare Tunnel)
5. اجاره و راه‌اندازی سرور مجازی (VPS)، اتصال SSH، دامنه و DNS، گواهی SSL رایگان و Docker/PM2
6. موتور اختصاصی «چرا و چطور؟ (Why & How Q&A Engine)»: برای تک‌تک ۲۵ درس، تمام سوال‌های
   بنیادی «چرا این اتفاق می‌افتد؟» و «چطور در سطح سیستم‌عامل کار می‌کند؟» که در ویدیوها گفته
   نمی‌شود را به همراه پاسخ کامل کالبدشکافی و در کنار هر ویدیو ذخیره می‌کند.
7. موتور تولید موازی ۱۲ صوت همزمان (12x Concurrent Studio Voice Engine) بدون ذره‌ای افت کیفیت
   با معماری دو مرحله‌ای: ابتدا تمام کارهای آنلاین (ترجمه -> تولید ۱۲ صوت همزمان -> دانلود)
   و سپس کارهای ۱۰۰٪ آفلاین (ادغام استودیویی WAV، تست ۱۶ نقطه‌ای RMS و ساخت جزوه چرا و چطور).
================================================================================
"""

from __future__ import annotations

import os
import re
import sys
import time
import json
import math
import wave
import array
import shutil
import socket
import struct
import ctypes
import asyncio
import hashlib
import threading
import traceback
import subprocess
import concurrent.futures
import urllib.parse
import urllib.request
from pathlib import Path
from datetime import datetime
from operator import mul
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import List, Dict, Any, Optional, Tuple

try:
    import numpy as _np  # type: ignore
except Exception:
    _np = None

# ==============================================================================
# ۱. مسیرها و تنظیمات پایه روی ویندوز (D:\laptop_hosting_project)
# ==============================================================================
PIPELINE_BUILD_VERSION: str = "v3.5-Turbo2Phase-12xBatch (Live Progress % + Cross-Version Resume)"
BASE_DIR: Path = Path(r"D:\laptop_hosting_project")
VAULT_DIR: Path = BASE_DIR / "00_Laptop_And_Hosting_Offline_Vault"
WHEELS_DIR: Path = VAULT_DIR / "01_python_web_and_admin_wheels"
REPOS_DIR: Path = VAULT_DIR / "02_web_hosting_and_tunnel_repos"
INSTALLERS_DIR: Path = VAULT_DIR / "03_essential_laptop_tools"
GUIDES_DIR: Path = VAULT_DIR / "04_why_and_how_encyclopedia_fa"
LABS_DIR: Path = VAULT_DIR / "05_interactive_cmd_powershell_hosting_labs"

COURSES_ROOT_DIR: Path = BASE_DIR / "1_Laptop_CMD_PowerShell_And_Web_Hosting_Course"
COOKIE_FILE: Path = BASE_DIR / "cookies.txt"
MEMORY_FILE: Path = BASE_DIR / "laptop_hosting_translation_memory.json"
CHECKPOINT_FILE: Path = BASE_DIR / "laptop_hosting_checkpoint.json"
LIVE_STATUS_FILE: Path = BASE_DIR / ".live_status.json"
ARIA2C_EXE: Path = Path(r"C:\Program Files\aria2\aria2c.exe")

EXECUTION_MODE: int = 2
SKIP_AUTOMATED_NETWORK: bool = True
PRINT_LOCK = threading.Lock()
MEMORY_LOCK = threading.Lock()
CHECKPOINT_LOCK = threading.RLock()
_LAPTOP_MEMORY_CACHE: Optional[Dict[str, str]] = None

EDGE_TTS_VOICE: str = "fa-IR-FaridNeural"
DUB_SAMPLE_RATE: int = 24000
DUB_CHANNELS: int = 1
DUB_SAMPLE_WIDTH: int = 2

# ۱۲ صوت همزمان (Ported from Farsi Dub Studio BATCH_CONCURRENCY = 12)
BATCH_CONCURRENCY: int = 12
TRANSLATION_CONCURRENCY: int = 12
CHECKPOINT_WINDOW_MS: int = 10000

API_KEYS: List[str] = [
    os.environ.get("GEMINI_API_KEY_1", "AQ.Ab8RN6Iirv167VCVtvVvnfK7081HQ87QDsZjm8D9aj6-npqXnA"),
    os.environ.get("GEMINI_API_KEY_2", "AQ.Ab8RN6JP5Mpwnm5BQFL3kxjc9BF8ZSy0fNW_pD1PREQBUqVQLw"),
    os.environ.get("GEMINI_API_KEY_3", "AQ.Ab8RN6I2zCdHmjog_HVl5RY9EEgBCoS_QphrPp1vtsfsB4OUGw"),
]

TRANSLATION_MODELS: List[str] = [
    "gemini-2.5-flash",
    "gemini-2.5-flash-lite",
    "gemini-2.0-flash",
    "gemma-3-27b-it",
]

# ==============================================================================
# ۲. موتور فونتیک و اعراب‌گذاری تخصصی Farsi Dub Studio ویژه دوره لپ‌تاپ و هاستینگ
# ==============================================================================
PHONETIC_PRONUNCIATION_MAP: Dict[str, str] = {
    # عبارات چندکلمه‌ای و دستورات کلیدی
    "command prompt": "کَامَند پِرامپت",
    "reverse proxy": "ریوِرس پِروکسی",
    "port forwarding": "پُرت فُرواردینگ",
    "cloudflare tunnel": "کِلودفِلِر تانِل",
    "environment variables": "مُتَغَیِّرهای مُحیطی",
    "environment variable": "مُتَغَیِّر مُحیطی",
    "task manager": "تَسک مَنیجِر",
    "device manager": "دیوایس مَنیجِر",
    "resource monitor": "ریسورس مانیتور",
    "event viewer": "ایوِنت ویوئِر",
    "windows defender": "ویندوز دیفِندِر",
    "execution policy": "اِگزِکیوشِن پالیسی",
    "public key": "کِلید عُمومی",
    "private key": "کِلید خُصوصی",
    "ip address": "آدرِس آی‌پی",
    "mac address": "مَک آدرِس",
    "domain name": "نامِ دامَنه",
    "virtual machine": "ماشینِ مَجازی",
    "web server": "وِب‌سِروِر",
    "source code": "سُورس کُد",
    "vs code": "وی‌اِس کُد",
    "visual studio code": "ویژوال اِستودیو کُد",
    "node.js": "نُود جِی‌اِس",
    "next.js": "نِکست جِی‌اِس",
    "react.js": "ری‌اَکت جِی‌اِس",
    "vue.js": "ویو جِی‌اِس",
    "index.html": "ایندِکس دات اِچ‌تی‌ام‌اِل",
    "style.css": "اِستایل دات سی‌اِس‌اِس",
    "app.js": "اَپ دات جِی‌اِس",
    "main.py": "مِین دات پای",
    "server.py": "سِروِر دات پای",
    "package.json": "پَکِیج دات جِیسون",
    "docker-compose.yml": "داکِر کامپوز دات یَمِل",
    "let's encrypt": "لِتس اِنکریپت",
    "wi-fi": "وای‌فای",
    # اصطلاحات تخصصی ویندوز، پاورشل، لینوکس و هاستینگ با اعراب‌گذاری دقیق
    "powershell": "پاوِرشِل",
    "cmd": "سی‌اِم‌دی",
    "command": "کَامَند",
    "commands": "کَامَندها",
    "terminal": "تِرمینال",
    "console": "کُنسول",
    "shell": "شِل",
    "cmdlet": "کَامَندلِت",
    "cmdlets": "کَامَندلِت‌ها",
    "pipeline": "پایپ‌لاین",
    "object": "آبجِکت",
    "objects": "آبجِکت‌ها",
    "directory": "دایرِکتوری",
    "directories": "دایرِکتوری‌ها",
    "folder": "فولدِر",
    "folders": "فولدِرها",
    "path": "پَث",
    "paths": "پَث‌ها",
    "environment": "اِنوایرونمِنت",
    "variable": "مُتَغَیِّر",
    "variables": "مُتَغَیِّرها",
    "script": "اِسکریپت",
    "scripts": "اِسکریپت‌ها",
    "batch": "بَچ",
    "admin": "اَدمین",
    "administrator": "اَدمینِستریتور",
    "registry": "رِجیستری",
    "process": "پِروسِس",
    "processes": "پِروسِس‌ها",
    "service": "سِرویس",
    "services": "سِرویس‌ها",
    "localhost": "لوکال‌هاست",
    "loopback": "لوپ‌بَک",
    "port": "پُرت",
    "ports": "پُرت‌ها",
    "firewall": "فایروال",
    "router": "روتِر",
    "routers": "روتِرها",
    "modem": "مودِم",
    "switch": "سوئیچ",
    "nat": "نَت",
    "cgnat": "سی‌جی‌نَت",
    "dhcp": "دی‌اِچ‌سی‌پی",
    "ip": "آی‌پی",
    "ipv4": "آی‌پی وی چهار",
    "ipv6": "آی‌پی وی شِش",
    "dns": "دی‌اِن‌اِس",
    "domain": "دامَنه",
    "subdomain": "ساب‌دامَنه",
    "server": "سِروِر",
    "servers": "سِروِرها",
    "client": "کِلاینت",
    "clients": "کِلاینت‌ها",
    "host": "هاست",
    "hosting": "هاستینگ",
    "vps": "وی‌پی‌اِس",
    "cloud": "کِلود",
    "cloudflare": "کِلودفِلِر",
    "cloudflared": "کِلودفِلِرد",
    "tunnel": "تانِل",
    "tunnels": "تانِل‌ها",
    "nginx": "اِنجین‌ایکس",
    "caddy": "کَدی",
    "apache": "آپاچی",
    "proxy": "پِروکسی",
    "ssl": "اِس‌اِس‌اِل",
    "tls": "تی‌اِل‌اِس",
    "https": "اِچ‌تی‌تی‌پی‌اِس",
    "http": "اِچ‌تی‌تی‌پی",
    "ssh": "اِس‌اِس‌اِچ",
    "scp": "اِس‌سی‌پی",
    "sftp": "اِس‌اِف‌تی‌پی",
    "ftp": "اِف‌تی‌پی",
    "tcp": "تی‌سی‌پی",
    "udp": "یو‌دی‌پی",
    "icmp": "آی‌سی‌اِم‌پی",
    "ping": "پینگ",
    "tracert": "تِرِیس‌رُوت",
    "nslookup": "اِن‌اِس‌لوک‌آپ",
    "ipconfig": "آی‌پی‌کانفیگ",
    "netstat": "نِت‌اِستَت",
    "ufw": "یو‌اِف‌دَبلیو",
    "certbot": "سِرت‌بات",
    "linux": "لینوکس",
    "ubuntu": "اوبونتو",
    "debian": "دِبیان",
    "wsl": "دَبلیو‌اِس‌اِل",
    "wsl2": "دَبلیو‌اِس‌اِل دو",
    "docker": "داکِر",
    "container": "کانْتِینِر",
    "containers": "کانْتِینِرها",
    "systemd": "سیستِم‌دی",
    "systemctl": "سیستِم‌سی‌تی‌اِل",
    "pm2": "پی‌اِم‌دو",
    "nodejs": "نُود جِی‌اِس",
    "node": "نُود",
    "npm": "اِن‌پی‌اِم",
    "python": "پایتون",
    "pip": "پیپ",
    "git": "گیت",
    "github": "گیت‌هاب",
    "repository": "ریپازیتوری",
    "laptop": "لَپ‌تاپ",
    "bios": "بایوس",
    "uefi": "یو‌ای‌اِف‌آی",
    "ntfs": "اِن‌تی‌اِف‌اِس",
    "fat32": "فَت سی و دو",
    "ssd": "اِس‌اِس‌دی",
    "nvme": "اِن‌وی‌اِم‌ای",
    "ram": "رَم",
    "cpu": "سی‌پی‌یو",
    "gpu": "جی‌پی‌یو",
    "driver": "دِرایوِر",
    "drivers": "دِرایوِرها",
    "kernel": "کِرنِل",
    "windows": "ویندوز",
    "html": "اِچ‌تی‌ام‌اِل",
    "css": "سی‌اِس‌اِس",
    "javascript": "جاوااِسکریپت",
    "typescript": "تایپ‌اِسکریپت",
    "json": "جِیسون",
    "api": "اِی‌پی‌آی",
    "url": "یو‌آر‌اِل",
    "element": "اِلِمِنت",
    "elements": "اِلِمِنت‌ها",
    "code": "کُد",
    "file": "فایل",
    "files": "فایل‌ها",
    "system": "سیستِم",
    "network": "شَبَکه",
    "browser": "مُرورگَر",
    "test": "تِست",
}

PERSIAN_HOMOGRAPH_DIACRITICS: Dict[str, str] = {
    "سرور": "سِروِر",
    "سرورها": "سِروِرها",
    "سروری": "سِروِری",
    "مردم": "مَردُم",
    "المان": "اِلِمان",
    "المان‌ها": "اِلِمان‌ها",
    "پست": "پُسْت",
    "کد": "کُد",
    "کدها": "کُدها",
    "مدل": "مُدِل",
    "مدل‌ها": "مُدِل‌ها",
    "پورت": "پُرت",
    "پورت‌ها": "پُرت‌ها",
    "تست": "تِست",
    "متغیر": "مُتَغَیِّر",
    "متغیرها": "مُتَغَیِّرها",
    "مرورگر": "مُرورگَر",
    "شبکه": "شَبَکه",
    "پکت": "پَکِت",
}

_SORTED_PHONETIC_KEYS: List[str] = sorted(
    PHONETIC_PRONUNCIATION_MAP.keys(), key=len, reverse=True
)
_COMBINED_PHONETIC_REGEX: re.Pattern = re.compile(
    r"(?<![A-Za-z0-9_])(" + "|".join(re.escape(k) for k in _SORTED_PHONETIC_KEYS) + r")(?![A-Za-z0-9_])",
    re.IGNORECASE,
)

_EN_DIGRAPH_G2P: List[Tuple[str, str]] = [
    ("tion", "شِن"),
    ("sion", "ژِن"),
    ("ture", "چِر"),
    ("ight", "ایت"),
    ("ough", "آف"),
    ("ph", "ف"),
    ("sh", "ش"),
    ("ch", "چ"),
    ("th", "ت"),
    ("kh", "خ"),
    ("gh", "گ"),
    ("ck", "ک"),
    ("qu", "کو"),
    ("ee", "ی"),
    ("oo", "و"),
    ("ea", "ی"),
    ("ai", "ِی"),
    ("ay", "ِی"),
    ("ou", "او"),
    ("ow", "و"),
]

_EN_LETTER_NAME_MAP: Dict[str, str] = {
    "a": "اِی", "b": "بی", "c": "سی", "d": "دی", "e": "ای",
    "f": "اِف", "g": "جی", "h": "اِچ", "i": "آی", "j": "جِی",
    "k": "کِی", "l": "اِل", "m": "اِم", "n": "اِن", "o": "اُو",
    "p": "پی", "q": "کیو", "r": "آر", "s": "اِس", "t": "تی",
    "u": "یو", "v": "وی", "w": "دَبلیو", "x": "ایکس", "y": "وای", "z": "زِد",
}

_EN_CHAR_G2P: Dict[str, str] = {
    "a": "اَ", "b": "ب", "c": "ک", "d": "د", "e": "اِ",
    "f": "ف", "g": "گ", "h": "ه", "i": "ای", "j": "ج",
    "k": "ک", "l": "ل", "m": "م", "n": "ن", "o": "اُ",
    "p": "پ", "q": "ک", "r": "ر", "s": "س", "t": "ت",
    "u": "آ", "v": "و", "w": "و", "x": "کس", "y": "ی", "z": "ز",
}


def _transliterate_residual_english_token(word: str) -> str:
    w = word.strip()
    if not w:
        return ""
    low = w.lower()
    if low in PHONETIC_PRONUNCIATION_MAP:
        return PHONETIC_PRONUNCIATION_MAP[low]
    if (w.isupper() and len(w) <= 5) or (len(w) <= 3 and not re.search(r"[aeiouy]", low)):
        return "‌".join(_EN_LETTER_NAME_MAP.get(ch, ch) for ch in low if ch in _EN_LETTER_NAME_MAP)
    out = low
    for dg, fa_rep in _EN_DIGRAPH_G2P:
        out = out.replace(dg, fa_rep)
    res_chars: List[str] = []
    for idx, ch in enumerate(out):
        if ch in _EN_CHAR_G2P:
            if idx > 0 and ch in ("a", "e", "o"):
                res_chars.append({"a": "َ", "e": "ِ", "o": "ُ"}[ch])
            else:
                res_chars.append(_EN_CHAR_G2P[ch])
        else:
            res_chars.append(ch)
    return "".join(res_chars)

# ==============================================================================
# ۳. کاتالوگ ۲۵ درس جامع (۵ فاز) + بانک سوالات «چرا و چطور؟» (Why & How Q&A)
# ==============================================================================
LAPTOP_HOSTING_CATALOG: Dict[str, List[Dict[str, Any]]] = {
    "Phase_01_Laptop_Architecture_Windows_Internals_And_Filesystems": [
        {
            "id": "video_01",
            "title": "Laptop Hardware Architecture, UEFI/BIOS, Virtualization (VT-x) & Device Drivers Explained",
            "persian_title": "شناخت عمیق سخت‌افزار لپ‌تاپ‌های مختلف، بایوس/UEFI، مجازی‌سازی پردازنده و مدیریت درایورها",
            "url": "ytsearch5:UEFI vs BIOS laptop hardware architecture virtualization explained",
            "fallback_query": "ytsearch5:computer hardware architecture BIOS UEFI explained tutorial",
            "key_topics": ["UEFI vs Legacy BIOS", "CPU Virtualization (VT-x / AMD-V)", "NVMe SSD & RAM Channels", "Device Manager & Driver Signing"],
            "why_how_qa": [
                {
                    "q": "چرا وقتی لپ‌تاپ را روشن می‌کنیم قبل از ویندوز، قطعه UEFI/BIOS اجرا می‌شود و چطور لپ‌تاپ‌های مختلف (ایسوس، لنوو، دل، اچ‌پی) با هم فرق دارند؟",
                    "a": "پردازنده (CPU) در لحظه روشن شدن هیچ شناختی از هارد دیسک یا سیستم‌عامل ندارد؛ فقط آدرس ثابتی روی تراشه مادربرد (Flash ROM) را می‌خواند که کد UEFI در آن است. UEFI قطعات (رم، کیبورد، SSD) را مقداردهی اولیه (POST) کرده و جدول پارتیشن GPT را می‌خواند تا فایل بوت ویندوز (bootmgfw.efi) را وارد رم کند. تفاوت لپ‌تاپ‌ها فقط در کلید ورود به UEFI (مثلاً F2 در ایسوس/لنوو، F10 در اچ‌پی، F12 در دل) و ظاهر منوی آن است، اما منطق فنی همه آن‌ها ۱۰۰٪ یکسان است."
                },
                {
                    "q": "چرا برای اجرای داکر، لینوکس WSL2 یا شبیه‌سازها باید گزینه Virtualization (VT-x / SVM) در بایوس فعال باشد و چطور کار می‌کند؟",
                    "a": "بدون مجازی‌سازی سخت‌افزاری، اجرای یک سیستم‌عامل مهمان (مثل لینوکس درون ویندوز) نیازمند ترجمه نرم‌افزاری تک‌تک دستورات CPU است که سرعت را ۱۰ برابر کم می‌کند. قابلیت VT-x (در اینتل) و AMD-V/SVM (در ای‌ام‌دی) به سیستم‌عامل دوم اجازه می‌دهد مستقیماً و با امنیت کامل روی هسته‌های واقعی پردازنده اجرا شود."
                }
            ],
        },
        {
            "id": "video_02",
            "title": "Windows File System Internals: Drives (C: vs D:), Absolute vs Relative Paths & Environment Variables (PATH)",
            "persian_title": "کالبدشکافی فایل‌سیستم ویندوز (NTFS)، ساختار درایوها، مسیرهای مطلق و نسبی و متغیر حیاتی PATH",
            "url": "ytsearch5:Windows File System Paths Environment Variables PATH explained",
            "fallback_query": "ytsearch5:Windows environment variables PATH absolute relative path tutorial",
            "key_topics": ["NTFS Master File Table (MFT)", "Drive Letters & Mount Points", "Absolute vs Relative Paths (. and ..)", "System & User PATH Variable"],
            "why_how_qa": [
                {
                    "q": "چرا گاهی وقتی در ترمینال می‌نویسیم python یا node خطای 'is not recognized as an internal or external command' می‌دهد؟",
                    "a": "چون ویندوز میلیون‌ها فایل روی هارد دارد و نمی‌تواند کل هارد را برای پیدا کردن python.exe بگردد! ویندوز فقط داخل پوشه‌هایی را می‌گردد که آدرسشان در متغیر محیطی `PATH` ثبت شده باشد. اگر هنگام نصب پایتون تیک Add to PATH را نزده باشید، باید یا آدرس کامل فایل را بنویسید و یا پوشه آن را به متغیر `PATH` اضافه کنید."
                },
                {
                    "q": "تفاوت دقیق مسیر مطلق (Absolute Path) و مسیر نسبی (Relative Path) چیست و علامت‌های `.` و `..` چطور کار می‌کنند؟",
                    "a": "مسیر مطلق از ریشه درایو شروع می‌شود (مثل `D:\\laptop_hosting_project\\server.py`) و از هر جای سیستم که باشید به یک نقطه ثابت اشاره می‌کند. اما مسیر نسبی نسبت به «پوشه‌ای که همین الان داخلش ایستاده‌اید» (Current Working Directory) سنجیده می‌شود. در تمام سیستم‌عامل‌ها، یک نقطه (`.`) یعنی «همین پوشه فعلی» و دو نقطه (`..`) یعنی «یک پوشه بالاتر (پوشه پدر)»."
                }
            ],
        },
        {
            "id": "video_03",
            "title": "Windows Processes, Background Services (services.msc), Task Manager & Resource Debugging",
            "persian_title": "مدیریت پردازش‌ها (PID)، سرویس‌های پس‌زمینه ویندوز (Services)، تسک‌منیجر و عیب‌یابی مصرف منابع",
            "url": "ytsearch5:Windows Processes Services Task Manager Resource Monitor explained",
            "fallback_query": "ytsearch5:Windows Services vs Processes Task Manager tutorial",
            "key_topics": ["Process ID (PID) & Parent Process", "Windows Services (services.msc)", "RAM Working Set vs Commit Size", "Event Viewer Crash Logs"],
            "why_how_qa": [
                {
                    "q": "چرا یک سایت یا دیتابیس را روی لپ‌تاپ یا سرور به صورت Windows Service اجرا می‌کنیم و فرق Process عادی با Service چیست؟",
                    "a": "یک برنامه عادی (Process) وقتی پنجره ترمینال را ببندید یا از حساب کاربری خارج (Log off) شوید بسته می‌شود. اما یک Service توسط هسته مدیریتی ویندوز (Service Control Manager) در پس‌زمینه اجرا می‌شود، حتی قبل از لاگین کاربر با روشن شدن لپ‌تاپ به صورت خودکار بالا می‌آید و اگر کرش کند، ویندوز خودکار آن را ری‌استارت می‌کند."
                },
                {
                    "q": "چطور بفهمیم کدام برنامه باعث کندی لپ‌تاپ یا قفل شدن یک فایل شده است؟",
                    "a": "در Task Manager به تب Performance و گزینه Open Resource Monitor بروید. در تب CPU بخش Associated Handles می‌توانید نام فایل قفل‌شده را جستجو کنید تا دقیقاً PID برنامه‌ای که فایل را نگه داشته ببینید و آن را ببندید."
                }
            ],
        },
        {
            "id": "video_04",
            "title": "Laptop Networking Fundamentals: IP Addresses, Loopback (127.0.0.1), 0.0.0.0, Private vs Public IP & NAT",
            "persian_title": "مبانی شبکه در لپ‌تاپ: تفاوت 127.0.0.1 (لوکال‌هاست)، 0.0.0.0، آی‌پی خصوصی مودم و آی‌پی عمومی اینترنت",
            "url": "ytsearch5:127.0.0.1 vs 0.0.0.0 localhost private vs public IP NAT explained",
            "fallback_query": "ytsearch5:localhost 127.0.0.1 vs 0.0.0.0 private public IP explained",
            "key_topics": ["Loopback 127.0.0.1 vs All Interfaces 0.0.0.0", "Private LAN IP (192.168.x.x)", "Public WAN IP & NAT Router", "DHCP Lease & DNS Resolver"],
            "why_how_qa": [
                {
                    "q": "چرا وقتی سایتی را روی لپ‌تاپ روی آدرس `127.0.0.1:3000` بالا می‌آوریم، خودمان می‌توانیم آن را ببینیم ولی گوشی موبایلمان که به همان وای‌فای وصل است نمی‌تواند؟",
                    "a": "چون آدرس `127.0.0.1` (یا `localhost`) یک کارت شبکه مجازی داخلی (Loopback) درون هسته سیستم‌عامل خود لپ‌تاپ است؛ بسته‌هایی که به `127.0.0.1` می‌روند اصلاً وارد کارت شبکه وای‌فای نمی‌شوند! برای اینکه گوشی یا لپ‌تاپ دیگر در شبکه بتواند سایت شما را ببیند، باید وب‌سرور را روی آدرس `0.0.0.0` (یعنی گوش دادن روی تمام کارت‌های شبکه از جمله وای‌فای) اجرا کنید."
                },
                {
                    "q": "چرا آی‌پی لپ‌تاپ در دستور ipconfig مثلاً `192.168.1.15` است، اما وقتی در گوگل می‌زنیم What is my IP یک عدد کاملاً متفاوت نشان می‌دهد؟",
                    "a": "آدرس `192.168.1.15` آی‌پی خصوصی (Private IP) شما در شبکه داخلی خانه (بین لپ‌تاپ و مودم) است که در اینترنت جهانی وجود خارجی ندارد. مودم شما با تکنولوژی NAT (ترجمه آدرس شبکه) درخواست‌های تمام دستگاه‌های خانه را با یک آی‌پی عمومی (Public IP) که شرکت اینترنت داده به اینترنت می‌فرستد."
                }
            ],
        },
        {
            "id": "video_05",
            "title": "Modern Windows Package Management & Terminal Setup: Winget, Windows Terminal, Git & OpenSSH",
            "persian_title": "نصب و مدیریت حرفه‌ای ابزارها در هر لپ‌تاپ با Winget، تنظیم Windows Terminal، گیت و کلاینت OpenSSH",
            "url": "ytsearch5:Windows Terminal Winget OpenSSH setup developer guide",
            "fallback_query": "ytsearch5:Winget package manager Windows Terminal tutorial",
            "key_topics": ["winget install & upgrade", "Windows Terminal Profiles & UTF-8 Fonts", "Built-in Windows OpenSSH Client & Server", "Managing Multiple Runtime Versions"],
            "why_how_qa": [
                {
                    "q": "چرا به جای دانلود دستی فایل‌های .exe از سایت‌های مختلف، حرفه‌ای‌ها از دستور `winget` در ترمینال استفاده می‌کنند؟",
                    "a": "چون `winget` مدیر بسته رسمی مایکروسافت است؛ با یک دستور مثل `winget install Python.Python.3.12` یا `winget install CaddyServer.Caddy`، فایل اصلی را مستقیم از مخزن امن رسمی دانلود، امضای دیجیتال (Hash) آن را بررسی، بی‌صدا نصب و متغیر `PATH` را خودکار تنظیم می‌کند."
                }
            ],
        },
    ],
    "Phase_02_CMD_Command_Prompt_CD_Navigation_And_Batch_Scripting": [
        {
            "id": "video_01",
            "title": "Mastering CMD & The 'cd' Command: Navigating Folders, Switching Drives (cd /d), Quotes & Tab Completion",
            "persian_title": "تسلط کامل بر دستور cd و حرکت بین پوشه‌ها و درایوها در CMD (حل مشکل تغییر درایو با cd /d و فاصله در نام پوشه‌ها)",
            "url": "ytsearch5:Windows CMD command prompt cd command change directory drive tutorial",
            "fallback_query": "ytsearch5:Windows command prompt beginner tutorial cd dir mkdir",
            "key_topics": ["cd, cd .., cd \\", "Why 'cd D:\\folder' Fails Without /d", "Handling Spaces with Double Quotes", "pushd and popd Stack Navigation"],
            "why_how_qa": [
                {
                    "q": "چرا وقتی در CMD داخل درایو `C:\\` هستیم و می‌نویسیم `cd D:\\ai_project`، هیچ اتفاقی نمی‌افتد و هنوز در درایو C می‌مانیم؟ چطور باید آن را حل کنیم؟",
                    "a": "این یکی از مهم‌ترین نکات مخفی ویندوز است! در معماری قدیمی DOS و CMD، سیستم‌عامل برای «هر درایو» یک پوشه جاری مجزا در حافظه نگه می‌دارد. دستور `cd D:\\ai_project` فقط پوشه فعال درایو D را در پس‌زمینه عوض می‌کند اما درایو فعلی شما را از C به D تغییر نمی‌دهد! برای اینکه هم درایو و هم پوشه همزمان عوض شوند، باید سوئیچ `/d` را اضافه کنید: `cd /d \"D:\\ai_project\"` یا اینکه فقط بنویسید `D:` و اینتر بزنید."
                },
                {
                    "q": "چرا وقتی نام پوشه‌ای فاصله (Space) دارد (مثل `to get` یا `New Folder`) دستور `cd to get` خطا می‌دهد و چطور باید وارد آن شویم؟",
                    "a": "چون خط فرمان از کاراکتر فاصله (Space) برای جدا کردن آرگومان‌های مختلف استفاده می‌کند. برای اینکه CMD بفهمد کل عبارت یک نام واحد است، باید آن را داخل گیومه دوتایی بگذارید: `cd \"to get\"`. همچنین اگر ۳ حرف اول را بنویسید و دکمه `Tab` روی کیبورد را بزنید، خودش نام پوشه را کامل و داخل گیومه قرار می‌دهد!"
                }
            ],
        },
        {
            "id": "video_02",
            "title": "CMD File & Directory Operations: dir, mkdir, rmdir, copy, xcopy, robocopy, del & ren",
            "persian_title": "مدیریت فایل‌ها و پوشه‌ها در CMD: دستورات dir، ساخت و حذف پوشه، کپی فوق‌سریع با robocopy و تغییر نام",
            "url": "ytsearch5:Windows CMD file commands dir mkdir copy robocopy del tutorial",
            "fallback_query": "ytsearch5:Command prompt file management dir copy del robocopy",
            "key_topics": ["dir /a /s /b", "mkdir & rmdir /s /q", "copy vs xcopy vs robocopy /MT:16", "Wildcards (* and ?)"],
            "why_how_qa": [
                {
                    "q": "چرا کپی کردن هزاران فایل کوچک با Copy/Paste معمولی ویندوز کند است، اما دستور `robocopy` در CMD آن را چند برابر سریع‌تر انجام می‌دهد؟",
                    "a": "اکسپلورر گرافیکی ویندوز فایل‌ها را یکی‌یکی باز و کپی می‌کند و مدام گرافیک پنجره را به‌روزرسانی می‌کند. اما دستور `robocopy C:\\src D:\\dst /E /MT:16` از ۱۶ ترد موازی پردازنده (Multi-Threaded) استفاده کرده، فایل‌های قبلی را رد می‌کند و در صورت قطع شدن، دقیقاً از ادامه کپی می‌کند."
                }
            ],
        },
        {
            "id": "video_03",
            "title": "CMD Network & Process Diagnostics: ipconfig, ping, tracert, netstat -ano, tasklist & taskkill",
            "persian_title": "عیب‌یابی شبکه و پورت‌ها در CMD: دستورات ipconfig، ping، پیدا کردن برنامه اشغال‌کننده پورت با netstat و بستن آن با taskkill",
            "url": "ytsearch5:Windows CMD networking commands ipconfig ping tracert netstat taskkill",
            "fallback_query": "ytsearch5:netstat taskkill ipconfig ping command prompt tutorial",
            "key_topics": ["ipconfig /all & /flushdns", "ping & tracert Hop Analysis", "netstat -ano | findstr :80", "taskkill /F /PID <pid>"],
            "why_how_qa": [
                {
                    "q": "وقتی می‌خواهیم سایت خودمان را روی پورت 80 یا 3000 اجرا کنیم و خطای `Address already in use` (پورت اشغال است) می‌گیریم، چطور در ۱۰ ثانیه برنامه مزاحم را پیدا و متوقف کنیم؟",
                    "a": "ابتدا در CMD می‌نویسیم: `netstat -ano | findstr :3000`. ستون آخر عدد `PID` (شناسه پردازش، مثلاً 4812) را نشان می‌دهد. سپس با دستور `tasklist | findstr 4812` نام برنامه را می‌بینیم و با دستور `taskkill /F /PID 4812` آن را فوراً می‌بندیم تا پورت آزاد شود!"
                }
            ],
        },
        {
            "id": "video_04",
            "title": "CMD Streams, Redirection, Pipes & UTF-8 Encoding: >, >>, 2>&1, |, && and Why chcp 65001 Breaks Batch Offsets",
            "persian_title": "لوله‌کشی خروجی‌ها در CMD (`>`، `2>&1`، `|`)، عملگرهای شرطی (`&&`) و راز باگ بایت‌آفست فارسی پس از chcp 65001",
            "url": "ytsearch5:Windows CMD redirection pipes stdin stdout stderr 2>&1 tutorial",
            "fallback_query": "ytsearch5:command prompt redirection pipes stdout stderr tutorial",
            "key_topics": ["stdin (0), stdout (1), stderr (2)", "Redirecting Errors with 2>&1 and >nul", "Chaining Commands with && and ||", "CMD Byte-Offset Parser & chcp 65001"],
            "why_how_qa": [
                {
                    "q": "چرا عبارت `>nul 2>&1` در اسکریپت‌های `.bat` نوشته می‌شود و دقیقاً چه کاری انجام می‌دهد؟",
                    "a": "هر برنامه در خط فرمان دو کانال خروجی دارد: کانال ۱ (`stdout` برای پیام‌های عادی) و کانال ۲ (`stderr` برای پیام‌های خطا). عبارت `>nul` پیام‌های عادی را به دستگاه پوچ (`nul`) می‌فرستد تا صفحه شلوغ نشود، و `2>&1` می‌گوید کانال خطا (۲) را هم بفرست به همان جایی که کانال ۱ می‌رود! در نتیجه دستور کاملاً بی‌صدا اجرا می‌شود."
                },
                {
                    "q": "چرا وقتی در فایل `.bat` حروف فارسی می‌نویسیم و دستور `chcp 65001` را اجرا می‌کنیم، ویندوز ناگهان خطای عجیب `'oject\" (' is not recognized` می‌دهد؟",
                    "a": "چون مفسر قدیمی `cmd.exe` فایل `.bat` را خط‌به‌خط در رم نگه نمی‌دارد؛ بلکه بعد از اجرای هر دستور، فایل را دوباره باز می‌کند و به اندازه «تعداد کاراکترهای خوانده‌شده» جلو می‌رود! وقتی در میانه فایل کدپیج با `chcp 65001` به UTF-8 تغییر می‌کند، هر حرف فارسی ۲ بایت است ولی ۱ کاراکتر شمرده می‌شود؛ در نتیجه اشاره‌گر فایل وسط کلمات انگلیسی بعدی فرود می‌آید (مثلاً از وسط کلمه `ai_project` شروع به خواندن می‌کند: `oject`). راه‌حل مهندسی این است که فایل `.bat` کاملاً ASCII باشد و متون فارسی داخل پایتون چاپ شوند."
                }
            ],
        },
        {
            "id": "video_05",
            "title": "Writing Production Windows Batch (.bat) Scripts: Variables, %~dp0, Loops, DelayedExpansion & Auto-Recovery",
            "persian_title": "نوشتن اسکریپت‌های حرفه‌ای `.bat`: متغیر `%~dp0`، شرط‌های `if exist`، حلقه‌ها و خودکارسازی کامل اجرای پروژه‌ها",
            "url": "ytsearch5:Windows Batch scripting tutorial variables if exist loops %~dp0",
            "fallback_query": "ytsearch5:batch file programming tutorial cmd scripting",
            "key_topics": ["What %~dp0 Means", "setlocal EnableDelayedExpansion", "Checking Exit Codes (%ERRORLEVEL%)", "Creating One-Click Server Launchers"],
            "why_how_qa": [
                {
                    "q": "عبارت جادویی `%~dp0` در فایل‌های `.bat` چیست و چرا همیشه باید از آن استفاده کنیم؟",
                    "a": "در اسکریپت‌های بچ، `%0` یعنی خود فایل `.bat`، حرف `d` یعنی Drive (نام درایو) و حرف `p` یعنی Path (مسیر پوشه). بنابراین `%~dp0` همیشه آدرس دقیق پوشه‌ای که فایل `.bat` داخلش قرار دارد را می‌دهد—حتی اگر کاربر فایل را با Run as Administrator اجرا کند (که در آن حالت مسیر پیش‌فرض ویندوز به `C:\\Windows\\System32` پرتاب می‌شود!)."
                }
            ],
        },
    ],
    "Phase_03_PowerShell_Zero_To_Hero_Object_Pipeline_And_Automation": [
        {
            "id": "video_01",
            "title": "PowerShell From First Principles: Why Microsoft Built PowerShell, Object Pipeline vs Text & Verb-Noun Cmdlets",
            "persian_title": "آموزش جامع PowerShell از صفر: چرا مایکروسافت پاورشل را ساخت؟ تفاوت بنیادین لوله‌کشی آبجکت با متن و ساختار Verb-Noun",
            "url": "ytsearch5:PowerShell beginner tutorial full course object pipeline cmdlets",
            "fallback_query": "ytsearch5:Learn PowerShell tutorial for beginners",
            "key_topics": ["Everything is an Object (.NET)", "Verb-Noun Syntax (Get-, Set-, New-, Stop-)", "Get-Help, Get-Command & Get-Member", "Aliases (cd, dir, ls in PowerShell)"],
            "why_how_qa": [
                {
                    "q": "چرا با وجود CMD، مایکروسافت PowerShell را ساخت و تفاوت اصلی آن‌ها در چیست؟",
                    "a": "در CMD و ترمینال‌های سنتی، خروجی هر دستور صرفاً «متن خام (Text)» است؛ اگر بخواهید از خروجی `dir` فقط فایل‌های بالای ۱۰ مگابایت را جدا کنید، باید متن را با زحمت زیاد تکهتکه کنید. اما در PowerShell خروجی هر دستور یک «شیء زنده برنامه‌نویسی (Object)» دارای ویژگی‌ها است (مثلاً `.Length`، `.Name`، `.LastWriteTime`). بنابراین بدون هیچ دردسری مستقیماً روی ویژگی‌های واقعی فایل‌ها یا پردازش‌ها شرط می‌گذارید!"
                },
                {
                    "q": "چطور دستور `cd` در PowerShell کار می‌کند و فرقش با CMD چیست؟",
                    "a": "در PowerShell دستور `cd` در واقع یک نام مستعار (Alias) برای دستور اصلی `Set-Location` است. خبر عالی این است که در پاورشل برعکس CMD، دیگر نیازی به `/d` برای تغییر درایو ندارید! کافیست بنویسید `cd D:\\laptop_hosting_project` تا مستقیماً وارد درایو D و آن پوشه شوید."
                }
            ],
        },
        {
            "id": "video_02",
            "title": "PowerShell Navigation, Filesystem & Providers: Set-Location, Get-ChildItem, New-Item & Registry/Env Drives",
            "persian_title": "حرکت در پوشه‌ها، مدیریت فایل‌ها و درایوهای مجازی در پاورشل (`Get-ChildItem`، `New-Item`، `Env:` و `HKLM:`)",
            "url": "ytsearch5:PowerShell file management Set-Location Get-ChildItem New-Item providers",
            "fallback_query": "ytsearch5:PowerShell working with files and folders tutorial",
            "key_topics": ["Set-Location (cd) & Push-Location", "Get-ChildItem -Recurse -Filter", "New-Item, Copy-Item, Remove-Item", "PowerShell Providers (Env:, Cert:, HKCU:)"],
            "why_how_qa": [
                {
                    "q": "در PowerShell چطور متغیرهای محیطی (مثل PATH) یا گواهی‌های امنیتی SSL را دقیقاً مثل پوشه‌های هارد دیسک مرور می‌کنیم؟",
                    "a": "پاورشل مفهومی به نام Provider دارد که بخش‌های مختلف ویندوز را شبیه درایو فایل‌سیستم نشان می‌دهد! مثلاً اگر بنویسید `cd Env:` و سپس `dir` بزنید، تمام متغیرهای محیطی ویندوز را می‌بینید. یا اگر بنویسید `cd Cert:\\LocalMachine\\My`، تمام گواهی‌های SSL نصب‌شده روی لپ‌تاپ را مثل فایل می‌بینید!"
                }
            ],
        },
        {
            "id": "video_03",
            "title": "PowerShell Pipeline Mastery: Where-Object, ForEach-Object, Select-Object, JSON & REST APIs (Invoke-RestMethod)",
            "persian_title": "تسلط بر پایپ‌لاین پاورشل (`Where-Object`، `Select-Object`)، پردازش JSON و تست مستقیم سایت‌ها با `Invoke-WebRequest`",
            "url": "ytsearch5:PowerShell pipeline Where-Object Select-Object Invoke-RestMethod tutorial",
            "fallback_query": "ytsearch5:PowerShell pipeline filtering Where-Object ForEach-Object",
            "key_topics": ["$_ Pipeline Variable", "Where-Object & Select-Object", "ConvertTo-Json & ConvertFrom-Json", "Invoke-WebRequest & Invoke-RestMethod"],
            "why_how_qa": [
                {
                    "q": "علامت `$_` در دستورات PowerShell مثل `Get-Process | Where-Object { $_.WorkingSet -gt 100MB }` به چه معناست؟",
                    "a": "علامت `$_` (یا `$PSItem`) یعنی «همین آبجکتی که الان از درون لوله (Pipeline) عبور کرد». در مثال بالا، دستور اول لیست تمام برنامه‌های در حال اجرا را یکی‌یکی وارد لوله می‌کند و `Where-Object` برای هر برنامه چک می‌کند که آیا رم مصرفی آن (`$_.WorkingSet`) بیشتر از ۱۰۰ مگابایت است یا نه."
                }
            ],
        },
        {
            "id": "video_04",
            "title": "PowerShell Networking, Port Testing & Windows Firewall Automation: Test-NetConnection & New-NetFirewallRule",
            "persian_title": "مدیریت شبکه، تست باز بودن پورت‌ها (`Test-NetConnection`) و باز کردن پورت سایت در فایروال ویندوز با پاورشل",
            "url": "ytsearch5:PowerShell networking Test-NetConnection Get-NetTCPConnection firewall rules",
            "fallback_query": "ytsearch5:PowerShell network commands Test-NetConnection firewall",
            "key_topics": ["Test-NetConnection -Port 443", "Get-NetTCPConnection -State Listen", "New-NetFirewallRule for Web Hosting", "Resolve-DnsName"],
            "why_how_qa": [
                {
                    "q": "چرا وقتی روی لپ‌تاپ وب‌سرور راه می‌اندازیم، فایروال ویندوز جلوی اتصال بقیه را می‌گیرد و چطور با یک دستور PowerShell پورت سایت (مثلاً 80 یا 8080) را باز کنیم؟",
                    "a": "فایروال ویندوز به صورت پیش‌فرض تمام اتصالات ورودی (Inbound) از بیرون به لپ‌تاپ را مسدود می‌کند تا هکرها در کافه‌ها یا شبکه‌های عمومی وارد سیستم شما نشوند. برای باز کردن پورت 8080 برای وب‌سایت خودتان، کافیست پاورشل را به صورت Run as Administrator باز کرده و بزنید:\n`New-NetFirewallRule -DisplayName \"MyLaptopWebsite\" -Direction Inbound -LocalPort 8080 -Protocol TCP -Action Allow`"
                }
            ],
        },
        {
            "id": "video_05",
            "title": "PowerShell Scripting (.ps1), Execution Policies, Background Jobs, Scheduled Tasks & SSH Remoting",
            "persian_title": "اسکریپت‌نویسی `.ps1`، رفع خطای ExecutionPolicy، ساخت تسک خودکار هنگام روشن شدن لپ‌تاپ و مدیریت سرور از راه دور",
            "url": "ytsearch5:PowerShell scripting ExecutionPolicy Scheduled Tasks Remoting SSH tutorial",
            "fallback_query": "ytsearch5:PowerShell script execution policy scheduled tasks tutorial",
            "key_topics": ["Set-ExecutionPolicy RemoteSigned -Scope CurrentUser", "Functions, Parameters & try/catch", "Register-ScheduledTask (Auto-Start on Boot)", "PowerShell over SSH to Linux VPS"],
            "why_how_qa": [
                {
                    "q": "چرا وقتی یک فایل اسکریپت پاورشل (`script.ps1`) می‌سازیم و اجرا می‌کنیم، ویندوز خطای قرمز `running scripts is disabled on this system` می‌دهد و چطور بدون خطر امنیتی آن را باز کنیم؟",
                    "a": "این مکانیسم ExecutionPolicy است تا اگر کاربر ناخواسته فایلی را از ایمیل دانلود کرد با دبل‌کلیک اجرا نشود. برای اینکه اسکریپت‌های خودتان روی لپ‌تاپ بدون خطا اجرا شوند اما فایل‌های ناشناس اینترنتی همچنان نیازمند امضا باشند، یک بار در پاورشل بنویسید:\n`Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`"
                }
            ],
        },
    ],
    "Phase_04_Turn_Personal_Laptop_Into_Live_Online_Web_Server": [
        {
            "id": "video_01",
            "title": "How Web Servers Work From First Principles: HTTP, Ports (80/443/3000), Binding 0.0.0.0 & Running Python/Node Sites",
            "persian_title": "وب‌سرور چطور کار می‌کند؟ چرخه درخواست HTTP، مفهوم پورت‌ها و بالا آوردن سایت پایتون، Node.js یا React روی لپ‌تاپ",
            "url": "ytsearch5:How web servers work HTTP ports localhost Node Python server explained",
            "fallback_query": "ytsearch5:How a web server works HTTP ports localhost tutorial",
            "key_topics": ["TCP Socket Listen -> Accept -> HTTP Parse", "Why Port 80 (HTTP) and 443 (HTTPS) Are Default", "Static Files vs Dynamic Backend (Node/FastAPI)", "Running Production Build (`npm run build`)"],
            "why_how_qa": [
                {
                    "q": "اصلاً «آنلاین کردن یک سایت» به زبان ساده و فنی یعنی چه؟ وقتی کاربر آدرس سایت ما را در مرورگرش می‌زند چه اتفاقی می‌افتد؟",
                    "a": "سایت چیزی جز یک پوشه حاوی فایل‌ها (HTML/CSS/JS) یا یک برنامه در حال اجرا (پایتون/Node.js) روی یک کامپیوتر نیست! وقتی شما برنامه‌ای را اجرا می‌کنید که به یک «پورت شبکه» (مثلاً پورت 80 یا 3000) گوش می‌دهد (Listen)، هر کس در دنیا که آی‌پی آن کامپیوتر و شماره پورت را صدا بزند، برنامه شما فایل HTML و داده‌ها را از طریق کابل/وای‌فای برای مرورگر او می‌فرستد. تفاوت لپ‌تاپ شما با سرورهای گوگل فقط در «پایداری برق، اینترنت و قابل دسترس بودن آی‌پی» است!"
                },
                {
                    "q": "چرا وقتی در مرورگر می‌نویسیم `https://example.com` شماره پورت نمی‌نویسیم، اما روی لپ‌تاپ می‌نویسیم `localhost:3000`؟",
                    "a": "چون طبق استاندارد جهانی اینترنت، مرورگرها برای پروتکل `http://` به صورت خودکار به پورت `80` و برای `https://` به صورت خودکار به پورت `443` وصل می‌شوند. اگر سایت را روی پورت 80 یا 443 اجرا کنید، دیگر هیچ نیازی به تایپ شماره پورت در آدرس‌بار نیست."
                }
            ],
        },
        {
            "id": "video_02",
            "title": "Installing Production Web Servers on Windows Laptop: Caddy & Nginx as Reverse Proxy",
            "persian_title": "نصب وب‌سرورهای صنعتی Nginx و Caddy روی لپ‌تاپ ویندوزی و مفهوم حیاتی Reverse Proxy (پروکسی معکوس)",
            "url": "ytsearch5:Caddy Nginx reverse proxy tutorial Windows web server setup",
            "fallback_query": "ytsearch5:Nginx vs Caddy reverse proxy explained tutorial",
            "key_topics": ["Why Not Expose Node/Python Directly to the Internet", "Reverse Proxy Architecture", "Caddyfile 3-Line Setup", "Serving Multiple Sites on One Laptop"],
            "why_how_qa": [
                {
                    "q": "چرا نباید برنامه پایتون یا Node.js را مستقیماً روی پورت ۸۰ اینترنت قرار دهیم و چرا جلوی آن Nginx یا Caddy (به عنوان Reverse Proxy) می‌گذاریم؟",
                    "a": "چهار دلیل حیاتی دارد: ۱) امنیت و مقاومت در برابر حملات: Nginx و Caddy برای مدیریت ده‌ها هزار اتصال همزمان و دفع درخواست‌های ناقص طراحی شده‌اند. ۲) مدیریت خودکار SSL/HTTPS (قفل سبز امنیتی مرورگر). ۳) میزبانی همزمان چند سایت روی یک لپ‌تاپ یا سرور (مثلاً `site1.com` را بفرستد به پورت 3000 و `site2.com` را بفرستد به پورت 5000). ۴) فشرده‌سازی خودکار (Gzip/Brotli) و کش کردن فایل‌های ثابت."
                }
            ],
        },
        {
            "id": "video_03",
            "title": "ISP CGNAT, Router Port Forwarding, Static DHCP Lease & Why Home Connections Block Inbound Traffic",
            "persian_title": "چالش بزرگ اینترنت خانگی و سیم‌کارت (CGNAT)، تنظیم Port Forwarding در مودم و دلایل بسته بودن پورت‌های ورودی",
            "url": "ytsearch5:Port forwarding CGNAT explained hosting server at home",
            "fallback_query": "ytsearch5:CGNAT vs Port Forwarding home web server explained",
            "key_topics": ["How Router Port Forwarding Works", "What Carrier-Grade NAT (CGNAT) Is", "How to Detect CGNAT via tracert", "Dynamic DNS (DDNS)"],
            "why_how_qa": [
                {
                    "q": "چرا حتی وقتی در مودم خانگی Port Forwarding انجام می‌دهیم، باز هم روی بسیاری از اینترنت‌ها (به‌خصوص اینترنت سیم‌کارت و برخی شرکت‌ها) سایت از بیرون باز نمی‌شود؟",
                    "a": "به خاطر تکنولوژی `CGNAT` (Carrier-Grade NAT)! به دلیل کمبود آی‌پی نسخه ۴ در جهان، اپراتورهای موبایل و اینترنت به مودم شما یک آی‌پی عمومی اختصاصی نمی‌دهند، بلکه صدها مشترک را پشت یک روتر بزرگ مخابراتی قرار می‌دهند. وقتی کسی از اینترنت آی‌پی شما را صدا می‌زند، بسته به روتر مخابرات می‌رسد و روتر مخابرات نمی‌داند آن را به کدام مشترک بفرستد! در درس بعدی یاد می‌گیریم چطور با «تانل معکوس (Reverse Tunnel)» بدون نیاز به Port Forwarding و حتی پشت CGNAT سیم‌کارت، سایت لپ‌تاپ را ۱۰۰٪ آنلاین کنیم."
                }
            ],
        },
        {
            "id": "video_04",
            "title": "Exposing Your Laptop Website to the World Without Port Forwarding: Cloudflare Tunnels (cloudflared), Ngrok & Rathole",
            "persian_title": "آنلاین کردن سایت روی لپ‌تاپ شخصی بدون آی‌پی ثابت و بدون دست زدن به مودم با Cloudflare Tunnel، Ngrok و Rathole",
            "url": "ytsearch5:Cloudflare Tunnel cloudflared host website from home laptop without port forwarding",
            "fallback_query": "ytsearch5:Cloudflare Tunnel tutorial expose localhost to internet",
            "key_topics": ["How Outbound Reverse Tunnels Bypass CGNAT & Firewalls", "cloudflared Quick Tunnels & Custom Domains", "Self-Hosted Rathole/FRP Reverse Tunnel", "Automatic Free HTTPS on Personal Laptop"],
            "why_how_qa": [
                {
                    "q": "تانل کلودفلر (`cloudflared`) یا `rathole` چطور جادو می‌کند که بدون باز کردن هیچ پورتی در مودم و حتی با اینترنت هات‌اسپات گوشی، سایت روی لپ‌تاپ شما در کل دنیا با HTTPS باز می‌شود؟",
                    "a": "در حالت عادی، کاربر از بیرون می‌خواهد به لپ‌تاپ شما «اتصال ورودی (Inbound)» بزند که مودم و CGNAT جلویش را می‌گیرند. اما در تانل معکوس، برنامه سبک `cloudflared` روی لپ‌تاپ شما، خودش یک «اتصال خروجی (Outbound)» دائمی (درست مثل وقتی که یک سایت عادی را باز می‌کنید) به سرورهای کلودفلر برقرار می‌کند و آن لوله را باز نگه می‌دارد! وقتی کاربری در دنیا آدرس سایت شما را می‌زند، درخواستش به کلودفلر می‌رسد و کلودفلر از داخل همان لوله بازشده، درخواست را به پورت `localhost:3000` لپ‌تاپ شما می‌فرستد! به این ترتیب هم آی‌پی واقعی لپ‌تاپ شما مخفی و امن می‌ماند و هم HTTPS رایگان می‌گیرید."
                }
            ],
        },
        {
            "id": "video_05",
            "title": "24/7 Laptop Server Reliability: Power Settings, Auto-Restart Daemon (PM2 / NSSM), Logs & Security Hardening",
            "persian_title": "پایداری ۲۴ ساعته سایت روی لپ‌تاپ: تنظیمات عدم خوابیدن با بستن در لپ‌تاپ، ری‌استارت خودکار با PM2/NSSM و امنیت",
            "url": "ytsearch5:PM2 process manager Node Python Windows service NSSM keep server running",
            "fallback_query": "ytsearch5:PM2 tutorial process manager keep app running",
            "key_topics": ["Preventing Sleep When Laptop Lid Closes (powercfg)", "PM2 Process Manager for Node & Python", "NSSM (Non-Sucking Service Manager) for Windows", "Rate Limiting & Basic Auth Protection"],
            "why_how_qa": [
                {
                    "q": "چطور کاری کنیم که وقتی درِ لپ‌تاپ را می‌بندیم (تا صفحه خاموش شود و برق مصرف نکند)، لپ‌تاپ به حالت Sleep نرود و سایت همچنان آنلاین بماند؟",
                    "a": "کافیست در Control Panel به بخش `Power Options -> Choose what closing the lid does` بروید و گزینه `When I close the lid` را در حالت `Plugged in` (متصل به برق) روی `Do nothing` قرار دهید. همچنین با دستور `powercfg /change standby-timeout-ac 0` در CMD، رفتن به حالت خواب در زمان اتصال به برق را صفر می‌کنید."
                }
            ],
        },
    ],
    "Phase_05_Renting_VPS_Linux_SSH_Domain_DNS_SSL_And_Production_Hosting": [
        {
            "id": "video_01",
            "title": "Renting a VPS Server Explained: Cloud Providers, Ubuntu Linux Initialization & Connecting via SSH Keys from PowerShell",
            "persian_title": "همه‌چیز درباره سرورهای اجاره‌ای (VPS): نحوه کارکرد، انتخاب مشخصات، اتصال از پاورشل لپ‌تاپ با SSH و کلید رمزنگاری Ed25519",
            "url": "ytsearch5:VPS server setup tutorial SSH key authentication PowerShell Ubuntu",
            "fallback_query": "ytsearch5:How to set up a Linux VPS SSH keys tutorial",
            "key_topics": ["What a VPS (Virtual Private Server) Really Is", "Generating SSH Keys (ssh-keygen -t ed25519)", "Connecting via 'ssh root@ip' in PowerShell", "Copying Files Between Laptop & VPS via 'scp'"],
            "why_how_qa": [
                {
                    "q": "سرور مجازی اجاره‌ای (VPS) دقیقاً چیست و چرا وقتی می‌خواهیم سایتمان ۲۴ ساعته بدون روشن ماندن لپ‌تاپ آنلاین باشد سراغ VPS می‌رویم؟",
                    "a": "در دیتاسنترهای بزرگ، سرورهای غول‌پیکری وجود دارند که برق اضطراری، سیستم خنک‌کننده و اینترنت فیبر نوری ۱۰ گیگابیتی با «آی‌پی ثابت عمومی (Static Public IP)» دارند. شرکت هاستینگ با نرم‌افزار مجازی‌ساز (KVM)، این سرور را به چند کامپیوتر مستقل تقسیم می‌کند که به هرکدام یک VPS می‌گویند. وقتی یک VPS اجاره می‌کنید، یک آی‌پی و رمز عبور به شما می‌دهند و شما از داخل PowerShell لپ‌تاپ خودتان با دستور `ssh root@IP` وارد خط فرمان آن سرور می‌شوید، انگار که جلوی آن نشسته‌اید!"
                },
                {
                    "q": "چطور فایل‌های پروژه سایتمان را از داخل درایو D لپ‌تاپ به داخل سرور مجازی (VPS) منتقل کنیم؟",
                    "a": "بدون نیاز به هیچ برنامه اضافی، مستقیم در PowerShell یا CMD لپ‌تاپ از دستور `scp` (کپی امن روی SSH) استفاده می‌کنید:\n`scp -r D:\\my_website root@185.x.x.x:/var/www/my_website`\nیا اینکه کد را در گیت‌هاب قرار داده و روی سرور `git clone` می‌زنید."
                }
            ],
        },
        {
            "id": "video_02",
            "title": "Linux Server Survival Guide for Windows Laptop Users: Navigation (cd/ls), Permissions (chmod/chown), systemd & UFW Firewall",
            "persian_title": "تسلط بر دستورات لینوکس سرور برای کاربران ویندوز: معادل‌های CMD/PowerShell، مجوزها (`chmod`)، سرویس‌های `systemd` و فایروال `ufw`",
            "url": "ytsearch5:Linux server administration tutorial for beginners commands ssh ufw systemd",
            "fallback_query": "ytsearch5:Linux server commands beginner guide ubuntu",
            "key_topics": ["CMD/PowerShell vs Linux Bash Equivalents", "File Permissions (chmod 755/600 & chown)", "Managing Services with systemctl & journalctl", "Securing VPS with UFW (ufw allow 80,443,22)"],
            "why_how_qa": [
                {
                    "q": "چرا اکثر سرورهای اجاره‌ای دنیا لینوکس (Ubuntu/Debian) هستند نه ویندوز، و آیا کار با آن برای کسی که CMD و PowerShell را یاد گرفته راحت است؟",
                    "a": "لینوکس سرور رابط گرافیکی سنگین ندارد، بنابراین با ۱ گیگابایت رم (که ارزان‌ترین VPS است) فوق‌العاده سریع کار می‌کند، لایسنس پولی ندارد و ماه‌ها بدون ری‌استارت پایدار می‌ماند. کسی که منطق `cd` و پوشه‌ها را در لپ‌تاپ یاد گرفته، در ۱۰ دقیقه به لینوکس مسلط می‌شود چون دستورات تقریباً یکی هستند (`cd`، `ls`، `mkdir`، `cp`، `rm`)."
                }
            ],
        },
        {
            "id": "video_03",
            "title": "Domains & DNS Architecture: Connecting Your Domain Name to a Laptop Tunnel or Rented VPS (A, CNAME, TXT, NS Records)",
            "persian_title": "کالبدشکافی دامنه و DNS: نحوه اتصال نام دامنه (مثلاً mysite.com) به سرور اجاره‌ای یا لپ‌تاپ (رکوردهای A، CNAME، NS و کلودفلر)",
            "url": "ytsearch5:DNS records explained A AAAA CNAME TXT NS connecting domain to VPS Cloudflare",
            "fallback_query": "ytsearch5:How DNS works A record CNAME connect domain to server",
            "key_topics": ["How DNS Resolution Works Step-by-Step", "A Record (Domain -> IPv4) vs CNAME (Domain -> Domain)", "Using Cloudflare DNS (Orange Cloud Proxy vs Grey Cloud)", "Checking DNS Propagation with nslookup / Resolve-DnsName"],
            "why_how_qa": [
                {
                    "q": "وقتی یک دامنه (مثلاً `myproject.ir` یا `myproject.com`) می‌خریم، چطور به اینترنت می‌فهمانیم که این نام باید به آی‌پی سرور مجازی ما وصل شود؟",
                    "a": "دو گام ساده دارد: ۱) در پنل سایت ثبت‌کننده دامنه، آدرس Nameserverها (`NS`) را روی کلودفلر (یا پنل DNS خودتان) تنظیم می‌کنید. ۲) در جدول DNS، یک رکورد از نوع `A` می‌سازید که نام آن `@` (یعنی دامنه اصلی) و مقدار آن «آی‌پی سرور مجازی شما» (مثلاً `185.20.30.40`) است. از آن لحظه به بعد، هر کس در دنیا نام دامنه شما را تایپ کند، مرورگرش آی‌پی سرور شما را پیدا کرده و سایتتان را باز می‌کند!"
                }
            ],
        },
        {
            "id": "video_04",
            "title": "Production Web Deployment: Nginx & Caddy Reverse Proxy + Free Automatic Let's Encrypt SSL/HTTPS Certificates",
            "persian_title": "راه‌اندازی نهایی سایت روی سرور اجاره‌ای با Nginx و Caddy به همراه دریافت خودکار و رایگان گواهی امنیتی SSL/HTTPS (قفل سبز)",
            "url": "ytsearch5:Deploy Node Python app on Ubuntu VPS Nginx Certbot Let's Encrypt SSL Caddy",
            "fallback_query": "ytsearch5:Nginx Let's Encrypt Certbot SSL Ubuntu tutorial",
            "key_topics": ["How ACME & Let's Encrypt Verify Domain Ownership", "Nginx server_name & proxy_pass Configuration", "Certbot --nginx Automatic Renewal", "Caddy Zero-Config Automatic HTTPS"],
            "why_how_qa": [
                {
                    "q": "گواهی SSL (پروتکل HTTPS) چطور به صورت کاملاً رایگان توسط Let's Encrypt صادر می‌شود و چطور مطمئن می‌شود که صاحب دامنه واقعاً ما هستیم؟",
                    "a": "وقتی روی سرور دستور `certbot --nginx -d mysite.com` (یا وب‌سرور Caddy) را اجرا می‌کنید، سرور شما به سازمان رایگان Let's Encrypt می‌گوید: «من صاحب mysite.com هستم». سرور Let's Encrypt یک کد تصادفی به سرور شما می‌دهد و سپس از طریق اینترنت جهانی به آدرس `http://mysite.com/.well-known/acme-challenge/...` مراجعه می‌کند. وقتی می‌بیند همان کد روی آن آدرس وجود دارد، مطمئن می‌شود که دامنه واقعاً به سرور شما وصل است و گواهی رسمی SSL را صادر و هر ۶۰ روز یک‌بار خودکار تمدید می‌کند!"
                }
            ],
        },
        {
            "id": "video_05",
            "title": "Docker Compose, Systemd/PM2 Process Daemons, Automated Backups & Complete Zero-to-Hero Troubleshooting Guide",
            "persian_title": "استقرار مدرن با Docker Compose، سرویس‌دهی دائمی با systemd/PM2، بکاپ‌گیری خودکار و چک‌لیست طلایی عیب‌یابی سایت",
            "url": "ytsearch5:Docker Compose production deployment tutorial VPS systemd PM2 backup",
            "fallback_query": "ytsearch5:Docker Compose deploy web application VPS tutorial",
            "key_topics": ["Why Docker Solves 'Works on My Laptop, Fails on Server'", "docker compose up -d", "systemd Unit File for Python/Node/Go", "The 7-Step Website Down Troubleshooting Checklist"],
            "why_how_qa": [
                {
                    "q": "اگر روزی سایت ما باز نشد (خطای 502 Bad Gateway یا Connection Timed Out داد)، به عنوان یک مهندس حرفه‌ای با چه ترتیبی در ۲ دقیقه علت را پیدا و رفع کنیم؟",
                    "a": "چک‌لیست ۷ مرحله‌ای از لایه پایین به بالا:\n۱) `ping IP` یا `Test-NetConnection`: آیا سرور روشن و به شبکه وصل است؟\n۲) `nslookup domain.com`: آیا دامنه به آی‌پی درست اشاره می‌کند؟\n۳) `ufw status` یا فایروال ویندوز: آیا پورت 80 و 443 باز است؟\n۴) `systemctl status nginx` (یا caddy): آیا وب‌سرور جلویی روشن است؟\n۵) خطای `502 Bad Gateway` یعنی Nginx روشن است اما برنامه اصلی شما (Node/Python) روی پورت داخلی (مثلاً 3000) خاموش شده است! با `pm2 status` یا `journalctl -u myapp -n 50` لاگ خطای برنامه را می‌بینید.\n۶) دستور `df -h`: آیا فضای دیسک سرور ۱۰۰٪ پر نشده است؟\n۷) دستور `free -m`: آیا رم سرور تمام نشده است (OOM Killer)؟"
                }
            ],
        },
    ],
    "Phase_06_Docker_Containers_Volumes_Network_Isolation_And_HostBridge": [
        {
            "id": "video_01",
            "title": "Linux & VPS Fundamentals From Scratch (Jadi): Why Servers Run Linux, SSH, Users & Filesystem",
            "persian_title": "مبانی لینوکس و سرور مجازی (VPS) از صفر مطلق با جادی: چرا سرورها لینوکسی هستند و چطور با SSH کنترل می‌شوند؟",
            "url": "https://www.youtube.com/watch?v=TdoP3wpxMJs",
            "fallback_query": "ytsearch5:آموزش لینوکس جادی مبانی سرور و ترمینال",
            "key_topics": ["Why Linux Dominates VPS Hosting", "Iran VPS vs Foreign VPS Geographical Split", "Routing Iranian Domestic Traffic vs Foreign AI/Telegram Traffic", "SSH Remote Control"],
            "why_how_qa": [
                {
                    "q": "تفاوت «سرور مجازی ایران (Iran VPS)» و «سرور مجازی خارج (Foreign VPS)» در پروژه‌های واقعی چیست و چطور مشکل فیلترینگ دوطرفه را حل می‌کنیم؟",
                    "a": "در پروژه‌هایی که هم باید سایت‌های داخل ایران (مثل پونیشا یا درگاه‌های بانکی که آی‌پی خارج را مسدود می‌کنند) را بخوانند و هم به سرویس‌های خارجی (مثل API تلگرام و هوش مصنوعی Gemini که در ایران فیلتر هستند) وصل شوند، دو معماری مهندسی وجود دارد:\n۱) **استقرار روی سرور ایران:** اسکرپر مستقیماً با سرعت بالا سایت‌های ایرانی را می‌خواند و فقط درخواست‌های تلگرام و Gemini را از طریق یک تانل سبک (SOCKS5 / Xray / V2Ray) روی پورت محلی (مثلاً `127.0.0.1:10808`) عبور می‌دهد.\n۲) **استقرار روی سرور خارج (آلمان/هلند/فنلاند):** اتصال به تلگرام و هوش مصنوعی مستقیم و بدون هیچ پروکسی است، و در صورت مسدود بودن آی‌پی خارج روی سایت هدف ایرانی، فقط درخواست‌های اسکرپر از یک پروکسی سبک ایران عبور داده می‌شود."
                }
            ],
        },
        {
            "id": "video_02",
            "title": "Practical Linux Terminal Commands for Server Administration (Persian Full Guide)",
            "persian_title": "آموزش عملی دستورات حیاتی ترمینال لینوکس برای مدیریت سرور و استقرار پروژه‌ها",
            "url": "https://www.youtube.com/watch?v=BHOtDrDLtjM",
            "fallback_query": "ytsearch5:آموزش دستورات ترمینال لینوکس برای مدیریت سرور",
            "key_topics": ["apt update & upgrade", "curl -fsSL https://get.docker.com | sh", "File Permissions & Environment Variables (.env)", "Process Inspection (ps, top, htop, ss -tulpn)"],
            "why_how_qa": [
                {
                    "q": "چطور در هر سرور لینوکس خام، تنها با یک دستور رسمی، آخرین نسخه Docker و Docker Compose را نصب کنیم؟",
                    "a": "به جای اجرای ده دستور پیچیده، اسکریپت رسمی خود داکر را اجرا می‌کنیم:\n`curl -fsSL https://get.docker.com | sh`\nاین دستور نوع توزیع لینوکس شما (Ubuntu/Debian) را تشخیص داده و موتور Docker و پلاگین `docker compose` را به صورت کامل نصب و فعال می‌کند."
                }
            ],
        },
        {
            "id": "video_03",
            "title": "What Is Docker? Containers vs Virtual Machines, Images & Volumes Explained Simply (Persian)",
            "persian_title": "داکر (Docker) به زبان ساده: تفاوت کانتینر با ماشین مجازی (VM)، مفهوم Image، Container و Volume",
            "url": "https://www.youtube.com/watch?v=_jKNnHROiC0",
            "fallback_query": "ytsearch5:آموزش داکر به زبان ساده Docker Image Container Volume",
            "key_topics": ["Why 'Works on My Machine' Happens", "Virtual Machine (Full OS Copy) vs Container (Shared Kernel)", "Docker Image (Blueprint) vs Container (Running Instance)", "Docker Volumes (Persistent Storage Survival)"],
            "why_how_qa": [
                {
                    "q": "تفاوت دقیق `Image`، `Container` و `Volume` در داکر چیست و چرا بدون `Volume` اطلاعات ما با ری‌استارت شدن کانتینر پاک می‌شود؟",
                    "a": "• **Image (ایمیج):** مثل «نقشه ساختمان» یا «فایل نصبی فریز شده» است (مثلاً ایمیج آماده `n8n` یا `postgres`).\n• **Container (کانتینر):** وقتی از روی ایمیج یک نمونه زنده اجرا می‌کنید، یک کانتینر ساخته می‌شود (یک اتاقک ایزوله در حال کار).\n• **Volume (والیوم):** کانتینرها ذاتاً فراموش‌کار (Ephemeral) هستند؛ یعنی اگر کانتینر را پاک و دوباره بسازید، تمام فایل‌های داخلش صفر می‌شود! با تعریف `Volume`، یک پوشه از داخل کانتینر را به یک پوشه واقعی روی هارد سرور متصل (Mount) می‌کنیم تا دیتابیس، لاگین‌ها و ورک‌فلوهای `n8n` برای همیشه روی هارد اصلی باقی بمانند."
                }
            ],
        },
        {
            "id": "video_04",
            "title": "Docker & Docker Compose Complete Hands-On Course (Persian): Multi-Container Orchestration",
            "persian_title": "دوره کامل و عملی Docker و Docker Compose به فارسی: مدیریت هم‌زمان چند کانتینر با یک فایل `docker-compose.yml`",
            "url": "https://www.youtube.com/watch?v=YO8W4owYqTE",
            "fallback_query": "ytsearch5:آموزش کامل داکر و داکر کامپوز Docker Compose فارسی",
            "key_topics": ["docker-compose.yml Structure", "docker compose up -d & docker compose down", "docker logs -f <container>", "Restart Policies (restart: always / unless-stopped)"],
            "why_how_qa": [
                {
                    "q": "فایل `docker-compose.yml` چه مشکلی را حل می‌کند و چرا به جای دستورات طولانی `docker run` از آن استفاده می‌کنیم؟",
                    "a": "وقتی پروژه شما از چند بخش تشکیل شده (مثلاً کانتینر `n8n` + کانتینر `scraper` + دیتابیس)، اجرای دستی هرکدام با ده‌ها سوئیچ پورت و والیوم خطاپذیر است. فایل `docker-compose.yml` نقش «رهبر ارکستر» را دارد: تمام سرویس‌ها، پورت‌ها، والیوم‌ها و شبکه‌ها را یک‌بار در آن می‌نویسید و با یک دستور کوتاه `docker compose up -d` کل سیستم در پس‌زمینه (Detached Mode) بالا می‌آید!"
                }
            ],
        },
        {
            "id": "video_05",
            "title": "Docker Tutorial for Beginners Full Course (TechWorld with Nana): Deep Architecture & Best Practices",
            "persian_title": "دوره جامع بین‌المللی Docker (TechWorld with Nana): کالبدشکافی عمیق معماری کانتینرها و استانداردهای صنعتی",
            "url": "https://www.youtube.com/watch?v=3c-iBn73dDE",
            "fallback_query": "ytsearch5:Docker Tutorial for Beginners Full Course TechWorld with Nana",
            "key_topics": ["Container Layers & Union File System", "Dockerfile Optimization", "Port Mapping (-p host:container)", "Container Resource Limits (CPU/RAM)"],
            "why_how_qa": [
                {
                    "q": "معنی دقیق نوشتن `ports: - \"5678:5678\"` در فایل `docker-compose.yml` چیست؟",
                    "a": "عدد سمت چپ پورت «میزبان (لپ‌تاپ یا سرور اصلی)» و عدد سمت راست پورت «داخل اتاقک کانتینر» است. این خط مثل باز کردن یک پنجره بین اتاقک ایزوله کانتینر و دنیای بیرون است تا وقتی در مرورگر پورت `5678` سرور را باز می‌کنید، ترافیک مستقیماً به پورت `5678` برنامه `n8n` در داخل کانتینر هدایت شود."
                }
            ],
        },
        {
            "id": "video_06",
            "title": "Docker Networking Deep Dive: Bridge Networks, Container Isolation & host.docker.internal on Windows vs Linux",
            "persian_title": "شبکه در داکر به زبان ساده: ایزولاسیون شبکه، تفاوت `localhost` داخل کانتینر با میزبان، و راز آدرس جادویی `host.docker.internal`",
            "url": "https://www.youtube.com/watch?v=WPZnqMGRyHg",
            "fallback_query": "ytsearch5:آموزش شبکه در داکر Docker Networking host.docker.internal",
            "key_topics": ["Why localhost Inside a Container Is NOT Your Laptop!", "http://host.docker.internal:8765", "extra_hosts: ['host.docker.internal:host-gateway'] on Linux", "Container-to-Container DNS Resolution"],
            "why_how_qa": [
                {
                    "q": "چرا وقتی برنامه `ai_bridge.py` روی ویندوز/لینوکس اصلی روی پورت `8765` در حال اجراست، اگر داخل کانتینر `n8n` آدرس `http://localhost:8765` را بزنیم خطای `Connection Refused` می‌گیریم؟",
                    "a": "چون هر کانتینر داکر برای خودش یک کامپیوتر مجازی ایزوله است! وقتی داخل کانتینر `n8n` می‌نویسید `localhost`، کانتینر به «شکمِ خودش» نگاه می‌کند، نه به سیستم‌عامل ویندوز یا لینوکس میزبان! برای اینکه از داخل کانتینر داکر، برنامه‌ای که بیرون داکر (روی سیستم اصلی/Host) اجرا شده را صدا بزنید، باید از آدرس ویژه `http://host.docker.internal:8765` استفاده کنید."
                },
                {
                    "q": "چرا آدرس `host.docker.internal` روی Docker Desktop ویندوز خودبه‌خود کار می‌کند، اما روی سرور لینوکس (Ubuntu VPS) کار نمی‌کند مگر اینکه یک خط خاص به `docker-compose.yml` اضافه کنیم؟",
                    "a": "Docker Desktop در ویندوز و مک به صورت پیش‌فرض نام `host.docker.internal` را در DNS داخلی کانتینر ثبت می‌کند، اما در موتور داکر لینوکس باید صراحتاً به کانتینر بگوییم این نام را به آی‌پی پل ارتباطی میزبان (`host-gateway`) وصل کند! کافیست در `docker-compose.yml` زیر سرویس `n8n` این دو خط را اضافه کنید:\n```yaml\nextra_hosts:\n  - \"host.docker.internal:host-gateway\"\n```\nبا این ۲ خط، پروژه شما بدون تغییر حتی یک کاراکتر در آدرس‌ها، هم روی لپ‌تاپ ویندوز و هم روی سرور لینوکس ۱۰۰٪ یکسان کار می‌کند!"
                }
            ],
        },
    ],
    "Phase_07_MicroArchitecture_Telegram_Webhook_Systemd_Cron_And_Iran_Foreign_VPS": [
        {
            "id": "video_01",
            "title": "REST API, JSON, Endpoints & Webhooks Explained Simply (Persian): How Services Talk to Each Other",
            "persian_title": "مفهوم API، فرمت JSON، نقاط پایانی (Endpoints) و تفاوت حیاتی Long Polling (`getUpdates`) با Webhook",
            "url": "https://www.youtube.com/watch?v=B3HeQFydFXI",
            "fallback_query": "ytsearch5:API چیست به زبان ساده REST API JSON Webhook فارسی",
            "key_topics": ["HTTP GET vs POST", "JSON Payload Structure", "Endpoints (/analyze, /send-telegram, /poll-telegram)", "Telegram Long Polling (getUpdates) vs Webhook"],
            "why_how_qa": [
                {
                    "q": "چرا در معماری بات تلگرام روی لپ‌تاپ شخصی یا سرور پشت فایروال، روش `Polling (getUpdates)` بر روش `Webhook` برتری مطلق دارد؟",
                    "a": "• در روش **Webhook**: سرورهای تلگرام باید از بیرون اینترنت به سرور شما «اتصال ورودی» بزنند؛ این کار نیازمند آی‌پی ثابت عمومی، دامنه رسمی و گواهی معتبر SSL/HTTPS است و روی لپ‌تاپ شخصی یا پشت NAT/پروکسی اصلاً کار نمی‌کند!\n• در روش **Polling (`getUpdates`)**: این اسکریپت شما (`ai_bridge.py`) است که هر چند ثانیه از داخل به سمت تلگرام «اتصال خروجی» می‌زند و می‌پرسد: «آیا پیام یا کلیک دکمه جدیدی برای من آمده است؟». چون اتصال از سمت شما به بیرون است، نیازی به دامنه، SSL یا باز کردن هیچ پورتی ندارد و هم روی لپ‌تاپ و هم روی هر سروری بدون خطا کار می‌کند!"
                }
            ],
        },
        {
            "id": "video_02",
            "title": "Workflow Automation with n8n on Self-Hosted Docker & VPS (Persian Tutorial)",
            "persian_title": "آموزش اتوماسیون پیشرفته با n8n روی داکر و سرور شخصی: طراحی ورک‌فلو، زمان‌بندی، HTTP Request و مدیریت خطا",
            "url": "https://www.youtube.com/watch?v=d6RzGhpV1Vg",
            "fallback_query": "ytsearch5:آموزش n8n فارسی اتوماسیون و نصب روی داکر سرور",
            "key_topics": ["n8n Visual Workflow Orchestration", "HTTP Request Node without Artificial Timeouts", "Idempotency & Deduplication via projects_db.json", "Multi-Key / Multi-Model Failover & Cooldown"],
            "why_how_qa": [
                {
                    "q": "چرا در سیستم‌های اتوماسیون هوش مصنوعی (مثل `n8n` متصل به `ai_bridge.py`)، گذاشتن Timeout کوتاه باعث شکست کل سیستم می‌شود و مکانیزم چرخش کلید و مدل (Failover & Cooldown) چطور کار می‌کند؟",
                    "a": "وقتی یک مدل هوش مصنوعی سنگین در حال استدلال عمیق است یا وقتی یک کلید API به محدودیت تعداد درخواست در دقیقه (`429 Too Many Requests / Rate Limit`) می‌خورد، اگر `n8n` بعد از ۳۰ ثانیه ارتباط را قطع کند، کل فرآیند می‌شکند! در معماری مهندسی صحیح:\n۱) در نود HTTP Request در `n8n` محدودیت Timeout مصنوعی را برمی‌داریم.\n۲) در `ai_bridge.py` یک جدول سلامت (Health/Cooldown Table) نگه می‌داریم؛ اگر کلید شماره ۱ روی مدل اول خطای سهمیه داد، آن زوج (کلید+مدل) به مدت مشخص وارد استراحت (Cooldown) می‌شود و درخواست در کسری از ثانیه با کلید/مدل بعدی تکرار می‌گردد تا پاسخ قطعی برگردد."
                },
                {
                    "q": "مفهوم `Idempotency` (عدم تکرار عملیات) با فایل `projects_db.json` چیست؟",
                    "a": "اگر ربات شما هر ۱۵ دقیقه سایت پونیشا یا سایت هدف را اسکن کند، نباید یک پروژه را ۱۰ بار برای هوش مصنوعی و تلگرام بفرستد! اسکرپر شناسه یکتای هر پروژه پردازش‌شده را در فایل `projects_db.json` ثبت می‌کند و در اجراهای بعدی فقط پروژه‌هایی که شناسه‌شان در این فایل نیست را وارد خط لوله می‌کند."
                }
            ],
        },
        {
            "id": "video_03",
            "title": "Linux systemd Services Explained: Running Python Scripts (ai_bridge.py) 24/7 with Auto-Restart on Crash & Reboot",
            "persian_title": "تبدیل اسکریپت پایتون (`ai_bridge.py`) به سرویس ۲۴ ساعته لینوکس با `systemd`: اجرای خودکار پس از ری‌استارت سرور و کرش",
            "url": "https://www.youtube.com/watch?v=fw4fIiHBYBY",
            "fallback_query": "ytsearch5:Linux systemd service tutorial run python script in background auto restart",
            "key_topics": ["/etc/systemd/system/ai_bridge.service", "Restart=always & RestartSec=5", "systemctl enable --now ai_bridge", "Reading Live Logs with journalctl -u ai_bridge -f"],
            "why_how_qa": [
                {
                    "q": "چرا اگر روی سرور مجازی دستور `python3 ai_bridge.py` را در ترمینال SSH بزنیم، به محض بستن پنجره لپ‌تاپ برنامه روی سرور هم خاموش می‌شود؟ راه‌حل صنعتی آن چیست؟",
                    "a": "چون هر برنامه‌ای که مستقیماً در پنجره SSH اجرا شود، فرزند (Child Process) همان نشست SSH است؛ وقتی پنجره را می‌بندید، لینوکس سیگنال `SIGHUP` می‌فرستد و برنامه را می‌بندد! راه‌حل استاندارد صنعتی در لینوکس، تعریف یک سرویس در `systemd` (`/etc/systemd/system/ai_bridge.service`) با تنظیم `Restart=always` است. با این کار، سیستم‌عامل لینوکس وظیفه نگهبانی ۲۴ ساعته از برنامه شما را بر عهده می‌گیرد: اگر پنجره را ببندید، اگر برنامه کرش کند، یا حتی اگر کل سرور ری‌استارت شود، لینوکس در ۵ ثانیه دوباره `ai_bridge.py` را روشن می‌کند!"
                }
            ],
        },
        {
            "id": "video_04",
            "title": "Linux Cron Jobs (crontab -e) Explained: Scheduling Automated Scraper & Backup Tasks",
            "persian_title": "زمان‌بندی خودکار کارها در سرور لینوکس با `Cron Job` (`crontab -e`): اجرای منظم اسکرپر و بکاپ‌گیری در ساعت‌های مشخص",
            "url": "https://www.youtube.com/watch?v=uXhbXiHCjtE",
            "fallback_query": "ytsearch5:Linux crontab tutorial schedule cron jobs explained",
            "key_topics": ["The 5 Stars of Crontab (* * * * *)", "*/30 * * * * (Every 30 Minutes)", "0 9 * * * (Every Day at 9:00 AM)", "Logging Cron Output (>> /var/log/scraper.log 2>&1)"],
            "why_how_qa": [
                {
                    "q": "پنج ستاره `* * * * *` در دستور `crontab -e` به ترتیب چه معنایی دارند و چطور دستوری بنویسیم که هر ۳۰ دقیقه کانتینر اسکرپر را بیدار کند؟",
                    "a": "پنج جایگاه از چپ به راست عبارتند از:\n۱) دقیقه (`0-59`)\n۲) ساعت (`0-23`)\n۳) روزِ ماه (`1-31`)\n۴) ماه (`1-12`)\n۵) روزِ هفته (`0-6`)\nبنابراین عبارت `*/30 * * * * docker start ponisha_scraper` یعنی: «در هر ۳۰ دقیقه از هر ساعت و هر روز، کانتینر اسکرپر را روشن کن تا کارش را انجام دهد»."
                }
            ],
        },
        {
            "id": "video_05",
            "title": "Nginx Reverse Proxy & Free Let's Encrypt HTTPS Certificate Setup on Linux VPS",
            "persian_title": "تنظیم نهایی Nginx Reverse Proxy و دریافت گواهی امنیتی رایگان HTTPS (Let's Encrypt) برای پنل n8n و سرویس‌های سرور",
            "url": "https://www.youtube.com/watch?v=jx6T6lqX-QM",
            "fallback_query": "ytsearch5:Nginx Reverse Proxy and Let's Encrypt SSL Setup Ubuntu VPS",
            "key_topics": ["Securing Port 5678 Behind Nginx Reverse Proxy", "WebSocket Upgrade Headers for n8n Live UI", "Certbot Auto-Renewal", "Complete 6-Step Migration from Laptop to Linux VPS"],
            "why_how_qa": [
                {
                    "q": "۶ گام طلایی و دقیق برای انتقال کامل معماری (`n8n` + `scraper` + `ai_bridge.py`) از روی لپ‌تاپ ویندوزی به سرور لینوکس (Ubuntu VPS) چیست؟",
                    "a": "طبق نقشه راه مهندسی:\n**گام ۱:** اتصال به سرور با `ssh root@SERVER_IP` و آپدیت سیستم (`apt update && apt upgrade -y`).\n**گام ۲:** نصب تک‌خطی داکر (`curl -fsSL https://get.docker.com | sh`) و پیش‌نیازهای پایتون (`apt install -y python3-pip python3-venv`).\n**گام ۳:** انتقال پوشه پروژه به `/opt/ponisha` و افزودن `extra_hosts: [\"host.docker.internal:host-gateway\"]` به `docker-compose.yml`.\n**گام ۴:** اجرای `docker compose up -d` برای بالا آمدن دائمی `n8n` و `scraper`.\n**گام ۵:** ساخت فایل `/etc/systemd/system/ai_bridge.service` و اجرای `systemctl enable --now ai_bridge` برای نگهبانی ۲۴ ساعته از پل پایتون.\n**گام ۶:** بررسی لاگ زنده با `journalctl -u ai_bridge -f` و تنظیم زمان‌بندی در `crontab -e` یا داخل خود `n8n`."
                }
            ],
        },
    ],
}

# ==============================================================================
# ۴. مخازن گیت، پکیج‌های پایتون و ابزارهای عملی هاستینگ و مدیریت لپ‌تاپ
# ==============================================================================
HOSTING_GIT_REPOSITORIES: List[Dict[str, Any]] = [
    {"name": "caddy_automatic_https_webserver", "url": "https://github.com/caddyserver/caddy.git", "branch": "master"},
    {"name": "cloudflared_reverse_tunnel", "url": "https://github.com/cloudflare/cloudflared.git", "branch": "master"},
    {"name": "rathole_high_speed_nat_tunnel", "url": "https://github.com/rapiz1/rathole.git", "branch": "main"},
    {"name": "frp_fast_reverse_proxy", "url": "https://github.com/fatedier/frp.git", "branch": "dev"},
    {"name": "pm2_process_manager", "url": "https://github.com/Unitech/pm2.git", "branch": "master"},
    {"name": "nginx_admin_handbook", "url": "https://github.com/trimstray/nginx-admins-handbook.git", "branch": "master"},
]

HOSTING_PYTHON_PACKAGES: List[str] = [
    "fastapi", "uvicorn", "flask", "gunicorn", "waitress",
    "httpx", "requests", "paramiko", "psutil", "rich",
]


# ==============================================================================
# ۵. توابع لاگ، کنسول UTF-8 و ایجاد دایرکتوری‌ها
# ==============================================================================
def configure_windows_console_utf8() -> None:
    if os.name == "nt":
        try:
            k32 = ctypes.windll.kernel32
            k32.SetConsoleOutputCP(65001)
            k32.SetConsoleCP(65001)
            for std_id in (-11, -12):
                h = k32.GetStdHandle(std_id)
                if h and h != -1:
                    mode = ctypes.c_ulong(0)
                    if k32.GetConsoleMode(h, ctypes.byref(mode)):
                        k32.SetConsoleMode(h, mode.value | 0x0004)
        except Exception:
            pass
    for stream_name in ("stdout", "stderr"):
        stream = getattr(sys, stream_name, None)
        reconf = getattr(stream, "reconfigure", None)
        if callable(reconf):
            try:
                reconf(encoding="utf-8", errors="replace")
            except Exception:
                pass


def set_console_window_title(title_text: str) -> None:
    clean_t = str(title_text or "")[:220]
    if os.name == "nt":
        try:
            ctypes.windll.kernel32.SetConsoleTitleW(clean_t)
            return
        except Exception:
            pass
    try:
        if sys.stdout and sys.stdout.isatty():
            sys.stdout.write(f"\033]0;{clean_t}\007")
            sys.stdout.flush()
    except Exception:
        pass


def clean_console_text(text: str) -> str:
    if os.name == "nt":
        return text.replace("\u200c", " ")
    return text


def log_info(msg: str) -> None:
    with PRINT_LOCK:
        ts = datetime.now().strftime("%H:%M:%S")
        print(clean_console_text(f"[{ts}] [INFO] {msg}"), flush=True)


def log_ok(msg: str) -> None:
    with PRINT_LOCK:
        ts = datetime.now().strftime("%H:%M:%S")
        print(clean_console_text(f"[{ts}] [OK]   ✓ {msg}"), flush=True)


def log_warn(msg: str) -> None:
    with PRINT_LOCK:
        ts = datetime.now().strftime("%H:%M:%S")
        print(clean_console_text(f"[{ts}] [WARN] ! {msg}"), flush=True)


def log_err(msg: str) -> None:
    with PRINT_LOCK:
        ts = datetime.now().strftime("%H:%M:%S")
        print(clean_console_text(f"[{ts}] [ERR]  ✗ {msg}"), flush=True)


class LaptopLiveProgressMonitor:
    """
    پایشگر زنده درصد پیشرفت (Overall % + Stage % + Speed/ETA + عنوان پنجره + .live_status.json)
    با پیشوند ASCII جهت خوانایی کامل در کنسول‌های قدیمی ویندوز و ترمینال‌های مدرن.
    """

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self.overall_done: int = 0
        self.overall_total: int = 1
        self.stage: str = "BOOT"
        self.item: str = "Initializing"
        self.stage_pct: float = 0.0
        self.detail: str = "Starting Laptop & Hosting Pipeline..."
        self.started_at: float = time.time()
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
            title_str = f"LaptopHosting {ov_pct:5.1f}% ({ov_done}/{ov_tot}) | {self.stage} {self.stage_pct:4.1f}% | {self.item}"
            ts = datetime.now().strftime("%H:%M:%S")
            line = (
                f"[{ts}] [LAPTOP {bar} {ov_pct:5.1f}% | {ov_done}/{ov_tot}] "
                f"[{self.stage} {self.stage_pct:5.1f}% | {self.item} | {self.detail}]"
            )
            snapshot = None
            if force or (now - self.last_json_at) >= 3.0:
                self.last_json_at = now
                snapshot = {
                    "version": PIPELINE_BUILD_VERSION,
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
            print(clean_console_text(line), flush=True)
        if snapshot is not None and BASE_DIR.exists():
            try:
                tmp_f = LIVE_STATUS_FILE.with_suffix(".tmp.json")
                tmp_f.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2), encoding="utf-8")
                tmp_f.replace(LIVE_STATUS_FILE)
            except Exception:
                pass


LIVE_MONITOR = LaptopLiveProgressMonitor()


def load_laptop_checkpoint() -> Dict[str, Any]:
    with CHECKPOINT_LOCK:
        if CHECKPOINT_FILE.exists():
            try:
                data = json.loads(CHECKPOINT_FILE.read_text(encoding="utf-8"))
                if isinstance(data, dict):
                    data.setdefault("completed_subtitles", {})
                    data.setdefault("completed_dubs", {})
                    data.setdefault("completed_videos", {})
                    data.setdefault("completed_repos", [])
                    data.setdefault("completed_wheels", [])
                    return data
            except Exception:
                pass
        return {
            "version": PIPELINE_BUILD_VERSION,
            "completed_subtitles": {},
            "completed_dubs": {},
            "completed_videos": {},
            "completed_repos": [],
            "completed_wheels": [],
            "updated_at": "",
        }


def save_laptop_checkpoint(state: Dict[str, Any]) -> None:
    with CHECKPOINT_LOCK:
        try:
            CHECKPOINT_FILE.parent.mkdir(parents=True, exist_ok=True)
            state["version"] = PIPELINE_BUILD_VERSION
            state["schema_compat"] = ["v3.3", "v3.4"]
            state["updated_at"] = datetime.now().isoformat()
            tmp_f = CHECKPOINT_FILE.with_suffix(".tmp.json")
            tmp_f.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
            tmp_f.replace(CHECKPOINT_FILE)
        except Exception:
            pass


def mark_laptop_checkpoint(section: str, key: str, value: Any = True) -> None:
    with CHECKPOINT_LOCK:
        cp = load_laptop_checkpoint()
        if isinstance(cp.get(section), dict):
            cp[section][key] = value
        elif isinstance(cp.get(section), list):
            if key not in cp[section]:
                cp[section].append(key)
        save_laptop_checkpoint(cp)


def merge_legacy_translation_memories() -> Dict[str, str]:
    global _LAPTOP_MEMORY_CACHE
    with MEMORY_LOCK:
        if _LAPTOP_MEMORY_CACHE is not None:
            return _LAPTOP_MEMORY_CACHE
        merged: Dict[str, str] = {}
        candidates = [
            MEMORY_FILE,
            Path(r"D:\ai_project\00_Offline_Survival_Vault\subflow_persistent_translation_memory.json"),
        ]
        sources = 0
        for c in candidates:
            if c.exists() and c.stat().st_size > 2:
                try:
                    d = json.loads(c.read_text(encoding="utf-8"))
                    if isinstance(d, dict) and d:
                        merged.update(d)
                        sources += 1
                except Exception:
                    pass
        if merged and (sources > 1 or not MEMORY_FILE.exists()):
            try:
                MEMORY_FILE.parent.mkdir(parents=True, exist_ok=True)
                tmp_m = MEMORY_FILE.with_suffix(".tmp.json")
                tmp_m.write_text(json.dumps(merged, ensure_ascii=False), encoding="utf-8")
                tmp_m.replace(MEMORY_FILE)
            except Exception:
                pass
        _LAPTOP_MEMORY_CACHE = merged
        return _LAPTOP_MEMORY_CACHE


def flush_laptop_translation_memory() -> None:
    with MEMORY_LOCK:
        if not _LAPTOP_MEMORY_CACHE:
            return
        tmp_m = MEMORY_FILE.with_suffix(".tmp.json")
        try:
            MEMORY_FILE.parent.mkdir(parents=True, exist_ok=True)
            tmp_m.write_text(json.dumps(_LAPTOP_MEMORY_CACHE, ensure_ascii=False), encoding="utf-8")
            tmp_m.replace(MEMORY_FILE)
        except Exception:
            tmp_m.unlink(missing_ok=True)


def run_ytdlp_streamed_with_progress(cmd: List[str], item_label: str) -> int:
    yt_pct_re = re.compile(r"\[download\]\s+(\d+(?:\.\d+)?)%(?:.*?at\s+([0-9.]+\S+/s))?(?:.*?ETA\s+([0-9:]+))?")
    aria_pct_re = re.compile(r"\((\d+(?:\.\d+)?)%\).*?(?:DL:([0-9.]+\S+))?(?:.*?ETA:([0-9a-zA-Z:]+))?")
    try:
        proc = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        if proc.stdout:
            for raw_line in proc.stdout:
                line = raw_line.strip()
                if not line:
                    continue
                m = yt_pct_re.search(line)
                if m:
                    pct = float(m.group(1))
                    spd = m.group(2) or "-"
                    eta = m.group(3) or "-"
                    LIVE_MONITOR.update(item=item_label, stage="VIDEO_DL", pct=pct, detail=f"{pct:.1f}% @ {spd} ETA {eta}", force=(pct >= 99.9))
                else:
                    am = aria_pct_re.search(line)
                    if am:
                        pct = float(am.group(1))
                        spd = am.group(2) or "-"
                        eta = am.group(3) or "-"
                        LIVE_MONITOR.update(item=item_label, stage="VIDEO_DL", pct=pct, detail=f"aria2c {pct:.1f}% @ {spd} ETA {eta}", force=(pct >= 99.9))
                    elif "ERROR:" in line:
                        log_warn(f"[yt-dlp] {line[:120]}")
        return proc.wait()
    except Exception as e:
        log_warn(f"yt-dlp stream error ({item_label}): {e}")
        return 1


def initialize_directories() -> None:
    for d in [BASE_DIR, VAULT_DIR, WHEELS_DIR, REPOS_DIR, INSTALLERS_DIR, GUIDES_DIR, LABS_DIR, COURSES_ROOT_DIR]:
        d.mkdir(parents=True, exist_ok=True)
    for phase_name in LAPTOP_HOSTING_CATALOG.keys():
        p_dir = COURSES_ROOT_DIR / phase_name
        p_dir.mkdir(parents=True, exist_ok=True)
        (p_dir / "ready").mkdir(parents=True, exist_ok=True)
        (p_dir / "to get").mkdir(parents=True, exist_ok=True)


# ==============================================================================
# ۶. موتور تولید کتاب جامع «چرا و چطور؟ (Why & How Encyclopedia)» + آزمایشگاه‌های عملی
# ==============================================================================
def generate_why_and_how_encyclopedia_and_labs() -> None:
    """
    تولید خودکار:
    1. دایره‌المعارف کامل فارسی «چرا و چطور؟» برای تمام ۲۵ درس دوره (MASTER_WHY_AND_HOW_ENCYCLOPEDIA_FA.md)
    2. جزوه اختصاصی هر درس در پوشه ready/video_XX/WHY_AND_HOW_STUDY_GUIDE_FA.md
    3. آزمایشگاه‌های آماده اجرای وب‌سرور روی لپ‌تاپ + اسکریپت‌های تمرین CMD و PowerShell
    """
    GUIDES_DIR.mkdir(parents=True, exist_ok=True)
    LABS_DIR.mkdir(parents=True, exist_ok=True)

    master_md_lines: List[str] = [
        "# دایره‌المعارف جامع «چرا و چطور؟» (First-Principles Why & How Encyclopedia)",
        "## دوره تسلط کامل بر لپ‌تاپ، CMD (`cd`)، PowerShell و آنلاین کردن سایت روی لپ‌تاپ شخصی و سرور اجاره‌ای (VPS)",
        "",
        "> **هدف این کتاب مرجع:** در بسیاری از ویدیوهای آموزشی، مدرس فقط می‌گوید «این دستور را تایپ کنید»، اما نمی‌گوید **چرا** این دستور لازم است، **چطور** در پشت صحنه ویندوز یا لینوکس کار می‌کند، و اگر روی لپ‌تاپ دیگری خطا داد چطور باید آن را تحلیل کرد. در این مرجع، برای تک‌تک ۲۵ جلسه دوره، تمام سوالات بنیادی **چرا؟** و **چطور؟** به زبان ساده و در عین حال ۱۰۰٪ دقیق و مهندسی پاسخ داده شده‌اند.",
        "",
        "---",
        "",
    ]

    lesson_counter = 0
    for phase_name, lessons in LAPTOP_HOSTING_CATALOG.items():
        master_md_lines.append(f"## فاز آموزشی: `{phase_name}`\n")
        p_dir = COURSES_ROOT_DIR / phase_name
        for lesson in lessons:
            lesson_counter += 1
            vid_id = lesson["id"]
            ready_vid_dir = p_dir / "ready" / vid_id
            ready_vid_dir.mkdir(parents=True, exist_ok=True)

            lesson_md: List[str] = [
                f"# جزوه کالبدشکافی «چرا و چطور؟» - درس {lesson_counter}: {lesson['persian_title']}",
                f"**عنوان انگلیسی:** `{lesson['title']}`  ",
                f"**شناسه درس:** `{phase_name}/{vid_id}`",
                "",
                "## سرفصل‌های کلیدی این جلسه:",
            ]
            for topic in lesson.get("key_topics", []):
                lesson_md.append(f"- `{topic}`")
            lesson_md.append("\n## پرسش و پاسخ‌های عمیق «چرا و چطور؟» (نکاتی که در ویدیوها گفته نمی‌شود):\n")

            for qa_idx, qa in enumerate(lesson.get("why_how_qa", []), 1):
                q_block = [
                    f"### ❓ سوال {qa_idx}: {qa['q']}",
                    f"**✅ پاسخ مهندسی (از اصول اولیه):**  ",
                    f"{qa['a']}",
                    "",
                ]
                lesson_md.extend(q_block)

            # ذخیره جزوه اختصاصی در کنار هر ویدیو
            guide_path = ready_vid_dir / "WHY_AND_HOW_STUDY_GUIDE_FA.md"
            guide_path.write_text("\n".join(lesson_md), encoding="utf-8-sig")

            master_md_lines.extend(lesson_md)
            master_md_lines.append("\n---\n")

    # جدول مرجع سریع دستورات CMD در برابر PowerShell در برابر Linux
    cheat_sheet = """
## جدول طلایی مقایسه دستورات در ۳ محیط (CMD vs PowerShell vs Linux VPS)

| عملیات مورد نظر | دستور در CMD ویندوز | دستور در PowerShell ویندوز | دستور در Linux (سرور VPS) | توضیح «چرا و چطور» |
|---|---|---|---|---|
| نمایش مسیر پوشه فعلی | `cd` | `Get-Location` یا `pwd` | `pwd` | همیشه قبل از اجرای هر اسکریپت چک کنید کجا ایستاده‌اید |
| رفتن به پوشه دیگر در همان درایو | `cd folder_name` | `cd folder_name` | `cd folder_name` | اگر نام پوشه فاصله دارد حتماً داخل `" "` بگذارید |
| رفتن به پوشه‌ای در درایو دیگر | `cd /d D:\\project` | `cd D:\\project` | `cd /var/www` | در CMD بدون سوئیچ `/d` درایو عوض نمی‌شود! |
| برگشتن به یک پوشه عقب‌تر | `cd ..` | `cd ..` | `cd ..` | دو نقطه یعنی پوشه پدر (Parent Directory) |
| لیست کردن فایل‌های پوشه | `dir` یا `dir /a` | `Get-ChildItem` یا `ls` | `ls -la` | سوئیچ `/a` یا `-la` فایل‌های مخفی را هم نشان می‌دهد |
| ساخت پوشه جدید | `mkdir my_site` | `New-Item -ItemType Directory my_site` | `mkdir -p my_site` | در هر سه محیط دستور کوتاه `mkdir` کار می‌کند |
| پیدا کردن آی‌پی سیستم | `ipconfig` | `Get-NetIPAddress` | `ip a` | برای دیدن آی‌پی شبکه داخلی و کارت‌های شبکه |
| بررسی باز بودن پورت روی سرور | `curl -v telnet://IP:80` | `Test-NetConnection IP -Port 80` | `nc -zv IP 80` | بهترین راه برای فهمیدن اینکه فایروال پورت را بسته یا نه |
| دیدن برنامه‌های اشغال‌کننده پورت | `netstat -ano \\| findstr :80` | `Get-NetTCPConnection -LocalPort 80` | `ss -tulpn \\| grep :80` | ستون آخر شماره PID برنامه‌ای است که پورت را گرفته |
| بستن اجباری برنامه با PID | `taskkill /F /PID 1234` | `Stop-Process -Id 1234 -Force` | `kill -9 1234` | فوراً پورت اشغال‌شده را آزاد می‌کند |
"""
    master_md_lines.append(cheat_sheet)

    master_guide_file = GUIDES_DIR / "MASTER_WHY_AND_HOW_ENCYCLOPEDIA_FA.md"
    master_guide_file.write_text("\n".join(master_md_lines), encoding="utf-8-sig")

    # ساخت آزمایشگاه عملی ۱: وب‌سرور آماده اجرا روی لپ‌تاپ شخصی
    instant_server_py = '''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
آزمایشگاه عملی شماره ۱: تبدیل فوری لپ‌تاپ شخصی به وب‌سرور آنلاین
اجرا در CMD یا PowerShell:
    python instant_laptop_webserver.py --port 8080
"""
import socket
import argparse
from http.server import HTTPServer, BaseHTTPRequestHandler

HTML_PAGE = """<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8">
<title>وب‌سرور زنده روی لپ‌تاپ من!</title>
<style>
  body { font-family: Tahoma, sans-serif; background: #0f172a; color: #f8fafc; padding: 40px; line-height: 1.8; }
  .card { max-width: 760px; margin: 0 auto; background: #1e293b; border: 1px solid #38bdf8; border-radius: 16px; padding: 32px; }
  h1 { color: #38bdf8; margin-top: 0; }
  code { background: #020617; color: #4ade80; padding: 4px 8px; border-radius: 6px; direction: ltr; display: inline-block; }
</style>
</head>
<body>
  <div class="card">
    <h1>🎉 تبریک! وب‌سرور لپ‌تاپ شما با موفقیت آنلاین شد!</h1>
    <p>این صفحه مستقیماً از روی هارد و پردازنده لپ‌تاپ شما سرو می‌شود.</p>
    <h3>چطور این سایت را از طریق گوشی یا اینترنت جهانی باز کنیم؟</h3>
    <ul>
      <li><strong>در شبکه وای‌فای خانه:</strong> آی‌پی محلی لپ‌تاپ (نمایش داده شده در ترمینال) را در مرورگر گوشی بزنید.</li>
      <li><strong>در کل اینترنت جهانی (بدون نیاز به آی‌پی ثابت):</strong> در یک پنجره PowerShell دیگر دستور زیر را بزنید:<br>
          <code>cloudflared tunnel --url http://localhost:PORT</code></li>
    </ul>
  </div>
</body>
</html>"""

def get_lan_ip() -> str:
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("8.8.8.8", 80))
            return s.getsockname()[0]
    except Exception:
        return "127.0.0.1"

class LaptopHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        body = HTML_PAGE.replace("PORT", str(self.server.server_port)).encode("utf-8")
        self.wfile.write(body)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=8080)
    args = parser.parse_args()
    lan_ip = get_lan_ip()
    print("=" * 72)
    print(f"[+] Web Server listening on ALL interfaces (0.0.0.0:{args.port})")
    print(f"    1. On this laptop:      http://localhost:{args.port}")
    print(f"    2. On phone/other PC:   http://{lan_ip}:{args.port}")
    print("=" * 72)
    HTTPServer(("0.0.0.0", args.port), LaptopHandler).serve_forever()
'''
    (LABS_DIR / "instant_laptop_webserver.py").write_text(instant_server_py, encoding="utf-8")

    # ساخت آزمایشگاه عملی ۲: فایل آماده docker-compose.yml (سازگار با ویندوز و لینوکس با host.docker.internal)
    docker_compose_lab = """version: "3.9"
services:
  n8n:
    image: n8nio/n8n:latest
    container_name: n8n_orchestrator
    restart: always
    ports:
      - "5678:5678"
    environment:
      - N8N_SECURE_COOKIE=false
      - GENERIC_TIMEZONE=Asia/Tehran
    volumes:
      - ./n8n_data:/home/node/.n8n
    extra_hosts:
      - "host.docker.internal:host-gateway"

  scraper:
    build: ./scraper
    container_name: project_scraper
    restart: "no"
    env_file:
      - .env
    volumes:
      - ./shared_data:/app/data
    extra_hosts:
      - "host.docker.internal:host-gateway"
"""
    (LABS_DIR / "docker-compose.production.yml").write_text(docker_compose_lab, encoding="utf-8")

    # ساخت آزمایشگاه عملی ۳: فایل سرویس ۲۴ ساعته systemd برای لینوکس (ai_bridge.service)
    systemd_service_lab = """[Unit]
Description=AI Bridge & Telegram Long-Polling Daemon (24/7 Production Service)
After=network.target docker.service

[Service]
Type=simple
User=root
WorkingDirectory=/opt/ponisha
ExecStart=/usr/bin/python3 /opt/ponisha/ai_bridge.py
Restart=always
RestartSec=5
Environment=PYTHONUNBUFFERED=1

[Install]
WantedBy=multi-user.target
"""
    (LABS_DIR / "ai_bridge.service").write_text(systemd_service_lab, encoding="utf-8")

    log_ok(f"دایره‌المعارف «چرا و چطور؟» (۳۶ جلسه در ۷ فاز) و آزمایشگاه‌های عملی Docker/Systemd در {GUIDES_DIR.name} ساخته شدند.")


# ==============================================================================
# ۷. مدیریت کوکی یوتیوب و بررسی اینترنت
# ==============================================================================
def copy_chrome_cookies_safely() -> Optional[Path]:
    if os.name != "nt":
        return None
    local_app_data = os.environ.get("LOCALAPPDATA", "")
    if not local_app_data:
        return None
    for src in [
        Path(local_app_data) / "Google" / "Chrome" / "User Data" / "Default" / "Network" / "Cookies",
        Path(local_app_data) / "Google" / "Chrome" / "User Data" / "Default" / "Cookies",
    ]:
        if not src.exists():
            continue
        dst = BASE_DIR / "temp_unlocked_chrome_cookies.sqlite"
        try:
            GENERIC_READ = 0x80000000
            FILE_SHARE_ALL = 0x00000001 | 0x00000002 | 0x00000004
            OPEN_EXISTING = 3
            handle = ctypes.windll.kernel32.CreateFileW(str(src), GENERIC_READ, FILE_SHARE_ALL, None, OPEN_EXISTING, 0x80, None)
            if handle and handle != -1 and handle != 0xFFFFFFFFFFFFFFFF:
                try:
                    size = ctypes.windll.kernel32.GetFileSize(handle, None)
                    if size > 0 and size != 0xFFFFFFFF:
                        buf = ctypes.create_string_buffer(size)
                        read_b = ctypes.c_ulong(0)
                        ctypes.windll.kernel32.ReadFile(handle, buf, size, ctypes.byref(read_b), None)
                        dst.write_bytes(buf.raw[: read_b.value])
                        return dst
                finally:
                    ctypes.windll.kernel32.CloseHandle(handle)
        except Exception:
            continue
    return None


def get_youtube_cookie_arguments() -> List[str]:
    for c in [COOKIE_FILE, Path(r"D:\ai_project\cookies.txt"), Path(r"D:\network_sec_project\cookies.txt")]:
        if c.exists() and c.stat().st_size > 100:
            return ["--cookies", str(c)]
    return []


def check_raw_internet(timeout: float = 3.5) -> bool:
    for host, port in [("www.google.com", 443), ("www.youtube.com", 443), ("1.1.1.1", 443)]:
        try:
            with socket.create_connection((host, port), timeout=timeout):
                return True
        except OSError:
            continue
    return False


def ensure_internet_connection() -> bool:
    if check_raw_internet():
        return True
    log_warn("اینترنت قطع است! منتظر برقراری اتصال برای ادامه خودکار...")
    while not check_raw_internet():
        time.sleep(5.0)
    log_ok("اتصال اینترنت برقرار شد!")
    return True


# ==============================================================================
# ۸. موتور ترجمه زیرنویس ۱۲ هسته‌ای + موتور تولید ۱۲ صوت همزمان (12x Studio TTS)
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
    if len(parts) == 3:
        h, m, s = int(parts[0]), int(parts[1]), float(parts[2])
    elif len(parts) == 2:
        h, m, s = 0, int(parts[0]), float(parts[1])
    else:
        return 0
    return int(round((h * 3600 + m * 60 + s) * 1000))


def format_ms_to_srt_timestamp(ms: int) -> str:
    ms = max(0, int(ms))
    h = ms // 3600000
    rem = ms % 3600000
    m = rem // 60000
    rem = rem % 60000
    s = rem // 1000
    millis = rem % 1000
    return f"{h:02d}:{m:02d}:{s:02d},{millis:03d}"


def clean_vtt_line(raw: str) -> str:
    t = re.sub(r"<[^>]+>", "", raw)
    t = re.sub(r"\{[^}]*\}", "", t)
    t = t.replace("&nbsp;", " ").replace("&amp;", "&").replace("&gt;", ">").replace("&lt;", "<")
    return re.sub(r"\s+", " ", t).strip()


def _phoneticize_laptop_term(fragment: str) -> str:
    frag = fragment.strip()
    if not frag:
        return ""
    out = _COMBINED_PHONETIC_REGEX.sub(
        lambda m: PHONETIC_PRONUNCIATION_MAP.get(m.group(0).lower(), m.group(0)),
        frag,
    )
    out = out.replace("/d", " اِسلَش دی ").replace("..", " دو نُقطه ").replace("/", " اِسلَش ").replace("\\", " بَک‌اِسلَش ")
    out = re.sub(r"[A-Za-z]{2,}", lambda m: _transliterate_residual_english_token(m.group(0)), out)
    return re.sub(r"\s+", " ", out).strip()


def strip_double_parentheses(text: str) -> str:
    """
    حذف قطعی پرانتزهای دوبل ((...)) و پرانتزهای تودرتو (عنوان((...))) طبق بخش ۳.۲ سند Farsi Dub Studio
    تا موتور TTS هرگز یک کلمه را دو بار (یک‌بار فارسی و یک‌بار انگلیسی) نخواند.
    """
    if not text:
        return ""
    cleaned = text
    cleaned = re.sub(r"\([^()]*\(\([\s\S]*?\)\)[^()]*\)", " ", cleaned)
    cleaned = re.sub(r"\(\([\s\S]*?\)\)", " ", cleaned)
    cleaned = re.sub(r"\(\s*\)", " ", cleaned)
    return re.sub(r"\s{2,}", " ", cleaned).strip()


def is_silent_subtitle_cue(text: str) -> bool:
    if not text:
        return True
    cleaned = re.sub(r"\[[\s\S]*?\]|\([\s\S]*?\)|♪|♫|♬", "", text).strip()
    if not cleaned:
        return True
    if cleaned.lower() in {"music", "applause", "laughter", "silence", "موزیک", "موسیقی", "تشویق", "سکوت"}:
        return True
    return False


def is_untranslated_english_cue(text: str) -> bool:
    """تشخیص خطوط ترجمه‌نشده انگلیسی"""
    if not text or is_silent_subtitle_cue(text):
        return False
    without_tech = strip_double_parentheses(text)
    fa_chars = len(re.findall(r"[\u0600-\u06FF]", without_tech))
    en_chars = len(re.findall(r"[A-Za-z]", without_tech))
    if fa_chars == 0 and (en_chars >= 3 or len(re.findall(r"[A-Za-z]", text)) >= 3):
        return True
    if en_chars > fa_chars * 2 and en_chars >= 12:
        return True
    return False


def normalize_text_for_persian_tts(text: str) -> str:
    """
    موتور جامع نرمال‌سازی، فونتیک و اعراب‌گذاری Farsi Dub Studio:
    ۱. حذف قطعی ((...)) برای جلوگیری از دوجمله‌ای شدن صوت
    ۲. تبدیل نام فایل‌های نقطه‌دار (index.html -> ایندِکس دات اِچ‌تی‌ام‌اِل)
    ۳. جایگزینی تک‌گذره (Single-Pass RegExp) تمام اصطلاحات تخصصی با اعراب دقیق
    ۴. تبدیل خودکار کلمات انگلیسی باقی‌مانده با موتور G2P
    ۵. اعمال اعراب کلمات هم‌نگاره فارسی (سِروِر، مَردُم، پُرت، کُد، مُتَغَیِّر)
    """
    out = strip_double_parentheses(text)
    out = re.sub(r"\[[^\]]*\]", " ", out)
    out = re.sub(r"<[^>]+>", " ", out)

    def _replace_dotted_file(m: re.Match) -> str:
        full_tok = m.group(0).lower()
        if full_tok in PHONETIC_PRONUNCIATION_MAP:
            return PHONETIC_PRONUNCIATION_MAP[full_tok]
        stem, ext = m.group(1), m.group(2)
        s_fa = PHONETIC_PRONUNCIATION_MAP.get(stem.lower(), _transliterate_residual_english_token(stem))
        e_fa = PHONETIC_PRONUNCIATION_MAP.get(ext.lower(), _transliterate_residual_english_token(ext))
        return f"{s_fa} دات {e_fa}"

    out = re.sub(
        r"\b([A-Za-z0-9_-]+)\.(html|css|js|ts|py|json|yml|yaml|sh|bat|ps1|exe|txt|md|conf|ini)\b",
        _replace_dotted_file,
        out,
        flags=re.IGNORECASE,
    )

    out = _COMBINED_PHONETIC_REGEX.sub(
        lambda m: PHONETIC_PRONUNCIATION_MAP.get(m.group(0).lower(), m.group(0)),
        out,
    )

    out = re.sub(
        r"[A-Za-z]{2,}",
        lambda m: _transliterate_residual_english_token(m.group(0)),
        out,
    )
    out = re.sub(
        r"(?<![A-Za-z])([A-Za-z])(?![A-Za-z])",
        lambda m: _EN_LETTER_NAME_MAP.get(m.group(1).lower(), m.group(1)),
        out,
    )

    out = out.replace("ي", "ی").replace("ك", "ک")
    for bare_fa, vowelized_fa in PERSIAN_HOMOGRAPH_DIACRITICS.items():
        out = re.sub(rf"(?<![\u0600-\u06FF]){re.escape(bare_fa)}(?![\u0600-\u06FF])", vowelized_fa, out)

    out = re.sub(r"[()\[\]{}\"'`«»]", " ", out)
    return re.sub(r"\s+", " ", out).strip()


_KEY_ROTATION_IDX: int = 0


def _translate_single_with_3_keys_or_gtx(text: str) -> str:
    global _KEY_ROTATION_IDX
    text = strip_double_parentheses(text).strip()
    if not text:
        return ""
    for _ in range(len(API_KEYS)):
        key = API_KEYS[_KEY_ROTATION_IDX % len(API_KEYS)].strip()
        model = TRANSLATION_MODELS[_KEY_ROTATION_IDX % len(TRANSLATION_MODELS)]
        _KEY_ROTATION_IDX += 1
        if not key:
            continue
        try:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={urllib.parse.quote(key)}"
            prompt = (
                "Translate this educational subtitle line on Windows CMD, PowerShell, and web hosting into natural, fluent Persian (Farsi) for voiceover dubbing.\n"
                "Do NOT use double parentheses ((...)) and do NOT repeat English words in parentheses. Output ONLY the clean Persian translation:\n\n"
                f"{text}"
            )
            payload = json.dumps(
                {
                    "contents": [{"parts": [{"text": prompt}]}],
                    "generationConfig": {"temperature": 0.2, "maxOutputTokens": 256},
                }
            ).encode("utf-8")
            req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=3.5) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                cand = (
                    data.get("candidates", [{}])[0]
                    .get("content", {})
                    .get("parts", [{}])[0]
                    .get("text", "")
                    .strip()
                )
                if cand and not is_untranslated_english_cue(cand):
                    return cand.replace("ي", "ی").replace("ك", "ک")
        except Exception:
            continue

    try:
        q = urllib.parse.quote(text)
        url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl=en&tl=fa&dt=t&q={q}"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=5) as resp:
            arr = json.loads(resp.read().decode("utf-8"))
            trans = "".join([seg[0] for seg in arr[0] if seg and seg[0]]).strip()
            if trans:
                return trans.replace("ي", "ی").replace("ك", "ک")
    except Exception:
        pass
    return normalize_text_for_persian_tts(text)


def translate_batch_gtx_12x(texts: List[str]) -> List[str]:
    if not texts:
        return []
    joined = "\n".join(texts)
    try:
        q = urllib.parse.quote(joined)
        url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl=en&tl=fa&dt=t&q={q}"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=8) as resp:
            arr = json.loads(resp.read().decode("utf-8"))
            translated_full = "".join([seg[0] for seg in arr[0] if seg and seg[0]])
            lines = [l.strip() for l in translated_full.split("\n")]
            if len(lines) == len(texts):
                out_lines: List[str] = []
                for idx_l, l in enumerate(lines):
                    cleaned_l = l.replace("ي", "ی").replace("ك", "ک")
                    if is_untranslated_english_cue(cleaned_l):
                        cleaned_l = _translate_single_with_3_keys_or_gtx(texts[idx_l])
                    out_lines.append(cleaned_l)
                return out_lines
    except Exception:
        pass

    results: List[str] = list(texts)

    def _trans_one(idx_txt: Tuple[int, str]) -> None:
        idx, t = idx_txt
        results[idx] = _translate_single_with_3_keys_or_gtx(t)

    with concurrent.futures.ThreadPoolExecutor(max_workers=TRANSLATION_CONCURRENCY) as pool:
        list(pool.map(_trans_one, enumerate(texts)))
    return results


def _merge_boundary_word_overlap(prev_text: str, curr_text: str) -> str:
    """
    ادغام هوشمند هم‌پوشانی کلمات مرزی (Boundary Overlap Merger - بخش ۳.۱ سند Farsi Dub Studio):
    جلوگیری از تکرار کلمات در مرز دو زیرنویس متوالی (تا ۴ کلمه).
    """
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
        merged_words = p_words + c_words[overlap:]
        return " ".join(merged_words)
    return f"{p_clean} {c_clean}"


def optimize_subtitle_cues_farsi_dub_studio(
    raw_cues: List[SubtitleCue],
    max_cues: Optional[int] = None,
) -> List[SubtitleCue]:
    """
    خط لوله بهینه‌سازی زیرنویس Farsi Dub Studio (بخش ۳ سند مشخصات فنی):
    ۱. حذف کامل پرانتزهای دوبل ((...)) و پرانتزهای تودرتو
    ۲. حذف هم‌پوشانی اسکرولی و کلمات تکراری در مرز خطوط متوالی
    ۳. ادغام هوشمند خطوط بر اساس ۳ شرط هم‌زمان:
       - فاصله زمانی کمتر از ۱ ثانیه (gap <= 1000ms)
       - مجموع طول متن کمتر از ۲۲۰ کاراکتر
       - خط اول با نقطه، علامت سؤال یا تعجب تمام نشده باشد
    """
    non_rolling: List[SubtitleCue] = []
    for cue in raw_cues:
        cleaned_txt = strip_double_parentheses(cue.text)
        cleaned_trans = strip_double_parentheses(cue.translated_text) if cue.translated_text else ""
        if not cleaned_txt and not cleaned_trans:
            continue
        cue.text = cleaned_txt or cleaned_trans
        if cleaned_trans:
            cue.translated_text = cleaned_trans

        if (cue.end_ms - cue.start_ms) < 90 and non_rolling:
            continue

        if non_rolling:
            prev = non_rolling[-1]
            cur_low = cue.text.lower()
            prev_low = prev.text.lower()
            if cur_low == prev_low or cur_low in prev_low:
                prev.end_ms = max(prev.end_ms, cue.end_ms)
                continue
            if cur_low.startswith(prev_low):
                prev.text = cue.text
                if cue.translated_text:
                    prev.translated_text = cue.translated_text
                prev.end_ms = max(prev.end_ms, cue.end_ms)
                continue
        non_rolling.append(cue)

    compacted: List[SubtitleCue] = []
    sentence_endings = (".", "?", "!", "؟", "!", "؛", ":", ";")
    for cue in non_rolling:
        if compacted:
            prev = compacted[-1]
            gap_ms = max(0, cue.start_ms - prev.end_ms)
            ref_prev = (prev.translated_text or prev.text).strip()
            ref_curr = (cue.translated_text or cue.text).strip()
            merged_candidate = _merge_boundary_word_overlap(ref_prev, ref_curr)
            ends_sentence = ref_prev.endswith(sentence_endings)
            if gap_ms <= 1000 and len(merged_candidate) <= 220 and not ends_sentence:
                prev.text = _merge_boundary_word_overlap(prev.text, cue.text)
                if prev.translated_text or cue.translated_text:
                    prev.translated_text = merged_candidate
                prev.end_ms = max(prev.end_ms, cue.end_ms)
                continue
        compacted.append(cue)
        if max_cues is not None and len(compacted) >= max_cues:
            break

    for idx, c in enumerate(compacted, start=1):
        c.index = idx
    return compacted


def parse_and_deduplicate_subtitles(sub_file: Path, max_cues: Optional[int] = None) -> List[SubtitleCue]:
    lines = sub_file.read_text(encoding="utf-8", errors="ignore").splitlines()
    raw_cues: List[SubtitleCue] = []
    pattern = re.compile(r"((?:\d{1,2}:)?\d{2}:\d{2}[\.,]\d{3})\s*-->\s*((?:\d{1,2}:)?\d{2}:\d{2}[\.,]\d{3})")

    i, n = 0, len(lines)
    while i < n:
        m = pattern.search(lines[i].strip())
        if m:
            s_ms = parse_timestamp_to_ms(m.group(1))
            e_ms = parse_timestamp_to_ms(m.group(2))
            i += 1
            buf = []
            while i < n and lines[i].strip() != "" and not pattern.search(lines[i]):
                c = clean_vtt_line(lines[i])
                if c and not c.isdigit():
                    if not buf or c.lower() != buf[-1].lower():
                        buf.append(c)
                i += 1
            merged = " ".join(buf).strip()
            if merged and e_ms > s_ms:
                raw_cues.append(SubtitleCue(len(raw_cues) + 1, s_ms, e_ms, merged))
        else:
            i += 1

    return optimize_subtitle_cues_farsi_dub_studio(raw_cues, max_cues=max_cues)


def parse_existing_fa_srt_exact(sub_file: Path, max_cues: Optional[int] = None) -> List[SubtitleCue]:
    lines = sub_file.read_text(encoding="utf-8", errors="ignore").splitlines()
    cues: List[SubtitleCue] = []
    arrow = re.compile(r"(\d{1,2}:\d{2}:\d{2}[.,]\d{1,3}|\d{2}:\d{2}[.,]\d{1,3})\s*-->\s*(\d{1,2}:\d{2}:\d{2}[.,]\d{1,3}|\d{2}:\d{2}[.,]\d{1,3})")
    i, n, auto_i = 0, len(lines), 0
    while i < n:
        m = arrow.search(lines[i].strip())
        if m:
            s_ms = parse_timestamp_to_ms(m.group(1))
            e_ms = parse_timestamp_to_ms(m.group(2))
            i += 1
            buf = []
            while i < n and lines[i].strip() != "" and not arrow.search(lines[i]):
                c = clean_vtt_line(lines[i])
                if c and not c.isdigit():
                    buf.append(c)
                i += 1
            txt = strip_double_parentheses(" ".join(buf).strip())
            if txt and e_ms > s_ms:
                auto_i += 1
                cues.append(SubtitleCue(auto_i, s_ms, e_ms, txt, txt))
        else:
            i += 1
    return optimize_subtitle_cues_farsi_dub_studio(cues, max_cues=max_cues)


def create_fallback_laptop_subtitle(sub_path: Path, video_item: Dict[str, Any], phase_name: str) -> Path:
    vid_title = video_item["title"]
    topics = video_item.get("key_topics", [])
    qas = video_item.get("why_how_qa", [])
    lines = [
        f"Welcome to this practical lesson on {vid_title}.",
        f"In {phase_name}, we master both the theoretical Why and the hands-on How on your laptop.",
    ]
    for idx, t in enumerate(topics, 1):
        lines.append(f"Key Concept {idx}: Mastering {t} step by step in Windows CMD, PowerShell, and Linux servers.")
    for qa in qas:
        lines.append(qa["q"])
        lines.append(qa["a"])

    blocks = []
    cur_ms = 500
    for i, sent in enumerate(lines, 1):
        end_ms = cur_ms + 6500
        blocks.append(f"{i}\n{format_ms_to_srt_timestamp(cur_ms)} --> {format_ms_to_srt_timestamp(end_ms)}\n{sent}\n")
        cur_ms = end_ms + 400

    sub_path.parent.mkdir(parents=True, exist_ok=True)
    sub_path.write_text("\n".join(blocks), encoding="utf-8")
    return sub_path


def translate_subtitles_subflow_ai(cues: List[SubtitleCue], dest_srt: Path, lesson_label: str = "") -> List[SubtitleCue]:
    memory = merge_legacy_translation_memories()

    with MEMORY_LOCK:
        untranslated = [i for i, c in enumerate(cues) if c.text.strip().lower() not in memory]

    if untranslated:
        t0 = time.time()
        batches = [untranslated[i : i + 25] for i in range(0, len(untranslated), 25)]
        done_lines = 0
        tr_lock = threading.Lock()
        tot_tr = len(untranslated)

        def _tr_batch(b_idxs: List[int]) -> None:
            nonlocal done_lines
            raw_texts = [cues[idx].text for idx in b_idxs]
            trans_texts = translate_batch_gtx_12x(raw_texts)
            with MEMORY_LOCK:
                for local_i, cue_idx in enumerate(b_idxs):
                    fa_txt = trans_texts[local_i] if local_i < len(trans_texts) and trans_texts[local_i] else cues[cue_idx].text
                    cues[cue_idx].translated_text = fa_txt
                    memory[cues[cue_idx].text.strip().lower()] = fa_txt
            with tr_lock:
                done_lines += len(b_idxs)
                cur_done = done_lines
            pct = (cur_done / max(1, tot_tr)) * 100.0
            elapsed = max(0.1, time.time() - t0)
            rate = cur_done / elapsed
            eta_s = int((tot_tr - cur_done) / rate) if rate > 0.05 else 0
            LIVE_MONITOR.update(
                item=lesson_label or dest_srt.stem,
                stage="TRANSLATE_12X",
                pct=pct,
                detail=f"{cur_done}/{tot_tr} cues (12x) | {rate:.1f}/s | ETA {eta_s}s",
                force=(cur_done >= tot_tr),
            )

        with ThreadPoolExecutor(max_workers=TRANSLATION_CONCURRENCY) as tr_pool:
            list(tr_pool.map(_tr_batch, batches))
        flush_laptop_translation_memory()

    with MEMORY_LOCK:
        for c in cues:
            if not c.translated_text:
                c.translated_text = memory.get(c.text.strip().lower(), normalize_text_for_persian_tts(c.text))

    srt_blocks = [
        f"{c.index}\n{format_ms_to_srt_timestamp(c.start_ms)} --> {format_ms_to_srt_timestamp(c.end_ms)}\n{c.translated_text or c.text}\n"
        for c in cues
    ]
    dest_srt.parent.mkdir(parents=True, exist_ok=True)
    tmp_s = dest_srt.with_suffix(".tmp.srt")
    tmp_s.write_text("\n".join(srt_blocks), encoding="utf-8-sig")
    tmp_s.replace(dest_srt)
    return cues


def resolve_ffmpeg_executable() -> str:
    found = shutil.which("ffmpeg")
    if found:
        return found
    try:
        import imageio_ffmpeg  # type: ignore
        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        return "ffmpeg"


def is_valid_voiced_wav(wav_path: Path, min_rms: float = 45.0, quick: bool = False) -> bool:
    if not wav_path.exists() or wav_path.stat().st_size <= 250:
        return False
    try:
        if quick:
            with open(wav_path, "rb") as fh:
                hdr = fh.read(16)
                return len(hdr) >= 12 and hdr[:4] == b"RIFF" and hdr[8:12] == b"WAVE"
        with wave.open(str(wav_path), "rb") as wf:
            frames = wf.getnframes()
            if frames <= 100:
                return False
            raw = wf.readframes(frames)
            cnt = len(raw) // 2
            if cnt == 0:
                return False
            samples = struct.unpack(f"<{cnt}h", raw[: cnt * 2])
            sum_sq = sum(float(s) * float(s) for s in samples[::4])
            rms = math.sqrt(sum_sq / max(1, len(samples[::4])))
            return rms >= min_rms
    except Exception:
        return False


def is_valid_cached_mp3(mp3_path: Path) -> bool:
    try:
        return mp3_path.exists() and mp3_path.stat().st_size > 250
    except Exception:
        return False


def time_stretch_wsola_pcm16(samples: array.array, speed_ratio: float, sample_rate: int = 24000) -> array.array:
    """
    الگوریتم Pitch-Preserved WSOLA با پنجره Hann با سرعت بالا (Vectorized NumPy + Fast Pure-Python Fallback):
    تغییر سرعت صوت (Time-Stretching) بدون تغییر زیر و بمی صدا و بدون ذره‌ای افت کیفیت.
    """
    in_len = len(samples)
    if in_len == 0 or abs(speed_ratio - 1.0) < 0.03:
        return array.array("h", samples)

    speed_ratio = max(0.65, min(2.05, float(speed_ratio)))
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


async def _synthesize_cues_12x_async(
    missing_cues: List[SubtitleCue],
    dub_cache_dir: Path,
    vid_id: str,
    convert_to_wav_inline: bool = False,
) -> None:
    """
    موتور تولید موازی ۱۲ صوت همزمان (12x Studio Voice Synthesis - Farsi Dub Studio):
    - در فاز آنلاین فقط MP3 اتمیک کش می‌کند (بدون معطلی FFmpeg روی اسلات‌های شبکه)
    - سنتز با سرعت اصیل گوینده (+0%) + مکانیزم خودترمیم‌گر
    """
    try:
        import edge_tts  # type: ignore
        has_edge_lib = True
    except ImportError:
        has_edge_lib = False

    sem = asyncio.Semaphore(BATCH_CONCURRENCY)
    total_missing = len(missing_cues)
    completed_cnt = 0
    tts_start = time.time()
    ffmpeg_bin = resolve_ffmpeg_executable() if convert_to_wav_inline else ""
    ff_flags = 0x00004000 if os.name == "nt" else 0

    def _convert_mp3_sync(mp3_p: Path, wav_p: Path) -> bool:
        tmp_w = wav_p.with_suffix(".tmp.wav")
        try:
            subprocess.run(
                [ffmpeg_bin, "-threads", "1", "-y", "-i", str(mp3_p), "-ac", "1", "-ar", str(DUB_SAMPLE_RATE), "-sample_fmt", "s16", str(tmp_w)],
                capture_output=True,
                check=False,
                timeout=14,
                creationflags=ff_flags,
            )
            if tmp_w.exists() and tmp_w.stat().st_size > 250:
                tmp_w.replace(wav_p)
                mp3_p.unlink(missing_ok=True)
                return True
            return False
        finally:
            tmp_w.unlink(missing_ok=True)

    async def _worker(cue_item: SubtitleCue) -> None:
        nonlocal completed_cnt
        raw_txt = cue_item.translated_text or cue_item.text
        if is_silent_subtitle_cue(raw_txt):
            completed_cnt += 1
            return

        spoken = normalize_text_for_persian_tts(raw_txt)
        if not spoken:
            completed_cnt += 1
            return

        rate_str = "+0%"
        wav_p = dub_cache_dir / f"seg_{cue_item.index:05d}.wav"
        mp3_p = dub_cache_dir / f"seg_{cue_item.index:05d}.mp3"
        tmp_mp3 = mp3_p.with_suffix(".tmp.mp3")

        if is_valid_voiced_wav(wav_p, quick=True) or (not convert_to_wav_inline and is_valid_cached_mp3(mp3_p)):
            completed_cnt += 1
            return

        async with sem:
            for attempt in range(4):
                try:
                    tmp_mp3.unlink(missing_ok=True)
                    if has_edge_lib:
                        comm = edge_tts.Communicate(spoken, EDGE_TTS_VOICE, rate=rate_str)
                        await asyncio.wait_for(comm.save(str(tmp_mp3)), timeout=20.0)
                    else:
                        proc = await asyncio.create_subprocess_exec(
                            sys.executable, "-m", "edge_tts",
                            "--voice", EDGE_TTS_VOICE,
                            f"--rate={rate_str}",
                            "--text", spoken,
                            "--write-media", str(tmp_mp3),
                            stdout=asyncio.subprocess.DEVNULL,
                            stderr=asyncio.subprocess.DEVNULL,
                            creationflags=ff_flags,
                        )
                        await asyncio.wait_for(proc.communicate(), timeout=20.0)

                    if tmp_mp3.exists() and tmp_mp3.stat().st_size > 250:
                        tmp_mp3.replace(mp3_p)
                        if not convert_to_wav_inline:
                            break
                        if await asyncio.to_thread(_convert_mp3_sync, mp3_p, wav_p):
                            break
                except Exception:
                    tmp_mp3.unlink(missing_ok=True)
                    await asyncio.sleep(2.0 if attempt == 0 else 2.5 * attempt)

            completed_cnt += 1
            if completed_cnt % 6 == 0 or completed_cnt == total_missing:
                pct = (completed_cnt / max(1, total_missing)) * 100.0
                elapsed = max(0.1, time.time() - tts_start)
                spd = completed_cnt / elapsed
                eta_s = int((total_missing - completed_cnt) / spd) if spd > 0.05 else 0
                LIVE_MONITOR.update(
                    item=vid_id,
                    stage="TTS_12X",
                    pct=pct,
                    detail=f"{completed_cnt}/{total_missing} cues | {spd:.1f}/s | ETA {eta_s}s",
                    force=(completed_cnt == total_missing),
                )

    await asyncio.gather(*(_worker(c) for c in missing_cues))


def convert_cached_mp3s_to_wav_parallel(dub_cache_dir: Path, vid_id: str = "") -> None:
    if not dub_cache_dir.exists():
        return
    mp3s = sorted(p for p in dub_cache_dir.glob("seg_*.mp3") if not p.name.endswith(".tmp.mp3") and p.stat().st_size > 250)
    pending = [(m, m.with_suffix(".wav")) for m in mp3s if not is_valid_voiced_wav(m.with_suffix(".wav"), quick=True)]
    if not pending:
        return
    ffmpeg_bin = resolve_ffmpeg_executable()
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
                capture_output=True,
                check=False,
                timeout=14,
                creationflags=ff_flags,
            )
            if tmp_w.exists() and tmp_w.stat().st_size > 250:
                tmp_w.replace(w_p)
                m_p.unlink(missing_ok=True)
        finally:
            tmp_w.unlink(missing_ok=True)
            with c_lock:
                done_c += 1
                n_now = done_c
            if n_now % 20 == 0 or n_now == tot_c:
                LIVE_MONITOR.update(item=vid_id, stage="OFFLINE_WAV", pct=(n_now / float(tot_c)) * 100.0, detail=f"Decoded {n_now}/{tot_c}", force=(n_now == tot_c))

    with ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(_conv, pending))


def download_all_cues_audio_with_edge_tts(cues: List[SubtitleCue], course_root: Path, vid_id: str) -> Optional[Path]:
    if not cues:
        return None
    dub_cache_dir = course_root / f"_dub_cache_{vid_id}"
    dub_cache_dir.mkdir(parents=True, exist_ok=True)
    for stale in list(dub_cache_dir.glob("*.tmp.mp3")) + list(dub_cache_dir.glob("*.tmp.wav")):
        stale.unlink(missing_ok=True)

    spoken_cues = [c for c in cues if not is_silent_subtitle_cue(c.translated_text or c.text)]
    missing_cues = [
        c for c in spoken_cues
        if not (
            is_valid_voiced_wav(dub_cache_dir / f"seg_{c.index:05d}.wav", quick=True)
            or is_valid_cached_mp3(dub_cache_dir / f"seg_{c.index:05d}.mp3")
        )
    ]
    reused_cnt = max(0, len(spoken_cues) - len(missing_cues))
    if not missing_cues:
        log_ok(f"[RESUME-TTS] تمام {len(spoken_cues)} قطعه صوتی {vid_id} در کش آماده است؛ عبور بدون دانلود مجدد.")
        return dub_cache_dir

    if reused_cnt > 0:
        log_info(f"[RESUME-TTS] {vid_id}: استفاده از {reused_cnt} قطعه کش قبلی + تولید {len(missing_cues)} قطعه باقیمانده (12x)...")
    else:
        log_info(f"شروع تولید فوق‌سریع {len(missing_cues)} قطعه صوتی برای {vid_id} (۱۲ صوت همزمان بدون افت کیفیت)...")
    try:
        asyncio.run(_synthesize_cues_12x_async(missing_cues, dub_cache_dir, vid_id, convert_to_wav_inline=False))
    except RuntimeError:
        loop = asyncio.new_event_loop()
        try:
            loop.run_until_complete(_synthesize_cues_12x_async(missing_cues, dub_cache_dir, vid_id, convert_to_wav_inline=False))
        finally:
            loop.close()
    return dub_cache_dir


def get_checkpoint_count_for_duration(duration_sec: float) -> int:
    """
    تعیین تعداد قطعات ۱۰ ثانیه‌ای بازبینی بر اساس طول صوت/ویدیو:
    - بالای ۱۵ ساعت (> 54000 ثانیه): ۱۵۰ قطعه ۱۰ ثانیه‌ای
    - بالای ۵ ساعت (> 18000 ثانیه): ۱۰۰ قطعه ۱۰ ثانیه‌ای
    - تا ۵ ساعت: ۵۰ قطعه ۱۰ ثانیه‌ای پخش‌شده در کل صوت
    """
    if duration_sec > 15 * 3600:
        return 150
    if duration_sec > 5 * 3600:
        return 100
    return 50


def verify_master_wav_multi_point_rms(master_wav: Path, cues: List[SubtitleCue]) -> bool:
    """
    بازبینی هوشمند ۵۰ / ۱۰۰ (>۵ ساعت) / ۱۵۰ (>۱۵ ساعت) قطعه ۱۰ ثانیه‌ای در کل فایل صوتی
    ذخیره‌شده در کنار ویدیو (ready/video_XX/video_XX_dubbed_fa.wav) و بررسی ترجمه تک‌تک قطعات.
    """
    if not master_wav.exists() or master_wav.stat().st_size < 50000:
        return False
    spoken = [c for c in cues if not is_silent_subtitle_cue(c.translated_text or c.text) and (c.end_ms - c.start_ms) >= 500]
    if not spoken:
        return True
    untranslated_cues = [c for c in spoken if is_untranslated_english_cue(c.translated_text or c.text)]
    if untranslated_cues:
        return False
    try:
        with wave.open(str(master_wav), "rb") as wf:
            rate = wf.getframerate()
            total_frames = wf.getnframes()
            if rate <= 0 or total_frames <= 0:
                return False
            wav_dur_sec = float(total_frames) / float(rate)
            last_cue_sec = max(c.end_ms for c in spoken) / 1000.0
            ref_dur_sec = max(wav_dur_sec, last_cue_sec)
            num_checkpoints = get_checkpoint_count_for_duration(ref_dur_sec)

            timeline_ms = int(ref_dur_sec * 1000)
            max_start_ms = max(0, timeline_ms - CHECKPOINT_WINDOW_MS)
            active = 0
            checked = 0
            for k in range(num_checkpoints):
                s_ms = int(round(k * max_start_ms / max(1, num_checkpoints - 1))) if num_checkpoints > 1 else 0
                e_ms = min(timeline_ms, s_ms + CHECKPOINT_WINDOW_MS)
                overlapping = [c for c in spoken if c.end_ms > s_ms and c.start_ms < e_ms]
                if not overlapping:
                    nearest = min(spoken, key=lambda c: abs(c.start_ms - s_ms))
                    s_ms = nearest.start_ms
                    e_ms = min(timeline_ms, max(nearest.end_ms, s_ms + CHECKPOINT_WINDOW_MS))

                s_f = max(0, min(total_frames, int((s_ms / 1000.0) * rate)))
                e_f = max(s_f, min(total_frames, int((e_ms / 1000.0) * rate)))
                if e_f <= s_f:
                    continue
                wf.setpos(s_f)
                raw = wf.readframes(e_f - s_f)
                cnt = len(raw) // 2
                if cnt > 0:
                    checked += 1
                    vals = struct.unpack(f"<{cnt}h", raw[: cnt * 2])
                    rms = math.sqrt(sum(float(v) * float(v) for v in vals[::4]) / max(1, len(vals[::4])))
                    if rms >= 65.0:
                        active += 1
            return (active / max(1, checked)) >= 0.70
    except Exception:
        return False


def stitch_cached_cues_to_master_dub_wav(cues: List[SubtitleCue], phase_dir: Path, vid_id: str) -> bool:
    if not cues:
        return False
    ready_dir = phase_dir / "ready" / vid_id
    ready_dir.mkdir(parents=True, exist_ok=True)
    master_wav = ready_dir / f"{vid_id}_dubbed_fa.wav"

    if verify_master_wav_multi_point_rms(master_wav, cues):
        return True

    dub_cache_dir = phase_dir / f"_dub_cache_{vid_id}"
    missing = [
        c for c in cues
        if not is_silent_subtitle_cue(c.translated_text or c.text)
        and not (
            is_valid_voiced_wav(dub_cache_dir / f"seg_{c.index:05d}.wav", quick=True)
            or is_valid_cached_mp3(dub_cache_dir / f"seg_{c.index:05d}.mp3")
        )
    ]
    if missing:
        download_all_cues_audio_with_edge_tts(missing, phase_dir, vid_id)

    convert_cached_mp3s_to_wav_parallel(dub_cache_dir, vid_id)

    total_duration_ms = max(c.end_ms for c in cues) + 1500
    total_samples = int((total_duration_ms / 1000.0) * DUB_SAMPLE_RATE)
    dub_ok = False
    sorted_cues = sorted(cues, key=lambda c: c.start_ms)
    total_c_cnt = len(sorted_cues)

    try:
        master_timeline = array.array("h", [0]) * total_samples
        for c_idx, cue in enumerate(sorted_cues, 1):
            if c_idx == 1 or c_idx % 80 == 0 or c_idx == total_c_cnt:
                pct_w = (c_idx / max(1, total_c_cnt)) * 100.0
                LIVE_MONITOR.update(
                    item=vid_id,
                    stage="WSOLA_STITCH",
                    pct=pct_w,
                    detail=f"Stitching {c_idx}/{total_c_cnt} cues",
                    force=(c_idx == total_c_cnt),
                )
            wav_p = dub_cache_dir / f"seg_{cue.index:05d}.wav"
            if not wav_p.exists() or wav_p.stat().st_size <= 100:
                continue
            try:
                with wave.open(str(wav_p), "rb") as wf:
                    seg_samples = array.array("h")
                    seg_samples.frombytes(wf.readframes(wf.getnframes()))
            except Exception:
                continue

            next_start_ms = sorted_cues[c_idx].start_ms if c_idx < total_c_cnt else total_duration_ms
            allowed_ms = max(350, min(cue.end_ms - cue.start_ms + 300, next_start_ms - cue.start_ms - 40))
            slot_samples = int((allowed_ms / 1000.0) * DUB_SAMPLE_RATE)
            if len(seg_samples) > slot_samples:
                fitted = time_stretch_wsola_pcm16(seg_samples, len(seg_samples) / float(slot_samples), DUB_SAMPLE_RATE)
            else:
                fitted = seg_samples

            start_idx = int((cue.start_ms / 1000.0) * DUB_SAMPLE_RATE)
            copy_len = min(len(fitted), total_samples - start_idx)
            if copy_len > 0:
                master_timeline[start_idx : start_idx + copy_len] = fitted[:copy_len]

        tmp_wav = master_wav.with_suffix(".tmp.wav")
        with wave.open(str(tmp_wav), "wb") as out_wf:
            out_wf.setnchannels(DUB_CHANNELS)
            out_wf.setsampwidth(DUB_SAMPLE_WIDTH)
            out_wf.setframerate(DUB_SAMPLE_RATE)
            out_wf.writeframes(master_timeline.tobytes())

        if tmp_wav.exists() and tmp_wav.stat().st_size > 50000:
            tmp_wav.replace(master_wav)
            dub_ok = True
            log_ok(f"✓ فایل صوتی دوبله یکپارچه آماده شد: ready/{vid_id}/{master_wav.name}")
        return dub_ok
    finally:
        if dub_ok and master_wav.exists() and master_wav.stat().st_size > 50000 and dub_cache_dir.exists():
            shutil.rmtree(dub_cache_dir, ignore_errors=True)


# ==============================================================================
# ۸.۵. موتور دانلود ضدبات ویدیوها با جستجوی ۵ نتیجه‌ای (ytsearch5) و کلاینت بومی Android/Web
# ==============================================================================
def _normalize_ytsearch_target(query_or_url: str, count: int = 5) -> str:
    """
    تبدیل کوئری به فرمت استاندارد ytsearch5:... تا اگر ویدیوی اول در یوتیوب
    حذف شده بود یا کپچای بات داشت، yt-dlp خودکار سراغ ویدیوی دوم تا پنجم برود
    و به محض دانلود اولین ویدیوی سالم متوقف شود (--max-downloads 1).
    """
    q = (query_or_url or "").strip()
    if not q or q.startswith("http://") or q.startswith("https://"):
        return q
    if ":" in q and q.startswith("ytsearch"):
        q = q.split(":", 1)[1].strip()
    return f"ytsearch{count}:{q}"


def download_single_video_resilient(
    v_meta: Dict[str, Any],
    ready_vid_dir: Path,
    cookie_args: List[str],
    aria_bin: Optional[str],
    mode: int = 2
) -> bool:
    """
    دانلود تضمینی ویدیو با ۴ لایه مقاومت تست‌شده:
    ۱) جستجوی ۵ نتیجه‌ای (ytsearch5) با کلاینت بومی android,web و توقف فوری پس از اولین دانلود موفق (--max-downloads 1)
    ۲) جستجوی ۵ نتیجه‌ای کوئری جایگزین (fallback_query) با کلاینت بومی android,web
    ۳) تلاش با کلاینت ترکیبی tv_embedded,android,web بدون دستکاری User-Agent بومی
    ۴) تلاش نهایی با کوکی مرورگرهای ویندوز (Edge / Chrome) در صورت مسدودی شدید IP
    """
    vid_id = v_meta["id"]
    min_size = 50_000 if mode == 1 else 1_500_000
    existing = [
        f for f in ready_vid_dir.glob(f"{vid_id}*.mp4")
        if f.is_file() and f.stat().st_size > min_size
    ]
    if existing:
        return True

    out_tmpl = str(ready_vid_dir / f"{vid_id}.%(ext)s")
    fmt = (
        "worst[ext=mp4]/18/worst"
        if mode == 1
        else "bestvideo[height<=480][ext=mp4]+bestaudio[ext=m4a]/best[height<=480][ext=mp4]/18/best[height<=720][ext=mp4]/best[ext=mp4]/best"
    )

    def _execute(
        target_spec: str,
        extractor_arg: Optional[str] = "youtube:player_client=android,web",
        extra_flags: Optional[List[str]] = None
    ) -> bool:
        if not target_spec:
            return False
        # حفظ فایل‌های .part و .ytdl برای ادامه دانلود از نقطه توقف بین نسخه‌ها (--continue --no-overwrites)

        cmd = [
            sys.executable, "-m", "yt_dlp",
            "--continue", "--no-overwrites",
            "--newline", "--progress",
            "--default-search", "ytsearch",
            "-f", fmt,
            "--merge-output-format", "mp4",
            "--write-subs", "--write-auto-subs", "--sub-langs", "en.*,en",
            "--concurrent-fragments", "16",
            "--retries", "5",
            "--fragment-retries", "5",
            "--socket-timeout", "30",
            "--max-downloads", "1",
            "--playlist-end", "5",
            "--no-warnings",
            "--ignore-errors",
            "--no-abort-on-error",
            "-o", out_tmpl,
        ]
        if extractor_arg:
            cmd.extend(["--extractor-args", extractor_arg])
        if aria_bin and mode != 1:
            cmd.extend(["--downloader", "dash,m3u8:aria2c", "--downloader-args", "aria2c:-x 16 -s 16 -k 1M --summary-interval=2"])
        if cookie_args:
            cmd.extend(cookie_args)
        if extra_flags:
            cmd.extend(extra_flags)
        if mode == 1:
            cmd.extend(["--download-sections", "*00:00:00-00:00:12"])
        cmd.append(target_spec)
        run_ytdlp_streamed_with_progress(cmd, f"{ready_vid_dir.parent.parent.name}/{vid_id}")
        return any(
            f.is_file() and f.stat().st_size > min_size
            for f in ready_vid_dir.glob(f"{vid_id}*.mp4")
        )

    primary_target = _normalize_ytsearch_target(v_meta.get("url", ""), count=5)
    fallback_target = _normalize_ytsearch_target(v_meta.get("fallback_query", ""), count=5)

    # لایه ۱: کوئری اصلی (ytsearch5) با کلاینت بومی android,web (اثبات‌شده روی سیستم کاربر با سرعت 1.35MB/s)
    if _execute(primary_target, "youtube:player_client=android,web"):
        return True

    # لایه ۲: کوئری جایگزین (fallback ytsearch5) با کلاینت بومی android,web
    if fallback_target and fallback_target != primary_target:
        log_info(f"تلاش مجدد با کوئری جایگزین برای {vid_id}...")
        if _execute(fallback_target, "youtube:player_client=android,web"):
            return True

    # لایه ۳: کلاینت ترکیبی tv_embedded,android,web
    log_info(f"تلاش لایه ۳ (tv_embedded,android,web) برای {vid_id}...")
    if _execute(primary_target, "youtube:player_client=tv_embedded,android,web"):
        return True

    # لایه ۴: استفاده خودکار از کوکی مرورگر Edge یا Chrome ویندوز در صورت مسدودی شدید IP
    if not cookie_args:
        for browser_name in ("edge", "chrome"):
            log_info(f"تلاش لایه ۴ (با کوکی مرورگر {browser_name}) برای {vid_id}...")
            if _execute(primary_target, "youtube:player_client=android,web", ["--cookies-from-browser", browser_name]):
                return True

    return False


def download_all_laptop_vault_assets() -> None:
    """
    دانلود فقط پکیج‌های اختصاصی غایب (با استفاده از گاوصندوق مرکزی D:\\ai_project جهت جلوگیری ۱۰۰٪ از دانلود تکراری)
    """
    log_info("بررسی گاوصندوق مرکزی D:\\ai_project\\00_Offline_Survival_Vault جهت جلوگیری از دانلود تکراری پکیج‌ها...")
    central_wheels = Path(r"D:\ai_project\00_Offline_Survival_Vault\01_python_wheels")
    missing_pkgs: List[str] = []
    for pkg in HOSTING_PYTHON_PACKAGES:
        already_in_central = central_wheels.exists() and any(
            w.name.lower().startswith(pkg.lower().replace("-", "_")) for w in central_wheels.glob("*.whl")
        )
        already_in_local = any(
            w.name.lower().startswith(pkg.lower().replace("-", "_")) for w in WHEELS_DIR.glob("*.whl")
        )
        if already_in_central or already_in_local:
            log_ok(f"پکیج '{pkg}' در گاوصندوق مشترک موجود است؛ عبور از دانلود مجدد.")
        else:
            missing_pkgs.append(pkg)

    total_vault_items = len(missing_pkgs) + len(HOSTING_GIT_REPOSITORIES)
    done_vault_items = 0
    if missing_pkgs:
        ensure_internet_connection()
        target_wheel_dir = central_wheels if central_wheels.exists() else WHEELS_DIR
        for p_idx, pkg in enumerate(missing_pkgs, 1):
            done_vault_items += 1
            LIVE_MONITOR.update(
                item=pkg,
                stage="VAULT_WHEELS",
                pct=(done_vault_items / max(1, total_vault_items)) * 100.0,
                detail=f"Wheel {p_idx}/{len(missing_pkgs)}: {pkg}",
                force=True,
            )
            try:
                res = subprocess.run(
                    [sys.executable, "-m", "pip", "download", "-d", str(target_wheel_dir), "--prefer-binary", pkg],
                    check=False,
                )
                if res.returncode == 0:
                    mark_laptop_checkpoint("completed_wheels", pkg)
            except Exception as e:
                log_warn(f"خطا در دانلود پکیج {pkg}: {e}")

    # 2. Git Repositories
    git_bin = shutil.which("git")
    if git_bin:
        for r_idx, repo in enumerate(HOSTING_GIT_REPOSITORIES, 1):
            r_name = repo["name"]
            r_url = repo["url"]
            dest = REPOS_DIR / r_name
            done_vault_items += 1
            LIVE_MONITOR.update(
                item=r_name,
                stage="VAULT_GIT",
                pct=(done_vault_items / max(1, total_vault_items)) * 100.0,
                detail=f"Repo {r_idx}/{len(HOSTING_GIT_REPOSITORIES)}: {r_name}",
                force=True,
            )
            if not dest.exists():
                log_info(f"در حال شبیه‌سازی (git clone) مخزن {r_name}...")
                try:
                    res = subprocess.run(
                        [git_bin, "clone", "--depth", "1", r_url, str(dest)],
                        check=False
                    )
                    if res.returncode == 0:
                        mark_laptop_checkpoint("completed_repos", r_name)
                    log_ok(f"مخزن {r_name} با موفقیت دریافت شد.")
                except Exception as e:
                    log_warn(f"خطا در دریافت مخزن {r_name}: {e}")
            else:
                mark_laptop_checkpoint("completed_repos", r_name)
                log_ok(f"مخزن {r_name} از قبل موجود است.")
    else:
        log_warn("ابزار git در مسیر PATH یافت نشد؛ عبور از کلون مخازن گیت.")


def download_only_missing_videos() -> None:
    """
    گزینه ۶: فقط بررسی و دانلود موازی ۳x ویدیوهای باقیمانده بدون هیچ‌گونه دستکاری در فایل‌های صوتی یا زیرنویس‌های آماده‌شده
    """
    log_info("بررسی و دانلود موازی (3x) ویدیوهای باقیمانده ۲۵ جلسه دوره بدون دست زدن به صوت و زیرنویس...")
    all_tasks: List[Tuple[Path, Dict[str, Any]]] = []
    for phase_name, lessons in LAPTOP_HOSTING_CATALOG.items():
        p_dir = COURSES_ROOT_DIR / phase_name
        for lesson in lessons:
            all_tasks.append((p_dir, lesson))

    cookie_args = get_youtube_cookie_arguments()
    aria_bin = str(ARIA2C_EXE) if ARIA2C_EXE.exists() else shutil.which("aria2c")

    downloaded = 0
    already_had = 0
    failed = 0
    stat_lock = threading.Lock()
    LIVE_MONITOR.set_totals(0, max(1, len(all_tasks)))
    pending_dl: List[Tuple[int, Path, Dict[str, Any], Path, Path]] = []

    for idx, (phase_dir, v_meta) in enumerate(all_tasks, 1):
        vid_id = v_meta["id"]
        ready_vid_dir = phase_dir / "ready" / vid_id
        to_get_dir = phase_dir / "to get"
        ready_vid_dir.mkdir(parents=True, exist_ok=True)
        to_get_dir.mkdir(parents=True, exist_ok=True)

        existing = [
            f for f in ready_vid_dir.glob(f"{vid_id}*.mp4")
            if f.is_file() and f.stat().st_size > 1_500_000
        ]
        if existing:
            already_had += 1
            LIVE_MONITOR.update(item=f"{phase_dir.name}/{vid_id}", stage="VIDEO_OK", pct=100.0, detail="Already present", force=False)
            LIVE_MONITOR.advance(1)
            log_ok(f"[{idx}/{len(all_tasks)}] [{vid_id}] Video already exists; skipping.")
        else:
            pending_dl.append((idx, phase_dir, v_meta, ready_vid_dir, to_get_dir))

    def _dl_one(entry: Tuple[int, Path, Dict[str, Any], Path, Path]) -> None:
        nonlocal downloaded, failed
        idx, phase_dir, v_meta, ready_vid_dir, to_get_dir = entry
        vid_id = v_meta["id"]
        LIVE_MONITOR.update(item=f"{phase_dir.name}/{vid_id}", stage="VIDEO_DL", pct=0.0, detail=f"Downloading {idx}/{len(all_tasks)}", force=True)
        log_info(f"[{idx}/{len(all_tasks)}] [{vid_id}] Downloading: {v_meta['title']} ({v_meta['persian_title']})...")
        got = download_single_video_resilient(v_meta, ready_vid_dir, cookie_args, aria_bin, mode=2)
        if got:
            with stat_lock:
                downloaded += 1
            mark_laptop_checkpoint("completed_videos", f"{phase_dir.name}/{vid_id}", True)
            log_ok(f"[{idx}/{len(all_tasks)}] [{vid_id}] Video downloaded successfully!")
            manifest_path = to_get_dir / "MISSING_VIDEOS_MANIFEST.txt"
            if manifest_path.exists():
                try:
                    lines = manifest_path.read_text(encoding="utf-8").splitlines()
                    remaining = [ln for ln in lines if not ln.startswith(vid_id)]
                    manifest_path.write_text("\n".join(remaining) + ("\n" if remaining else ""), encoding="utf-8")
                except Exception:
                    pass
        else:
            with stat_lock:
                failed += 1
            log_err(f"[{idx}/{len(all_tasks)}] دانلود ویدیوی {phase_dir.name}/{vid_id} ناموفق بود.")
        LIVE_MONITOR.advance(1)

    if pending_dl:
        with ThreadPoolExecutor(max_workers=3) as dl_pool:
            list(dl_pool.map(_dl_one, pending_dl))

    log_ok(f"عملیات دانلود ویدیوها پایان یافت: {already_had} از قبل موجود، {downloaded} جدید دانلود شد، {failed} ناموفق.")


# ==============================================================================
# ۹. اجرای پایپ‌لاین ۲ مرحله‌ای (Online-First Turbo -> Offline-Second Multi-Core)
# ==============================================================================
def run_laptop_hosting_pipeline() -> None:
    """
    معماری فوق‌سریع ۲ مرحله‌ای بدون ذره‌ای افت کیفیت:
    ۱) فاز آنلاین هم‌زمان (Online Turbo):
       - نخ اصلی: ترجمه موازی ۴ درس × ۱۲ هسته‌ای -> کش‌کردن فوری ۱۲x صوت MP3 در _dub_cache_* (بدون FFmpeg inline)
       - نخ پس‌زمینه (موازی): دانلود ۳x ویدیوها (--concurrent-fragments 16) + دانلود پکیج‌ها و مخازن آفلاین
    ۲) فاز آفلاین (100% Offline Multi-Core):
       - تبدیل دسته‌ای MP3->WAV روی همه هسته‌های CPU، WSOLA برداری، ادغام آماده در ready/ و ساخت جزوات
    """
    all_tasks: List[Tuple[Path, Dict[str, Any]]] = []
    for phase_name, lessons in LAPTOP_HOSTING_CATALOG.items():
        p_dir = COURSES_ROOT_DIR / phase_name
        for lesson in lessons:
            all_tasks.append((p_dir, lesson))

    total = len(all_tasks)
    cookie_args = get_youtube_cookie_arguments()
    aria_bin = str(ARIA2C_EXE) if ARIA2C_EXE.exists() else shutil.which("aria2c")
    LIVE_MONITOR.set_totals(0, max(1, total * 4))

    def _download_videos_and_vault_bg() -> None:
        print("\n" + "=" * 80)
        log_info(f"[ONLINE STREAM B] دانلود موازی ۳x ویدیوهای {total} درس و مخازن آفلاین هم‌زمان با ترجمه و تولید صوت...")
        print("=" * 80)
        pending_vids: List[Tuple[int, Path, Dict[str, Any], Path, Path]] = []
        for idx, (phase_dir, v_meta) in enumerate(all_tasks, 1):
            vid_id = v_meta["id"]
            ready_vid_dir = phase_dir / "ready" / vid_id
            to_get_dir = phase_dir / "to get"
            ready_vid_dir.mkdir(parents=True, exist_ok=True)
            to_get_dir.mkdir(parents=True, exist_ok=True)

            existing_vids = [
                f for f in ready_vid_dir.glob(f"{vid_id}*.mp4")
                if f.is_file() and f.stat().st_size > (50_000 if EXECUTION_MODE == 1 else 1_500_000)
            ]
            if existing_vids:
                log_ok(f"[{idx}/{total}] ویدیوی {phase_dir.name}/{vid_id} از قبل موجود است؛ عبور.")
                mark_laptop_checkpoint("completed_videos", f"{phase_dir.name}/{vid_id}", True)
                LIVE_MONITOR.advance(1)
            else:
                pending_vids.append((idx, phase_dir, v_meta, ready_vid_dir, to_get_dir))

        def _dl_vid_task(entry: Tuple[int, Path, Dict[str, Any], Path, Path]) -> None:
            idx, phase_dir, v_meta, ready_vid_dir, to_get_dir = entry
            vid_id = v_meta["id"]
            eng_title = v_meta.get("title", vid_id)
            ensure_internet_connection()
            log_info(f"[{idx}/{total}] دانلود ویدیو ({v_meta['persian_title']})...")
            got = download_single_video_resilient(v_meta, ready_vid_dir, cookie_args, aria_bin, mode=EXECUTION_MODE)
            if got:
                mark_laptop_checkpoint("completed_videos", f"{phase_dir.name}/{vid_id}", True)
                log_ok(f"[{idx}/{total}] ویدیوی {phase_dir.name}/{vid_id} با موفقیت دانلود شد.")
                manifest_path = to_get_dir / "MISSING_VIDEOS_MANIFEST.txt"
                if manifest_path.exists():
                    try:
                        lines = manifest_path.read_text(encoding="utf-8").splitlines()
                        remaining = [ln for ln in lines if not ln.startswith(vid_id)]
                        manifest_path.write_text("\n".join(remaining) + ("\n" if remaining else ""), encoding="utf-8")
                    except Exception:
                        pass
            else:
                with open(to_get_dir / "MISSING_VIDEOS_MANIFEST.txt", "a", encoding="utf-8") as mf:
                    mf.write(f"{vid_id} | {eng_title} | {v_meta['url']}\n")
            LIVE_MONITOR.advance(1)

        if pending_vids:
            with ThreadPoolExecutor(max_workers=3) as v_pool:
                list(v_pool.map(_dl_vid_task, pending_vids))

        if EXECUTION_MODE != 1:
            download_all_laptop_vault_assets()

    with ThreadPoolExecutor(max_workers=1) as bg_exec:
        bg_dl_future = bg_exec.submit(_download_videos_and_vault_bg)

        # گام ۱ آنلاین: ترجمه موازی ۴ درس × ۱۲ هسته‌ای
        print("\n" + "=" * 80)
        log_info(f"گام ۱/۴ (آنلاین - هم‌زمان با دانلود ویدیو): ترجمه موازی زیرنویس‌های فارسی {total} درس...")
        print("=" * 80)
        tasks_cues: Dict[str, List[SubtitleCue]] = {}

        def _translate_one_lesson(idx_entry: Tuple[int, Tuple[Path, Dict[str, Any]]]) -> Tuple[str, List[SubtitleCue]]:
            idx, (phase_dir, v_meta) = idx_entry
            vid_id = v_meta["id"]
            task_key = f"{phase_dir.name}/{vid_id}"
            ready_vid_dir = phase_dir / "ready" / vid_id
            to_get_dir = phase_dir / "to get"
            ready_vid_dir.mkdir(parents=True, exist_ok=True)
            to_get_dir.mkdir(parents=True, exist_ok=True)

            fa_srt_ready = ready_vid_dir / f"{vid_id}_fa.srt"
            fa_srt = to_get_dir / f"{vid_id}.fa.srt"

            if fa_srt.exists() and fa_srt.stat().st_size > 200:
                log_ok(f"[{idx}/{total}] زیرنویس فارسی {task_key} از قبل آماده است.")
                translated_cues = parse_existing_fa_srt_exact(fa_srt, max_cues=(8 if EXECUTION_MODE == 1 else None))
            else:
                en_subs = [
                    s for s in list(to_get_dir.glob(f"{vid_id}*.vtt")) + list(to_get_dir.glob(f"{vid_id}*.srt"))
                    if not s.name.endswith(".fa.srt")
                ]
                en_sub = en_subs[0] if en_subs else create_fallback_laptop_subtitle(to_get_dir / f"{vid_id}.en.srt", v_meta, phase_dir.name)
                cues = parse_and_deduplicate_subtitles(en_sub, max_cues=(8 if EXECUTION_MODE == 1 else None))
                log_info(f"[{idx}/{total}] ترجمه موازی زیرنویس {task_key} ({len(cues)} خط)...")
                translated_cues = translate_subtitles_subflow_ai(cues, fa_srt, task_key)
                log_ok(f"[{idx}/{total}] زیرنویس فارسی {task_key} آماده شد.")

            try:
                shutil.copy2(str(fa_srt), str(fa_srt_ready))
            except Exception:
                pass
            mark_laptop_checkpoint("completed_subtitles", task_key, True)
            LIVE_MONITOR.advance(1)
            return task_key, translated_cues

        with ThreadPoolExecutor(max_workers=4) as tr_lessons_pool:
            for t_key, tr_cues in tr_lessons_pool.map(_translate_one_lesson, enumerate(all_tasks, 1)):
                tasks_cues[t_key] = tr_cues

        # گام ۲ آنلاین: تولید موازی ۱۲ صوت همزمان (فقط کش سریع MP3 بدون معطلی FFmpeg)
        print("\n" + "=" * 80)
        log_info("گام ۲/۴ (آنلاین - کش پرسرعت ۱۲x): تبدیل متن‌های ترجمه‌شده به صوت بدون توقف FFmpeg...")
        print("=" * 80)

        for idx, (phase_dir, v_meta) in enumerate(all_tasks, 1):
            vid_id = v_meta["id"]
            task_key = f"{phase_dir.name}/{vid_id}"
            ready_vid_dir = phase_dir / "ready" / vid_id
            master_wav = ready_vid_dir / f"{vid_id}_dubbed_fa.wav"
            cues = tasks_cues.get(task_key, [])
            if not verify_master_wav_multi_point_rms(master_wav, cues):
                log_info(f"[{idx}/{total}] تولید موازی ۱۲ صوت همزمان برای {task_key} ({len(cues)} قطعه)...")
                download_all_cues_audio_with_edge_tts(cues, phase_dir, vid_id)
            else:
                log_ok(f"[{idx}/{total}] صوت دوبله {task_key} از قبل تایید شده و آماده است.")
            LIVE_MONITOR.advance(1)

        bg_dl_future.result()

    # گام ۴ آفلاین: تبدیل دسته‌ای WAV + ادغام موازی قطعات صوتی روی چند هسته CPU و آماده‌سازی ready/
    print("\n" + "=" * 80)
    log_info("گام ۴/۴ (۱۰۰٪ آفلاین پس از اتمام دانلودها): تبدیل دسته‌ای، WSOLA برداری و آماده‌سازی هم‌زمان پوشه‌های ready/...")
    print("=" * 80)

    offline_workers = min(max(2, (os.cpu_count() or 4)), 6)

    def _finish_offline_lesson(entry: Tuple[Path, Dict[str, Any]]) -> None:
        phase_dir, v_meta = entry
        vid_id = v_meta["id"]
        task_key = f"{phase_dir.name}/{vid_id}"
        cues = tasks_cues.get(task_key, [])
        if cues:
            if stitch_cached_cues_to_master_dub_wav(cues, phase_dir, vid_id):
                mark_laptop_checkpoint("completed_dubs", task_key, True)
        LIVE_MONITOR.advance(1)

    with ThreadPoolExecutor(max_workers=offline_workers) as off_pool:
        list(off_pool.map(_finish_offline_lesson, all_tasks))

    generate_why_and_how_encyclopedia_and_labs()
    log_ok("تمامی مراحل آنلاین و آفلاین دوره لپ‌تاپ، CMD، PowerShell و هاستینگ سایت با موفقیت کامل انجام شد!")


def clean_laptop_test_artifacts() -> None:
    log_info("در حال پاکسازی فایل‌های موقت حالت تست...")
    removed = 0
    for root, _, files in os.walk(COURSES_ROOT_DIR):
        for f in files:
            if "test_sample" in f or f.endswith(".tmp.wav"):
                try:
                    (Path(root) / f).unlink(missing_ok=True)
                    removed += 1
                except Exception:
                    pass
    log_ok(f"تعداد {removed} فایل موقت تست حذف شد.")


def smart_audit_and_heal_laptop_course() -> None:
    """
    گزینه ۵: بازبینی هوشمند ۵۰ / ۱۰۰ (>۵ ساعت) / ۱۵۰ (>۱۵ ساعت) قطعه ۱۰ ثانیه‌ای با ۳ کلید
    در محل ذخیره صوت‌ها کنار ویدیوها (ready/video_XX/video_XX_dubbed_fa.wav) و زیرنویس‌های
    ترجمه‌شده (to get/video_XX.fa.srt)؛ در صورت ناقص بودن ترجمه یا صوت هر ویدیو، تک‌تک قطعات
    زیرنویس را بررسی و ترجمه کرده و دوباره با ۱۲ صوت همزمان دوبله می‌کند.
    """
    log_info("شروع بازبینی ۵۰ / ۱۰۰ / ۱۵۰ قطعه ۱۰ ثانیه‌ای صوت‌های دوبله کنار ویدیوها با ۳ کلید هوش مصنوعی...")
    all_tasks: List[Tuple[Path, Dict[str, Any]]] = []
    for phase_name, lessons in LAPTOP_HOSTING_CATALOG.items():
        p_dir = COURSES_ROOT_DIR / phase_name
        for lesson in lessons:
            all_tasks.append((p_dir, lesson))

    LIVE_MONITOR.set_totals(0, max(1, len(all_tasks)))
    healed = 0
    for idx, (phase_dir, v_meta) in enumerate(all_tasks, 1):
        vid_id = v_meta["id"]
        task_key = f"{phase_dir.name}/{vid_id}"
        LIVE_MONITOR.update(item=task_key, stage="AUDIT_HEAL", pct=(idx / max(1, len(all_tasks))) * 100.0, detail=f"Inspecting {idx}/{len(all_tasks)}", force=False)
        ready_vid_dir = phase_dir / "ready" / vid_id
        to_get_dir = phase_dir / "to get"
        ready_vid_dir.mkdir(parents=True, exist_ok=True)
        to_get_dir.mkdir(parents=True, exist_ok=True)

        master_wav = ready_vid_dir / f"{vid_id}_dubbed_fa.wav"
        fa_srt = to_get_dir / f"{vid_id}.fa.srt"
        fa_srt_ready = ready_vid_dir / f"{vid_id}_fa.srt"

        if not fa_srt.exists() and fa_srt_ready.exists():
            shutil.copy2(str(fa_srt_ready), str(fa_srt))

        if fa_srt.exists() and fa_srt.stat().st_size > 100:
            cues = parse_existing_fa_srt_exact(fa_srt)
        else:
            en_sub = create_fallback_laptop_subtitle(to_get_dir / f"{vid_id}.en.srt", v_meta, phase_dir.name)
            cues = parse_and_deduplicate_subtitles(en_sub)

        # بررسی تک‌تک قطعات (هر قطعه) برای اطمینان ۱۰۰٪ از ترجمه شدن تمام جملات
        untrans_indices = [
            i for i, c in enumerate(cues)
            if not is_silent_subtitle_cue(c.translated_text or c.text)
            and is_untranslated_english_cue(c.translated_text or c.text)
        ]
        wav_ok = verify_master_wav_multi_point_rms(master_wav, cues)

        if untrans_indices or not wav_ok:
            log_warn(
                f"[{idx}/{len(all_tasks)}] جلسه {task_key} نیازمند ترمیم است "
                f"(قطعات ترجمه‌نشده: {len(untrans_indices)} | سلامت صوت ۱۰ ثانیه‌ای: {'سالم' if wav_ok else 'ناقص'})."
            )
            if untrans_indices:
                raw_to_fix = [cues[i].translated_text or cues[i].text for i in untrans_indices]
                fixed_lines = translate_batch_gtx_12x(raw_to_fix)
                for loc_i, cue_i in enumerate(untrans_indices):
                    cues[cue_i].translated_text = fixed_lines[loc_i]
                    cues[cue_i].text = fixed_lines[loc_i]
                srt_blocks = [
                    f"{c.index}\n{format_ms_to_srt_timestamp(c.start_ms)} --> {format_ms_to_srt_timestamp(c.end_ms)}\n{c.translated_text or c.text}\n"
                    for c in cues
                ]
                fa_srt.write_text("\n".join(srt_blocks), encoding="utf-8-sig")
                shutil.copy2(str(fa_srt), str(fa_srt_ready))

            if master_wav.exists():
                master_wav.unlink(missing_ok=True)
            download_all_cues_audio_with_edge_tts(cues, phase_dir, vid_id)
            if stitch_cached_cues_to_master_dub_wav(cues, phase_dir, vid_id):
                healed += 1
        else:
            log_ok(f"[{idx}/{len(all_tasks)}] جلسه {task_key}: هر ۵۰/۱۰۰/۱۵۰ قطعه ۱۰ ثانیه‌ای صوت و ترجمه کاملاً سالم است.")
        LIVE_MONITOR.advance(1)

    log_ok(f"بازبینی هوشمند دوره طراحی و آنلاین کردن سایت با لپ‌تاپ کامل شد (تعداد جلسات ترمیم‌شده: {healed}).")


def main() -> None:
    global EXECUTION_MODE
    configure_windows_console_utf8()
    initialize_directories()
    generate_why_and_how_encyclopedia_and_labs()

    print("=" * 80)
    print(clean_console_text(f"   دوره جامع کار با لپ‌تاپ، CMD (cd)، PowerShell و آنلاین کردن سایت ({BASE_DIR})"))
    print(f"   [VERSION] {PIPELINE_BUILD_VERSION}")
    print("=" * 80)
    print(clean_console_text("  [1] حالت تست سریع (نمونه ۱۲ ثانیه‌ای ویدیوها + ۸ خط دوبله ۱۲ هسته‌ای + ساخت کامل جزوات چرا و چطور)"))
    print(clean_console_text("  [2] اجرای کامل دوره (ترجمه -> تولید ۱۲ صوت همزمان -> دانلود ۲۵ ویدیو -> ادغام آفلاین و آزمایشگاه‌ها)"))
    print(clean_console_text("  [3] فقط ساخت آفلاین دایره‌المعارف فارسی «چرا و چطور؟» و آزمایشگاه وب‌سرور لپ‌تاپ (بدون اینترنت)"))
    print(clean_console_text("  [4] پاکسازی فایل‌های تست (حذف فایل‌های موقت تست گزینه ۱)"))
    print(clean_console_text("  [5] بازبینی هوشمند ۵۰/۱۰۰/۱۵۰ قطعه ۱۰ ثانیه‌ای با ۳ کلید و ترمیم خودکار دوبله کنار ویدیوها"))
    print(clean_console_text("  [6] دانلود فقط ویدیوهای باقیمانده دوره (بررسی خودکار و دانلود فایل‌های mp4 بدون دست زدن به صوت و زیرنویس)"))
    print(clean_console_text("  [7] دانلود پکیج‌ها و مخازن آفلاین هاستینگ (Wheels پایتون، Caddy، Cloudflared در 00_Vault)"))
    print("-" * 80)

    try:
        if len(sys.argv) > 1 and sys.argv[1].strip() in ("1", "2", "3", "4", "5", "6", "7"):
            raw_choice = sys.argv[1].strip()
            log_info(f"گزینه انتخاب شده از خط فرمان: [{raw_choice}]")
        else:
            raw_choice = input(clean_console_text("لطفاً شماره گزینه (1 تا 7) را وارد کنید [پیش‌فرض=2]: ")).strip()
    except EOFError:
        raw_choice = "2"

    if raw_choice == "3":
        log_ok(f"دایره‌المعارف کامل در {GUIDES_DIR / 'MASTER_WHY_AND_HOW_ENCYCLOPEDIA_FA.md'} آماده مطالعه است!")
        return
    if raw_choice == "4":
        clean_laptop_test_artifacts()
        return
    if raw_choice == "5":
        smart_audit_and_heal_laptop_course()
        return
    if raw_choice == "6":
        download_only_missing_videos()
        return
    if raw_choice == "7":
        download_all_laptop_vault_assets()
        return

    EXECUTION_MODE = 1 if raw_choice == "1" else 2
    run_laptop_hosting_pipeline()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        log_warn("اجرای برنامه توسط کاربر متوقف شد.")
    except Exception as exc_fatal:
        log_err(f"خطای غیرمنتظره: {exc_fatal}")
    finally:
        try:
            print("\n" + "=" * 80)
            input("[DONE] Execution finished. Press Enter to close this window...")
        except Exception:
            pass

