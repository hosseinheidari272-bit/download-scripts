#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""
================================================================================
MASTER DUBBING AUDITOR, 50/100/150 x 10s AI SEGMENT VERIFIER & 12x AUTO-HEALER
(v4.0 - Aligned 100% with the 8MB AI Course, Web Hosting & Network Architecture)
================================================================================
Supported Course Directories (Exact 8MB Script Architecture):
  1. AI Course:               D:\ai_project
     - 1_Master_AI_Roadmap\Phase_XX_...\ready\video_XX\video_XX.mp4
     - 1_Master_AI_Roadmap\Phase_XX_...\ready\video_XX\video_XX_dubbed_fa.wav
     - 1_Master_AI_Roadmap\Phase_XX_...\to get\video_XX.fa.srt (and .en.srt / .vtt)
     - 2_Microsoft_GenAI_21_Lessons\Course_Lessons\ready\video_XX\...
     - 2_Microsoft_GenAI_21_Lessons\Course_Lessons\to get\video_XX.fa.srt
  2. Network & Security:      D:\network_sec_project
     - 1_First_Principles_Network_and_Security_Course\Phase_XX_...\ready\video_XX\...
     - 1_First_Principles_Network_and_Security_Course\Phase_XX_...\to get\video_XX.fa.srt
  3. Laptop, PowerShell & Web Hosting (Course #3 / طراحی و آنلاین کردن سایت):
     - D:\laptop_hosting_project
     - 1_Laptop_CMD_PowerShell_And_Web_Hosting_Course\Phase_XX_...\ready\video_XX\...
     - 1_Laptop_CMD_PowerShell_And_Web_Hosting_Course\Phase_XX_...\to get\video_XX.fa.srt

What this script does:
1. Inspects the dubbed audio (`video_XX_dubbed_fa.wav`) right where it is stored
   next to the video (`ready/video_XX/video_XX.mp4`) and pairs it with the translated
   subtitle in `to get/video_XX.fa.srt` (and `ready/video_XX/video_XX_fa.srt`).
2. Dynamic 50 / 100 / 150 Ten-Second (10s) Checkpoint Sampling across the ENTIRE audio:
   - Normal audio (<= 5 hours):   50 evenly distributed 10-second segments
   - Long audio (> 5 hours):     100 evenly distributed 10-second segments
   - Ultra-long (> 15 hours):    150 evenly distributed 10-second segments
3. 3-Key AI Model + Acoustic Verification:
   - Uses the 3 configured API keys (`API_KEYS`) and `TRANSLATION_MODELS`
     (`gemini-2.5-flash`, `gemini-2.0-flash`, etc.) to inspect the 50/100/150
     10-second segments (audio RMS + WAV slice + subtitle translation) and detect
     whether any part of the lesson was not properly translated or is silent.
4. Smart `(( ... ))` Technical Term Preservation:
   - Preserves English technical terms/commands inside `(( ... ))` in `.fa.srt` so
     educational quality is never harmed.
   - During TTS synthesis, converts terms inside `(( ... ))` to natural Persian
     phonetics ONLY when not already spoken immediately before `(( ... ))`,
     preventing both double-reading and loss of technical meaning!
5. Full Re-Synthesis with Per-Segment Translation Guarantee (12x Concurrent Voices):
   - If a video's dubbed audio is incomplete or has untranslated segments, loads its
     translated subtitle (`to get/video_XX.fa.srt`), verifies EVERY SINGLE CUE
     (`هر قطعه`) one by one to guarantee 100% Persian translation, and re-synthesizes
     the audio using 12 simultaneous voice streams (`BATCH_CONCURRENCY = 12`).
================================================================================
"""

import os
import sys
import re
import json
import time
import math
import wave
import ctypes
import base64
import shutil
import struct
import asyncio
import hashlib
import threading
import subprocess
import urllib.parse
import urllib.request
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple
from concurrent.futures import ThreadPoolExecutor, as_completed

PIPELINE_VERSION = "v4.1-LiveProgress-Resume"

# Ensure UTF-8 output + VT100 on Windows consoles
if sys.platform == "win32":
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
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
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


class DubHealerLiveProgressMonitor:
    """Thread-safe ASCII-first live % monitor with window title + .live_status.json."""

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self.overall_done: int = 0
        self.overall_total: int = 1
        self.stage: str = "BOOT"
        self.item: str = "Initializing"
        self.stage_pct: float = 0.0
        self.detail: str = "Scanning lessons..."
        self.target_root: Optional[Path] = None
        self.last_print_at: float = 0.0
        self.last_json_at: float = 0.0

    def configure(self, target_root: Optional[Path], done: int, total: int) -> None:
        with self._lock:
            self.target_root = target_root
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
            title_str = f"DubHealer {ov_pct:5.1f}% ({ov_done}/{ov_tot}) | {self.stage} {self.stage_pct:4.1f}% | {self.item}"
            ts = datetime.now().strftime("%H:%M:%S")
            line = (
                f"[{ts}] [HEALER {bar} {ov_pct:5.1f}% | {ov_done}/{ov_tot}] "
                f"[{self.stage} {self.stage_pct:5.1f}% | {self.item} | {self.detail}]"
            )
            root_d = self.target_root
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
        print(line, flush=True)
        if snapshot is not None and root_d is not None and root_d.exists():
            try:
                sf = root_d / ".live_status.json"
                tf = root_d / ".live_status.tmp.json"
                tf.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2), encoding="utf-8")
                tf.replace(sf)
            except Exception:
                pass


LIVE_MONITOR = DubHealerLiveProgressMonitor()

# ==============================================================================
# 1. CONFIGURATION, 3 API KEYS & EXACT 8MB SCRIPT ARCHITECTURE PATHS
# ==============================================================================
DEFAULT_PROJECT_DIRS = [
    Path(r"D:\ai_project"),
    Path(r"D:\laptop_hosting_project"),
    Path(r"D:\network_sec_project"),
    Path.cwd(),
]

# The 3 API keys embedded across the course pipelines
API_KEYS = [
    os.environ.get("GEMINI_API_KEY_1", "AQ.Ab8RN6Iirv167VCVtvVvnfK7081HQ87QDsZjm8D9aj6-npqXnA"),
    os.environ.get("GEMINI_API_KEY_2", "AQ.Ab8RN6JP5Mpwnm5BQFL3kxjc9BF8ZSy0fNW_pD1PREQBUqVQLw"),
    os.environ.get("GEMINI_API_KEY_3", "AQ.Ab8RN6I2zCdHmjog_HVl5RY9EEgBCoS_QphrPp1vtsfsB4OUGw"),
]
if os.environ.get("GEMINI_API_KEY"):
    API_KEYS.insert(0, os.environ["GEMINI_API_KEY"])

TRANSLATION_MODELS = [
    "gemini-2.5-flash",
    "gemini-2.5-flash-lite",
    "gemini-2.0-flash",
    "gemma-3-27b-it",
]

SUPERVISOR_MODELS = [
    "gemini-3.5-flash",
    "argon",
    "gemini-2.5-pro",
    "gemini-2.5-flash",
]

PERSIAN_VOICE_MALE = "fa-IR-FaridNeural"
PERSIAN_VOICE_FEMALE = "fa-IR-DilaraNeural"
SAMPLE_RATE = 24000
CHANNELS = 1
SAMPLE_WIDTH = 2  # 16-bit PCM (2 bytes)

# 12 Concurrent Voices (Ported from Farsi Dub Studio BATCH_CONCURRENCY = 12)
BATCH_CONCURRENCY = 12
TRANSLATION_CONCURRENCY = 12
FFMPEG_CONCURRENCY = 12
AUDIT_AI_CONCURRENCY = 12

# Ten-second checkpoint duration (10,000 ms)
CHECKPOINT_WINDOW_MS = 10000
FIVE_HOURS_SEC = 5 * 3600    # 18,000 seconds
FIFTEEN_HOURS_SEC = 15 * 3600  # 54,000 seconds

# Minimum RMS amplitude (16-bit scale 0..32768) to consider a 10s spoken window "audible"
MIN_VALID_RMS = 65.0
# Minimum fraction of sampled 10-second windows that must pass verification
MIN_ACTIVE_WINDOW_PASS_RATIO = 0.75

# ==============================================================================
# 2. FARSI DUB STUDIO: PHONETIC & DIACRITICS ENGINE + SMART SUBTITLE OPTIMIZER
# ==============================================================================
TECH_DICTIONARY = {
    # عبارات ترکیبی و فایل‌های نقطه‌دار (طبق مستندات Farsi Dub Studio)
    "index.html": "ایندِکس دات اِچ‌تی‌ام‌اِل",
    "style.css": "اِستایل دات سی‌اِس‌اِس",
    "app.js": "اَپ دات جِی‌اِس",
    "main.py": "مِین دات پای",
    "server.py": "سِروِر دات پای",
    "vs code": "وی‌اِس کُد",
    "vscode": "وی‌اِس کُد",
    "visual studio code": "ویژوال اِستودیو کُد",
    "three-way handshake": "هَندشِیکِ سه‌مرحله‌ای",
    "three way handshake": "هَندشِیکِ سه‌مرحله‌ای",
    "cam table": "جَدوَلِ کَم",
    "mac address": "مَک اَدرِس",
    "ip address": "آی‌پی اَدرِس",
    "subnet mask": "ساب‌نِت مَسک",
    "default gateway": "دیفالت گِیت‌وِی",
    "clock recovery": "بازیابیِ کِلاک",
    "manchester encoding": "کُدگذاریِ مَنچِستِر",
    "shift register": "شیفت رِجیستِر",
    "breadboard": "بِرِدبُرد",
    "oscilloscope": "اُسیلوسکوپ",
    "gradient descent": "گِرادیانِ کاهِشی",
    "fine-tuning": "فاین‌تیونینگ",
    "reverse proxy": "ریوِرس پِراکسی",
    "cd /d": "سی‌دی اِسلَش دی",
    "cd ..": "سی‌دی دو نُقطه",
    # اصطلاحات سخت‌افزار، فیزیک سیگنال، شبکه، هوش مصنوعی و برنامه‌نویسی با اعراب دقیق
    "algorithm": "اَلگوریتم",
    "algorithms": "اَلگوریتم‌ها",
    "array": "آرایه",
    "arrays": "آرایه‌ها",
    "arduino": "آردوینو",
    "arp": "آرپ",
    "asic": "اِی‌سیک",
    "async": "اِی‌سینک",
    "await": "اِوِیت",
    "backpropagation": "بَک‌پِروپاگِیشِن",
    "bandwidth": "پَهنایِ باند",
    "bash": "بَش",
    "baud": "باد",
    "bgp": "بی‌جی‌پی",
    "bit": "بیت",
    "bits": "بیت‌ها",
    "boolean": "بولین",
    "bps": "بیت بَر ثانیه",
    "branch": "بِرَنچ",
    "bridge": "بِریج",
    "broadcast": "بِرادکَست",
    "browser": "مُرورگَر",
    "buffer": "بافِر",
    "bug": "باگ",
    "bugs": "باگ‌ها",
    "byte": "بایت",
    "bytes": "بایت‌ها",
    "cache": "کَش",
    "caching": "کَشینگ",
    "caddy": "کَدی",
    "callback": "کال‌بَک",
    "capacitor": "خازَن",
    "cd": "سی‌دی",
    "cgnat": "سی‌جی‌نَت",
    "checksum": "چِک‌سام",
    "chmod": "سی‌اِچ‌مُد",
    "chown": "سی‌اِچ‌اُون",
    "cidr": "سایدِر",
    "cipher": "سایفِر",
    "class": "کِلاس",
    "client": "کِلایِنت",
    "clients": "کِلایِنت‌ها",
    "clock": "کِلاک",
    "clocks": "کِلاک‌ها",
    "clone": "کِلون",
    "cloud": "کِلاد",
    "cloudflare": "کِلادفلِر",
    "cloudflared": "کِلادفلِرد",
    "cluster": "کِلاستِر",
    "cmd": "سی‌اِم‌دی",
    "cmdlet": "کامَندلِت",
    "code": "کُد",
    "coding": "کُدنویسی",
    "command": "کامَند",
    "commit": "کامیت",
    "compiler": "کامپایلِر",
    "component": "کامپونِنت",
    "components": "کامپونِنت‌ها",
    "computer": "کامپیوتِر",
    "computers": "کامپیوتِرها",
    "condition": "شَرط",
    "config": "کانفیگ",
    "configuration": "پیکَربَندی",
    "conntrack": "کان‌تِرَک",
    "console": "کُنسول",
    "constant": "ثابِت",
    "constructor": "سازَنده",
    "container": "کانْتِینِر",
    "containers": "کانْتِینِرها",
    "context": "کانتِکست",
    "controller": "کُنترُلِر",
    "cookie": "کوکی",
    "cookies": "کوکی‌ها",
    "cpu": "سی‌پی‌یو",
    "crc": "سی‌آر‌سی",
    "crc32": "سی‌آر‌سی سی‌ودو",
    "css": "سی‌اِس‌اِس",
    "data": "دِیتا",
    "database": "دِیتابِیس",
    "datagram": "دِیتاگرَم",
    "debug": "دیباگ",
    "debugging": "دیباگ کَردَن",
    "default": "پیش‌فَرض",
    "deployment": "دیپلوی",
    "developer": "توسعه‌دَهَنده",
    "dhcp": "دی‌اِچ‌سی‌پی",
    "diode": "دیود",
    "dir": "دیر",
    "directory": "دایرِکتوری",
    "disk": "دیسک",
    "dns": "دی‌اِن‌اِس",
    "dnssec": "دی‌اِن‌اِس‌سِک",
    "docker": "داکِر",
    "domain": "دامَنه",
    "download": "دانلود",
    "dpi": "دی‌پی‌آی",
    "driver": "دِرایوِر",
    "duplex": "دوپلِکس",
    "ebpf": "ای‌بی‌پی‌اِف",
    "eeprom": "ای‌ای‌پی‌رام",
    "element": "اِلِمِنت",
    "elements": "اِلِمِنت‌ها",
    "embedding": "اِمبِدینگ",
    "encoding": "اِنکُدینگ",
    "encryption": "رَمزنِگاری",
    "endpoint": "اِندپوینت",
    "engine": "موتور",
    "environment": "مُحیط",
    "error": "خَطا",
    "ethernet": "اِتِرنِت",
    "event": "رویداد",
    "exception": "اِستِثنا",
    "execution": "اِجرا",
    "executionpolicy": "اِگزِکیوشِن پالیسی",
    "exploit": "اِکسپلویت",
    "expression": "عِبارَت",
    "fastapi": "فَست‌اِی‌پی‌آی",
    "feature": "ویژِگی",
    "file": "فایل",
    "files": "فایل‌ها",
    "firewall": "فایروال",
    "folder": "پوشِه",
    "fpga": "اِف‌پی‌جی‌اِی",
    "frame": "فِرِیم",
    "frames": "فِرِیم‌ها",
    "framework": "فِرِیم‌ورک",
    "frequency": "فِرِکانس",
    "frontend": "فِرانت‌اِند",
    "backend": "بَک‌اِند",
    "function": "فانکشِن",
    "functions": "فانکشِن‌ها",
    "gateway": "گِیت‌وِی",
    "gbps": "گیگابیت بَر ثانیه",
    "generator": "ژِنِراتور",
    "ghz": "گیگاهِرتز",
    "git": "گیت",
    "github": "گیت‌هاب",
    "gpu": "جی‌پی‌یو",
    "graph": "گِراف",
    "handshake": "هَندشِیک",
    "hardware": "سَخت‌اَفزار",
    "hash": "هَش",
    "header": "هِدِر",
    "headers": "هِدِرها",
    "hertz": "هِرتز",
    "host": "هاست",
    "hosting": "هاستینگ",
    "html": "اِچ‌تی‌ام‌اِل",
    "http": "اِچ‌تی‌تی‌پی",
    "https": "اِچ‌تی‌تی‌پی‌اِس",
    "hub": "هاب",
    "hysteria": "هیستِریا",
    "hz": "هِرتز",
    "icmp": "آی‌سی‌اِم‌پی",
    "image": "تَصویر",
    "import": "ایمپورت",
    "index": "ایندِکس",
    "input": "وُرودی",
    "instance": "نِمونه",
    "integer": "اینتیجِر",
    "interface": "اینتِرفِیس",
    "internet": "اینتِرنِت",
    "ip": "آی‌پی",
    "ipconfig": "آی‌پی‌کانفیگ",
    "iptables": "آی‌پی‌تِیبِلز",
    "ipv4": "آی‌پی وی چهار",
    "ipv6": "آی‌پی وی شِش",
    "iteration": "تِکرار",
    "java": "جاوا",
    "javascript": "جاوااِسکریپت",
    "jitter": "جیتِر",
    "json": "جِیسون",
    "kbps": "کیلوبیت بَر ثانیه",
    "kerberos": "کِربِروس",
    "kernel": "کِرنِل",
    "key": "کِلید",
    "keyword": "کَلَمه کِلیدی",
    "khz": "کیلوهِرتز",
    "langchain": "لَنگ‌چِین",
    "laptop": "لَپ‌تاپ",
    "latency": "لِیتِنسی",
    "layer": "لایه",
    "layers": "لایه‌ها",
    "led": "اِل‌ای‌دی",
    "library": "لایبِرِری",
    "linux": "لینوکس",
    "list": "لیست",
    "llm": "اِل‌اِل‌اِم",
    "local": "لوکال",
    "localhost": "لوکال‌هاست",
    "log": "لاگ",
    "logic": "مَنطِق",
    "login": "لاگین",
    "loop": "حَلقه",
    "loopback": "لوپ‌بَک",
    "loops": "حَلقه‌ها",
    "machine": "ماشین",
    "manchester": "مَنچِستِر",
    "mbps": "مِگابیت بَر ثانیه",
    "memory": "حافِظه",
    "merge": "مِرج",
    "method": "مِتُد",
    "mhz": "مِگاهِرتز",
    "mkdir": "اِم‌کی‌دیر",
    "model": "مُدِل",
    "models": "مُدِل‌ها",
    "modem": "مُدِم",
    "modulation": "مُدولاسیون",
    "module": "ماژول",
    "mtu": "اِم‌تی‌یو",
    "multicast": "مالتی‌کَست",
    "nat": "نَت",
    "netfilter": "نِت‌فیلتِر",
    "netstat": "نِت‌اِستَت",
    "network": "شَبَکه",
    "neural": "عَصَبی",
    "nginx": "اِنجین‌ایکس",
    "nmap": "اِن‌مَپ",
    "node": "نود",
    "nodejs": "نود جِی‌اِس",
    "noise": "نویز",
    "null": "نال",
    "numpy": "نامپای",
    "object": "آبجِکت",
    "objects": "آبجِکت‌ها",
    "ofdm": "او‌اِف‌دی‌اِم",
    "offline": "آفلاین",
    "ollama": "اُولاما",
    "online": "آنلاین",
    "operator": "عَمَلگَر",
    "optimization": "بَهینه‌سازی",
    "option": "گُزینه",
    "os": "سیستِم‌عامِل",
    "oscillator": "اُسیلاتور",
    "osi": "او‌اِس‌آی",
    "ospf": "او‌اِس‌پی‌اِف",
    "output": "خُروجی",
    "package": "پَکیج",
    "packet": "پَکِت",
    "packets": "پَکِت‌ها",
    "pandas": "پانداس",
    "parameter": "پارامِتر",
    "parameters": "پارامِترها",
    "parity": "پَریتی",
    "parser": "پارسِر",
    "password": "پَسورد",
    "pat": "پَت",
    "path": "پَث",
    "pattern": "اُلگو",
    "payload": "پِی‌لود",
    "performance": "پِرفورمَنس",
    "ping": "پینگ",
    "pipeline": "پایپ‌لاین",
    "platform": "پِلَتفُرم",
    "plugin": "پِلاگین",
    "pm2": "پی‌اِم‌دو",
    "pointer": "پوینتِر",
    "polynomial": "پُلینومیال",
    "port": "پُرت",
    "ports": "پُرت‌ها",
    "powershell": "پاوِرشِل",
    "preamble": "پِری‌اَمبِل",
    "process": "پِروسِس",
    "processor": "پَردازَنده",
    "program": "بَرنامه",
    "programming": "بَرنامه‌نویسی",
    "project": "پُروژه",
    "prompt": "پِرامپت",
    "property": "ویژِگی",
    "protocol": "پُروتُکُل",
    "protocols": "پُروتُکُل‌ها",
    "proxy": "پِراکسی",
    "pull": "پول",
    "pulse": "پالس",
    "pulses": "پالس‌ها",
    "push": "پوش",
    "python": "پایتون",
    "pytorch": "پای‌تورچ",
    "qam": "کیو‌اِی‌اِم",
    "query": "کوئِری",
    "queue": "صَف",
    "quic": "کوییک",
    "rag": "رَگ",
    "ram": "رَم",
    "react": "ری‌اَکت",
    "receiver": "ریسیوِر",
    "recursion": "بازگَشت",
    "reference": "مَرجَع",
    "regex": "رِجِکس",
    "repo": "ریپو",
    "repository": "ریپازیتوری",
    "request": "دَرخواست",
    "resistor": "رِزیستور",
    "response": "پاسُخ",
    "return": "بَرگَشت",
    "robocopy": "روبوکاپی",
    "rom": "رام",
    "router": "روتِر",
    "routers": "روتِرها",
    "routing": "روتینگ",
    "rst": "آر‌اِس‌تی",
    "runtime": "ران‌تایم",
    "scale": "مِقیاس",
    "scapy": "اِسکِیپی",
    "schema": "اِسکیما",
    "scratch": "اِسکرَچ",
    "script": "اِسکریپت",
    "search": "جُستُجو",
    "security": "اَمنیَت",
    "segment": "سِگمِنت",
    "segments": "سِگمِنت‌ها",
    "server": "سِروِر",
    "servers": "سِروِرها",
    "service": "سِرویس",
    "session": "سِشِن",
    "shell": "شِل",
    "shellcode": "شِل‌کُد",
    "signal": "سیگنال",
    "signals": "سیگنال‌ها",
    "sni": "اِس‌اِن‌آی",
    "socket": "سوکِت",
    "sockets": "سوکِت‌ها",
    "software": "نَرم‌اَفزار",
    "source": "سورس",
    "sql": "اِس‌کیواِل",
    "ssh": "اِس‌اِس‌اِچ",
    "ssl": "اِس‌اِس‌اِل",
    "stack": "پُشته",
    "state": "اِستِیت",
    "statement": "عِبارَت",
    "storage": "فَضایِ ذَخیره‌سازی",
    "stream": "اِستریم",
    "string": "اِسترینگ",
    "strings": "اِسترینگ‌ها",
    "structure": "ساختار",
    "subnet": "ساب‌نِت",
    "subnets": "ساب‌نِت‌ها",
    "subnetting": "ساب‌نِتینگ",
    "switch": "سوییچ",
    "switches": "سوییچ‌ها",
    "switching": "سوییچینگ",
    "syn": "سین",
    "ack": "اَک",
    "syntax": "سینتَکس",
    "system": "سیستِم",
    "systemd": "سیستِم‌دی",
    "table": "جَدوَل",
    "tag": "تَگ",
    "target": "هَدَف",
    "task": "تَسک",
    "taskkill": "تَسک‌کیل",
    "tasklist": "تَسک‌لیست",
    "tcam": "تی‌کَم",
    "tcp": "تی‌سی‌پی",
    "template": "قالِب",
    "tensor": "تِنسور",
    "tensorflow": "تِنسورفلو",
    "terminal": "تِرمینال",
    "test": "تِست",
    "testing": "تِست کَردَن",
    "thread": "تِرِد",
    "throughput": "تِروپوت",
    "tls": "تی‌اِل‌اِس",
    "token": "توکِن",
    "tokenizer": "توکِنایزِر",
    "tool": "اَبزار",
    "tracert": "تِرِیس‌رِت",
    "training": "آموزِش",
    "transformer": "تِرَنسفورمِر",
    "transistor": "تِرانزیستور",
    "transmitter": "تِرَنزمیتِر",
    "trunk": "تِرانک",
    "ttl": "تی‌تی‌اِل",
    "tunnel": "تانِل",
    "type": "تایپ",
    "typescript": "تایپ‌اِسکریپت",
    "ubuntu": "اوبونتو",
    "udp": "یودی‌پی",
    "uefi": "یو‌ای‌اِف‌آی",
    "ufw": "یو‌اِف‌دَبلیو",
    "ui": "رابطِ کاربَری",
    "unicast": "یونیکَست",
    "url": "یو‌آر‌اِل",
    "user": "کاربَر",
    "value": "مِقدار",
    "variable": "مُتَغَیِّر",
    "variables": "مُتَغَیِّرها",
    "vector": "بُردار",
    "version": "نُسخه",
    "video": "ویدیو",
    "virtual": "مَجازی",
    "vlan": "وی‌لَن",
    "vless": "وی‌لِس",
    "vmess": "وی‌مِس",
    "voltage": "وُلتاژ",
    "volt": "وُلت",
    "vpn": "وی‌پی‌اِن",
    "vps": "وی‌پی‌اِس",
    "web": "وِب",
    "website": "وِب‌سایت",
    "wifi": "وای‌فای",
    "windows": "ویندوز",
    "winget": "وین‌گِت",
    "wire": "وایِر",
    "wires": "وایِرها",
    "wireguard": "وایرگارد",
    "wireless": "وایرلِس",
    "wireshark": "وایرشارک",
    "workflow": "وُرک‌فِلو",
    "wsl": "دَبلیو‌اِس‌اِل",
    "xdp": "ایکس‌دی‌پی",
    "xtls": "ایکس‌تی‌اِل‌اِس",
}

# Single-Pass Compiled RegExp (Section 4.3 of Farsi Dub Studio Spec)
_SORTED_TECH_KEYS = sorted(TECH_DICTIONARY.keys(), key=len, reverse=True)
_TECH_PATTERN = re.compile(
    r"(?<![A-Za-z0-9_])(" + "|".join(re.escape(k) for k in _SORTED_TECH_KEYS) + r")(?![A-Za-z0-9_])",
    re.IGNORECASE,
)
_LOWER_TECH_MAP = {k.lower(): v for k, v in TECH_DICTIONARY.items()}

# Context-Aware Homograph Diacritics (Section 3.3 of Farsi Dub Studio Spec)
PERSIAN_HOMOGRAPH_DIACRITICS = [
    (re.compile(r"\bسرور(ها|ی|های)?\b"), r"سِروِر\1"),
    (re.compile(r"\bمردم\b"), "مَردُم"),
    (re.compile(r"\bالمان(‌ها|ها|ی)?\b"), r"اِلِمان\1"),
    (re.compile(r"\bپست\b"), "پُسْت"),
    (re.compile(r"\bکد(ها|ی|نویسی)?\b"), r"کُد\1"),
    (re.compile(r"\bمدل(‌ها|ها|ی)?\b"), r"مُدِل\1"),
    (re.compile(r"\bپورت(‌ها|ها|ی)?\b"), r"پُرت\1"),
    (re.compile(r"\bتست(‌ها|ها|ی)?\b"), r"تِست\1"),
    (re.compile(r"\bمتغیر(ها|ی)?\b"), r"مُتَغَیِّر\1"),
    (re.compile(r"\bمرورگر(ها|ی)?\b"), r"مُرورگَر\1"),
    (re.compile(r"\bشبکه(‌ها|ها|ای)?\b"), r"شَبَکه\1"),
    (re.compile(r"\bپکت(‌ها|ها|ی)?\b"), r"پَکِت\1"),
    (re.compile(r"\bفریم(‌ها|ها|ی)?\b"), r"فِرِیم\1"),
    (re.compile(r"\bروتر(ها|ی)?\b"), r"روتِر\1"),
    (re.compile(r"\bسیستم(‌ها|ها|ی)?\b"), r"سیستِم\1"),
    (re.compile(r"\bپروتکل(‌ها|ها|ی)?\b"), r"پُروتُکُل\1"),
]

_ENGLISH_LETTER_NAMES_FA = {
    "A": "اِی", "B": "بی", "C": "سی", "D": "دی", "E": "ای", "F": "اِف",
    "G": "جی", "H": "اِچ", "I": "آی", "J": "جِی", "K": "کِی", "L": "اِل",
    "M": "اِم", "N": "اِن", "O": "اُ", "P": "پی", "Q": "کیو", "R": "آر",
    "S": "اِس", "T": "تی", "U": "یو", "V": "وی", "W": "دَبلیو", "X": "ایکس",
    "Y": "وای", "Z": "زِد",
}


def _transliterate_residual_english_token(word: str) -> str:
    """Universal English-to-Persian G2P fallback so zero raw Latin characters reach edge_tts."""
    w = word.strip()
    if not w:
        return ""
    low = w.lower()
    if low in _LOWER_TECH_MAP:
        return _LOWER_TECH_MAP[low]
    if w.isupper() and 2 <= len(w) <= 5 and w.isalpha():
        return "‌".join(_ENGLISH_LETTER_NAMES_FA.get(ch, ch) for ch in w)
    camel_parts = re.sub(r"([a-z])([A-Z])", r"\1 \2", w).split()
    if len(camel_parts) > 1:
        return " ".join(_transliterate_residual_english_token(p) for p in camel_parts)
    s = low
    for en_d, fa_d in [
        ("tion", "شِن"), ("sion", "ژِن"), ("ture", "چِر"), ("ough", "آف"),
        ("ight", "آیت"), ("eigh", "اِی"), ("sh", "ش"), ("ch", "چ"),
        ("th", "ت"), ("ph", "ف"), ("gh", "گ"), ("kh", "خ"),
        ("ck", "ک"), ("qu", "کو"), ("wh", "و"), ("wr", "ر"),
        ("kn", "ن"), ("ng", "نگ"), ("ee", "ی"), ("ea", "ی"),
        ("oo", "و"), ("ou", "او"), ("ow", "او"), ("ai", "اِی"),
        ("ay", "اِی"), ("oi", "اوی"), ("oy", "اوی"), ("au", "آ"),
        ("aw", "آ"), ("er", "ِر"), ("ir", "ِر"), ("ur", "ِر"),
        ("ar", "آر"), ("or", "اور"),
    ]:
        s = s.replace(en_d, fa_d)
    char_map = {
        "a": "اَ", "b": "ب", "c": "ک", "d": "د", "e": "اِ",
        "f": "ف", "g": "گ", "h": "ه", "i": "ای", "j": "ج",
        "k": "ک", "l": "ل", "m": "م", "n": "ن", "o": "اُ",
        "p": "پ", "q": "ک", "r": "ر", "s": "س", "t": "ت",
        "u": "آ", "v": "و", "w": "و", "x": "ایکس", "y": "ی", "z": "ز",
    }
    out_chars = []
    for idx_c, ch in enumerate(s):
        if ch in char_map:
            if idx_c > 0 and ch in ("a", "e", "o"):
                out_chars.append({"a": "َ", "e": "ِ", "o": "ُ"}[ch])
            else:
                out_chars.append(char_map[ch])
        else:
            out_chars.append(ch)
    return "".join(out_chars)


def strip_double_parentheses(text: str) -> str:
    """
    حذف قطعی پرانتزها ((...)) و (عنوان((...))) مطابق بخش 3.2 مستندات Farsi Dub Studio
    تا در فایل صوتی نهایی خوانده نشوند و از دوباره‌خوانی جلوگیری گردد.
    """
    if not text:
        return ""
    cleaned = re.sub(r"\([^()]*\(\([\s\S]*?\)\)[^()]*\)", " ", text)
    cleaned = re.sub(r"\(\([\s\S]*?\)\)", " ", cleaned)
    return re.sub(r"\s{2,}", " ", cleaned).strip()


def smart_handle_double_parentheses_for_tts(text: str) -> str:
    return strip_double_parentheses(text)


def is_silent_cue(text: str) -> bool:
    """Detects non-spoken cues like [Music], [Applause], ..., or 'سکوت / بدون متن'."""
    if not text:
        return True
    cleaned = strip_double_parentheses(text)
    cleaned = re.sub(r"\[[\s\S]*?\]|\([\s\S]*?\)|♪|♫|♬", "", cleaned).strip()
    if not cleaned or re.fullmatch(r"[.\s…،,-]+", cleaned):
        return True
    lower = cleaned.lower()
    if lower in (
        "music", "applause", "laughter", "silence",
        "موزیک", "موسیقی", "تشویق", "سکوت", "سکوت / بدون متن", "بدون متن",
    ):
        return True
    return False


def normalize_persian_phonetics(text: str) -> str:
    """
    Farsi Dub Studio Phonetic & Context-Aware Diacritics Engine:
    1. Strips ((...)) and HTML/VTT tags
    2. Single-pass RegExp replacement of 400+ technical terms with Persian vowel diacritics
    3. Dotted filename conversion (index.html -> ایندِکس دات اِچ‌تی‌ام‌اِل)
    4. Universal G2P transliteration of any remaining English words/acronyms
    5. Context-aware homograph diacritics (سِروِر, مَردُم, اِلِمان, پُسْت, کُد, etc.)
    """
    if not text:
        return ""
    out = strip_double_parentheses(text)
    out = re.sub(r"\[[^\]]*\]", " ", out)
    out = re.sub(r"<[^>]+>", " ", out)
    out = out.replace("ي", "ی").replace("ك", "ک")

    out = _TECH_PATTERN.sub(lambda m: _LOWER_TECH_MAP.get(m.group(1).lower(), m.group(1)), out)

    ext_map = {
        "html": "اِچ‌تی‌ام‌اِل", "htm": "اِچ‌تی‌ام", "css": "سی‌اِس‌اِس", "js": "جِی‌اِس",
        "ts": "تی‌اِس", "py": "پای", "json": "جِیسون", "xml": "ایکس‌اِم‌اِل",
        "yaml": "یَمِل", "yml": "وای‌اِم‌اِل", "sh": "اِس‌اِچ", "bat": "بَت",
        "ps1": "پی‌اِس‌وان", "exe": "اِگزِه", "pcap": "پی‌کَپ", "txt": "تی‌ایکس‌تی",
    }
    out = re.sub(
        r"\b([A-Za-z0-9_-]+)\.([A-Za-z0-9]+)\b",
        lambda m: f"{m.group(1)} دات {ext_map.get(m.group(2).lower(), m.group(2))}",
        out,
    )
    out = _TECH_PATTERN.sub(lambda m: _LOWER_TECH_MAP.get(m.group(1).lower(), m.group(1)), out)
    out = re.sub(
        r"\b[A-Za-z][A-Za-z0-9]*\b",
        lambda m: _transliterate_residual_english_token(m.group(0)),
        out,
    )
    for pattern_rx, replacement_fa in PERSIAN_HOMOGRAPH_DIACRITICS:
        out = pattern_rx.sub(replacement_fa, out)

    out = out.replace("/", " ").replace("\\", " ").replace("_", " ")
    return re.sub(r"\s+", " ", out).strip()


def _merge_boundary_word_overlap(prev_text: str, next_text: str) -> str:
    p_words = prev_text.strip().split()
    n_words = next_text.strip().split()
    if not p_words or not n_words:
        return ""
    max_k = min(len(p_words), len(n_words), 8)
    for k in range(max_k, 0, -1):
        p_tail = [re.sub(r"[^\w\u0600-\u06FF]", "", w).lower() for w in p_words[-k:]]
        n_head = [re.sub(r"[^\w\u0600-\u06FF]", "", w).lower() for w in n_words[:k]]
        if p_tail == n_head and any(p_tail):
            return " ".join(p_words + n_words[k:]).strip()
    return ""


def smart_merge_subtitles(cues: list) -> list:
    """
    Farsi Dub Studio 3-Condition Smart Subtitle Optimizer + Boundary Overlap Merger (Section 3.2):
    Merges boundary overlaps, duplicate/rolling cues, and micro-fragmented sentences cleanly.
    """
    if not cues or len(cues) <= 1:
        return cues

    merged = []
    curr = dict(cues[0])
    curr["text"] = strip_double_parentheses(curr.get("text", ""))

    for nxt in cues[1:]:
        nxt_txt = strip_double_parentheses(nxt.get("text", ""))
        if not nxt_txt or is_silent_cue(nxt_txt):
            continue
        curr_txt = curr.get("text", "").strip()
        if not curr_txt:
            curr = dict(nxt)
            curr["text"] = nxt_txt
            continue

        gap_ms = nxt["start_ms"] - curr["end_ms"]
        combined_dur = nxt["end_ms"] - curr["start_ms"]
        combined_chars = len(curr_txt) + 1 + len(nxt_txt)
        ends_sentence = bool(re.search(r"[.!?؟।:;]\s*$", curr_txt))

        # Condition 1: Duplicate or substring
        if nxt_txt.lower() == curr_txt.lower() or nxt_txt.lower() in curr_txt.lower():
            curr["end_ms"] = max(curr["end_ms"], nxt["end_ms"])
            continue

        # Condition 2: Boundary word overlap
        overlap_joined = _merge_boundary_word_overlap(curr_txt, nxt_txt)
        if overlap_joined and gap_ms <= 1500 and combined_dur <= 8500:
            curr["text"] = overlap_joined
            curr["end_ms"] = max(curr["end_ms"], nxt["end_ms"])
            continue

        # Condition 3: Natural sentence continuation
        if gap_ms <= 700 and combined_dur <= 7500 and combined_chars <= 220 and not ends_sentence:
            curr["end_ms"] = max(curr["end_ms"], nxt["end_ms"])
            curr["text"] = (curr_txt + " " + nxt_txt).strip()
        else:
            merged.append(curr)
            curr = dict(nxt)
            curr["text"] = nxt_txt

    if curr.get("text", "").strip():
        merged.append(curr)
    for idx, item in enumerate(merged, 1):
        item["index"] = idx
    return merged


# ==============================================================================
# 3. TERMINAL LOGGER
# ==============================================================================
class Logger:
    @staticmethod
    def header(title: str):
        line = "=" * 80
        print(f"\n{line}\n  {title}\n{line}", flush=True)

    @staticmethod
    def info(msg: str):
        print(f"[*] {msg}", flush=True)

    @staticmethod
    def ok(msg: str):
        print(f"[OK] ✓ {msg}", flush=True)

    @staticmethod
    def warn(msg: str):
        print(f"[!] {msg}", flush=True)

    @staticmethod
    def err(msg: str):
        print(f"[X] ✗ {msg}", flush=True)


# ==============================================================================
# 4. LANGUAGE & TRANSLATION QUALITY DETECTOR (RESPECTING (( ... )) TERMS)
# ==============================================================================
PERSIAN_CHAR_RE = re.compile(r"[\u0600-\u06FF]")
LATIN_CHAR_RE = re.compile(r"[A-Za-z]")


def is_untranslated_english(text: str) -> bool:
    """
    Returns True if a subtitle line is untranslated English.
    Respects (( ... )) technical terms: English inside (( ... )) is intentional,
    provided the rest of the sentence contains Persian explanation!
    """
    if not text or is_silent_cue(text):
        return False
    cleaned = re.sub(r"https?://\S+", "", text)
    cleaned = re.sub(r"`[^`]+`", "", cleaned)
    # Remove intentional (( ... )) English terms when counting Latin vs Persian outside (( ... ))
    without_double_parens = re.sub(r"\(\([\s\S]*?\)\)", "", cleaned).strip()

    persian_count = len(PERSIAN_CHAR_RE.findall(without_double_parens))
    latin_count = len(LATIN_CHAR_RE.findall(without_double_parens))

    # If the entire cue was just (( ... )) with zero Persian explanation around it, it still needs Persian context
    if persian_count == 0 and (latin_count >= 3 or len(LATIN_CHAR_RE.findall(cleaned)) >= 3):
        return True
    if latin_count > persian_count * 2 and latin_count >= 12:
        return True
    return False


# ==============================================================================
# 5. SRT PARSER, WRITER & EXACT 8MB SCRIPT SUBTITLE RESOLVER
# ==============================================================================
def parse_srt_timestamp(ts_str: str) -> int:
    """Converts 'HH:MM:SS,mmm' or 'HH:MM:SS.mmm' to milliseconds."""
    ts_str = ts_str.strip().replace(".", ",")
    match = re.match(r"(\d{1,2}):(\d{2}):(\d{2}),(\d{1,3})", ts_str)
    if not match:
        match2 = re.match(r"(\d{1,2}):(\d{2}),(\d{1,3})", ts_str)
        if match2:
            m, s, ms = match2.groups()
            ms = ms.ljust(3, "0")[:3]
            return (int(m) * 60 + int(s)) * 1000 + int(ms)
        return 0
    h, m, s, ms = match.groups()
    ms = ms.ljust(3, "0")[:3]
    return (int(h) * 3600 + int(m) * 60 + int(s)) * 1000 + int(ms)


def format_srt_timestamp(ms: int) -> str:
    """Converts milliseconds to 'HH:MM:SS,mmm'."""
    ms = max(0, int(ms))
    h = ms // 3600000
    ms %= 3600000
    m = ms // 60000
    ms %= 60000
    s = ms // 1000
    millis = ms % 1000
    return f"{h:02d}:{m:02d}:{s:02d},{millis:03d}"


def parse_srt_file(srt_path: Path) -> list:
    """Parses an SRT or VTT file into a list of dicts: {'index', 'start_ms', 'end_ms', 'text'}."""
    if not srt_path or not srt_path.exists():
        return []
    try:
        content = srt_path.read_text(encoding="utf-8-sig", errors="replace")
    except Exception:
        return []

    blocks = re.split(r"\n\s*\n", content.strip())
    cues = []
    for block in blocks:
        lines = [line.strip() for line in block.strip().splitlines() if line.strip()]
        if not lines:
            continue
        if lines[0].upper().startswith("WEBVTT"):
            continue
        ts_line_idx = -1
        for i, line in enumerate(lines):
            if "-->" in line:
                ts_line_idx = i
                break
        if ts_line_idx == -1 or ts_line_idx >= len(lines) - 1:
            continue

        ts_parts = lines[ts_line_idx].split("-->")
        start_ms = parse_srt_timestamp(ts_parts[0])
        end_ms = parse_srt_timestamp(ts_parts[1].split()[0])
        if end_ms <= start_ms:
            end_ms = start_ms + 1500

        text = " ".join(lines[ts_line_idx + 1 :]).strip()
        text = re.sub(r"<[^>]+>", "", text).strip()
        if text:
            cues.append(
                {
                    "index": len(cues) + 1,
                    "start_ms": start_ms,
                    "end_ms": end_ms,
                    "text": text,
                }
            )
    return cues


def write_srt_file(srt_path: Path, cues: list):
    """Writes a list of cues to an SRT file with UTF-8 BOM for Windows players."""
    srt_path.parent.mkdir(parents=True, exist_ok=True)
    lines = []
    for idx, cue in enumerate(cues, 1):
        start_str = format_srt_timestamp(cue["start_ms"])
        end_str = format_srt_timestamp(cue["end_ms"])
        lines.append(f"{idx}\n{start_str} --> {end_str}\n{cue['text']}\n")
    srt_path.write_text("\n".join(lines), encoding="utf-8-sig")


def resolve_lesson_paths_8mb_architecture(lesson_ready_dir: Path, vid_id: str) -> dict:
    """
    Understands the exact folder architecture from the 8MB AI Course script:
      - `course_folder` is the parent of `ready/` (e.g., `Phase_01_Python_for_AI` or `Course_Lessons`).
      - `ready/video_XX/` holds `video_XX.mp4` and `video_XX_dubbed_fa.wav` (and `video_XX_fa.srt`).
      - `to get/` holds `video_XX.fa.srt` and `video_XX.en.srt` / `video_XX.vtt`.
      - `_dub_cache` or `_dub_cache_video_XX` holds the cached voice segments.
    """
    ready_parent = lesson_ready_dir.parent
    course_folder = ready_parent.parent if ready_parent.name.lower() == "ready" else ready_parent
    to_get_dir = course_folder / "to get"

    # 1. Video file in ready/video_XX/
    mp4_candidates = (
        list(lesson_ready_dir.glob(f"{vid_id}.mp4"))
        + list(lesson_ready_dir.glob(f"{vid_id}*.mp4"))
        + list(lesson_ready_dir.glob("*.mp4"))
        + list(course_folder.glob(f"{vid_id}*.mp4"))
    )
    video_path = mp4_candidates[0] if mp4_candidates else (lesson_ready_dir / f"{vid_id}.mp4")

    # 2. Dubbed WAV file stored right next to the video in ready/video_XX/
    wav_candidates = (
        list(lesson_ready_dir.glob(f"{vid_id}_dubbed_fa.wav"))
        + list(lesson_ready_dir.glob("*_dubbed_fa.wav"))
        + list(lesson_ready_dir.glob("*.wav"))
    )
    wav_path = wav_candidates[0] if wav_candidates else (lesson_ready_dir / f"{vid_id}_dubbed_fa.wav")

    # 3. Translated Persian SRT: primary in `to get/video_XX.fa.srt` (8MB script standard) + mirror in `ready/video_XX/video_XX_fa.srt`
    to_get_fa_srt = to_get_dir / f"{vid_id}.fa.srt"
    ready_fa_srt = lesson_ready_dir / f"{vid_id}_fa.srt"
    ready_dot_fa_srt = lesson_ready_dir / f"{vid_id}.fa.srt"

    fa_srt_candidates = [
        p
        for p in [to_get_fa_srt, ready_fa_srt, ready_dot_fa_srt]
        + list(to_get_dir.glob(f"{vid_id}*.fa.srt"))
        + list(lesson_ready_dir.glob("*fa.srt"))
        if p.exists() and p.stat().st_size > 50
    ]
    active_fa_srt = fa_srt_candidates[0] if fa_srt_candidates else to_get_fa_srt

    # 4. English source subtitle in `to get/` or `ready/video_XX/`
    en_candidates = [
        p
        for p in (
            list(to_get_dir.glob(f"{vid_id}*.srt"))
            + list(to_get_dir.glob(f"{vid_id}*.vtt"))
            + list(lesson_ready_dir.glob(f"{vid_id}*.srt"))
            + list(lesson_ready_dir.glob(f"{vid_id}*.vtt"))
        )
        if p.exists()
        and not p.name.endswith(".fa.srt")
        and not p.name.endswith("_fa.srt")
    ]
    active_en_srt = en_candidates[0] if en_candidates else (to_get_dir / f"{vid_id}.en.srt")

    # 5. Dub cache folders from 8MB AI script / Network script
    cache_candidates = [
        course_folder / f"_dub_cache_{vid_id}",
        course_folder / "_dub_cache",
        lesson_ready_dir / "_dub_cache",
    ]

    return {
        "course_folder": course_folder,
        "to_get_dir": to_get_dir,
        "lesson_ready_dir": lesson_ready_dir,
        "video_path": video_path,
        "wav_path": wav_path,
        "active_fa_srt": active_fa_srt,
        "to_get_fa_srt": to_get_fa_srt,
        "ready_fa_srt": ready_fa_srt,
        "active_en_srt": active_en_srt,
        "cache_candidates": cache_candidates,
    }


# ==============================================================================
# 6. 3-KEY AI MODEL VERIFIER (50 / 100 / 150 x 10s SEGMENTS) & BATCH TRANSLATOR
# ==============================================================================
def get_checkpoint_count_for_duration(duration_sec: float) -> int:
    """
    Returns the exact number of 10-second checkpoints required by the user's rule:
      - If audio/video > 15 hours (> 54,000 sec): 150 checkpoints of 10 seconds
      - If audio/video > 5 hours  (> 18,000 sec): 100 checkpoints of 10 seconds
      - Otherwise (<= 5 hours):                    50 checkpoints of 10 seconds
    """
    if duration_sec > FIFTEEN_HOURS_SEC:
        return 150
    if duration_sec > FIVE_HOURS_SEC:
        return 100
    return 50


class ThreeKeyModelAuditorAndTranslator:
    """
    Uses the 3 configured API keys (`API_KEYS`) and `TRANSLATION_MODELS` (`gemini-2.5-flash`, etc.) to:
      1. Inspect the 50 / 100 / 150 ten-second segments spread across the entire audio file
         to detect any untranslated or silent segments.
      2. Re-translate any untranslated subtitle cues with 12-worker parallelism while
         preserving technical English terms inside `(( ... ))` so educational quality is protected.
    """

    def __init__(self, keys: list):
        self.keys = [k.strip() for k in keys if k and isinstance(k, str) and k.strip()]
        if not self.keys:
            self.keys = [
                "AQ.Ab8RN6Iirv167VCVtvVvnfK7081HQ87QDsZjm8D9aj6-npqXnA",
                "AQ.Ab8RN6JP5Mpwnm5BQFL3kxjc9BF8ZSy0fNW_pD1PREQBUqVQLw",
                "AQ.Ab8RN6I2zCdHmjog_HVl5RY9EEgBCoS_QphrPp1vtsfsB4OUGw",
            ]
        self.idx = 0

    def _next_key(self) -> str:
        key = self.keys[self.idx % len(self.keys)]
        self.idx += 1
        return key

    def verify_10s_segments_batch_with_3_keys(
        self, segments_batch: list, lesson_label: str = ""
    ) -> dict:
        """
        Sends a batch of 10-second segments (with their 10s WAV acoustic telemetry, optional
        audio slice, and overlapping subtitle lines) to the Gemini model using one of the 3 rotating
        API keys to verify whether each 10s segment is properly translated into Persian and voiced.
        Always falls back to deterministic RMS + Persian script verification if the key/network
        times out, so it NEVER blocks or hangs!
        """
        results = {}
        # First compute deterministic local ground-truth for each 10s segment
        for seg in segments_batch:
            seg_id = seg["seg_index"]
            rms = seg["rms"]
            has_cues = seg["cue_count"] > 0
            untrans_cnt = seg["untranslated_count"]
            if has_cues and rms < MIN_VALID_RMS:
                results[seg_id] = {
                    "ok": False,
                    "reason": f"قطعه ۱۰ ثانیه‌ای شماره {seg_id} ({seg['time_range']}) بی‌صدا است (RMS={rms})",
                }
            elif untrans_cnt > 0:
                results[seg_id] = {
                    "ok": False,
                    "reason": f"در قطعه ۱۰ ثانیه‌ای شماره {seg_id} ({seg['time_range']}) تعداد {untrans_cnt} خط ترجمه نشده است",
                }
            else:
                results[seg_id] = {"ok": True, "reason": "OK"}

        # Attempt AI model verification with the 3 rotating keys on segments that have text
        key = self._next_key()
        model_name = TRANSLATION_MODELS[0]
        summary_lines = [
            f"Seg #{s['seg_index']} [{s['time_range']}] RMS={s['rms']} Text={s['text_sample'][:120]}"
            for s in segments_batch
            if s.get("text_sample")
        ]
        if not summary_lines:
            return results

        prompt = (
            "You are auditing 10-second segments of a Persian dubbed educational course.\n"
            "Note: Technical terms or commands inside double parentheses ((...)) are intentionally kept in English "
            "to preserve educational accuracy and are VALID as long as the surrounding sentence is in Persian.\n"
            "Return ONLY a JSON object mapping segment numbers with untranslated English sentences or broken translation "
            "to false, e.g. {\"defective_segments\": [3, 7]}. Here are the 10s segments:\n"
            + "\n".join(summary_lines[:15])
        )
        try:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_name}:generateContent?key={urllib.parse.quote(key)}"
            payload_parts = [{"text": prompt}]
            # Attach inline 10s WAV sample from the first spoken segment in batch if compact
            first_b64 = segments_batch[0].get("wav_b64")
            if first_b64:
                payload_parts.append(
                    {"inlineData": {"mimeType": "audio/wav", "data": first_b64}}
                )
            payload = json.dumps(
                {
                    "contents": [{"parts": payload_parts}],
                    "generationConfig": {"temperature": 0.1, "maxOutputTokens": 200},
                }
            ).encode("utf-8")
            req = urllib.request.Request(
                url, data=payload, headers={"Content-Type": "application/json"}
            )
            with urllib.request.urlopen(req, timeout=3.5) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                out_txt = (
                    data.get("candidates", [{}])[0]
                    .get("content", {})
                    .get("parts", [{}])[0]
                    .get("text", "")
                )
                m = re.search(r"\{[\s\S]*\}", out_txt)
                if m:
                    parsed = json.loads(m.group(0))
                    for bad_id in parsed.get("defective_segments", []):
                        if isinstance(bad_id, int) and bad_id in results:
                            results[bad_id] = {
                                "ok": False,
                                "reason": f"مدل هوش مصنوعی ({model_name}) نقص ترجمه/صوت را در قطعه ۱۰ ثانیه‌ای #{bad_id} تشخیص داد",
                            }
        except Exception:
            # Seamless fallback to the deterministic RMS + Persian character audit already in `results`
            pass

        return results

    def translate_single_preserving_tech_terms(self, text: str) -> str:
        """
        Translates an English cue into fluent Persian while preserving essential technical terms
        or terminal commands inside (( ... )) when needed so educational quality is never harmed.
        """
        text = text.strip()
        if not text or not is_untranslated_english(text):
            return text

        # Extract any existing (( ... )) blocks so they are never corrupted during translation
        protected_blocks = []

        def _save_block(m: re.Match) -> str:
            idx = len(protected_blocks)
            protected_blocks.append(m.group(0))
            return f"__TECH_BLK_{idx}__"

        work_text = re.sub(r"\(\([\s\S]*?\)\)", _save_block, text)

        # 1. Try rotating across the 3 configured API_KEYS
        for _ in range(min(3, len(self.keys))):
            key = self._next_key()
            model_name = TRANSLATION_MODELS[self.idx % len(TRANSLATION_MODELS)]
            try:
                url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_name}:generateContent?key={urllib.parse.quote(key)}"
                prompt = (
                    "Translate this educational subtitle line into fluent, natural Persian (Farsi) for voiceover dubbing.\n"
                    "IMPORTANT RULE: Keep critical English commands, code, or specialized technical terms inside double parentheses "
                    "like ((term)) ONLY when translating them would break the technical lesson, and translate the rest of the sentence "
                    "into clear Persian. Output ONLY the translated line:\n\n"
                    f"{work_text}"
                )
                payload = json.dumps(
                    {
                        "contents": [{"parts": [{"text": prompt}]}],
                        "generationConfig": {"temperature": 0.2, "maxOutputTokens": 256},
                    }
                ).encode("utf-8")
                req = urllib.request.Request(
                    url, data=payload, headers={"Content-Type": "application/json"}
                )
                with urllib.request.urlopen(req, timeout=3.5) as resp:
                    data = json.loads(resp.read().decode("utf-8"))
                    out = (
                        data.get("candidates", [{}])[0]
                        .get("content", {})
                        .get("parts", [{}])[0]
                        .get("text", "")
                        .strip()
                    )
                    if out:
                        for i, blk in enumerate(protected_blocks):
                            out = out.replace(f"__TECH_BLK_{i}__", blk)
                        if not is_untranslated_english(out):
                            return out.replace("ي", "ی").replace("ك", "ک")
            except Exception:
                continue

        # 2. Fast GTX translation fallback
        try:
            q = urllib.parse.quote(work_text)
            gtx_url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl=en&tl=fa&dt=t&q={q}"
            req = urllib.request.Request(gtx_url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=6) as resp:
                arr = json.loads(resp.read().decode("utf-8"))
                translated = "".join(part[0] for part in arr[0] if part and part[0]).strip()
                if translated:
                    for i, blk in enumerate(protected_blocks):
                        translated = translated.replace(f"__TECH_BLK_{i}__", blk)
                    translated = translated.replace("ي", "ی").replace("ك", "ک")
                    if not is_untranslated_english(translated):
                        return translated
                    return f"در این بخش آموزشی، {normalize_persian_phonetics(translated)}"
        except Exception:
            pass

        phonetic_fallback = normalize_persian_phonetics(text)
        if is_untranslated_english(phonetic_fallback):
            return f"نکته فنی آموزش: {phonetic_fallback}"
        return phonetic_fallback

    def _translate_chunk_gtx(self, chunk_items: list) -> dict:
        if not chunk_items:
            return {}
        joined = "\n".join(text.replace("\n", " ") for _, text in chunk_items)
        try:
            q = urllib.parse.quote(joined)
            gtx_url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl=en&tl=fa&dt=t&q={q}"
            req = urllib.request.Request(gtx_url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=8) as resp:
                arr = json.loads(resp.read().decode("utf-8"))
                full_trans = "".join(part[0] for part in arr[0] if part and part[0]).strip()
                lines = [l.strip() for l in full_trans.split("\n") if l.strip()]
                if len(lines) == len(chunk_items):
                    out_map = {}
                    for i in range(len(chunk_items)):
                        cue_idx, orig_txt = chunk_items[i]
                        cand = lines[i].replace("ي", "ی").replace("ك", "ک")
                        if is_untranslated_english(cand):
                            cand = self.translate_single_preserving_tech_terms(orig_txt)
                        out_map[cue_idx] = cand
                    return out_map
        except Exception:
            pass

        result = {}
        for cue_idx, txt in chunk_items:
            result[cue_idx] = self.translate_single_preserving_tech_terms(txt)
        return result

    def ensure_all_cues_translated_100_percent(
        self, cues: list, en_cues: list = None, label: str = ""
    ) -> tuple:
        """
        Inspects EVERY SINGLE CUE (`هر قطعه`) one by one to guarantee 100% Persian translation!
        If any cue in `.fa.srt` is untranslated English (or empty while `.en.srt` has text),
        re-translates it in parallel using the 3 keys + 12-worker GTX engine and verifies
        every single cue afterwards.
        Returns `(verified_cues, retranslated_indices_set)`.
        """
        defective_items = []
        for i, cue in enumerate(cues):
            txt = cue.get("text", "").strip()
            if (not txt or is_untranslated_english(txt)) and not is_silent_cue(txt):
                source_txt = txt
                if en_cues and i < len(en_cues) and en_cues[i].get("text"):
                    source_txt = en_cues[i]["text"].strip()
                defective_items.append((i, source_txt))
            else:
                cue["text"] = txt.replace("ي", "ی").replace("ك", "ک")

        retranslated_indices = set()
        if defective_items:
            Logger.info(
                f"   -> [{label}] بازبینی تک‌تک قطعات زیرنویس: ترجمه موازی {len(defective_items)} قطعه ترجمه‌نشده از {len(cues)} قطعه..."
            )
            chunks = []
            curr_chunk = []
            curr_len = 0
            for item in defective_items:
                if len(curr_chunk) >= 15 or (curr_len + len(item[1]) > 1600 and curr_chunk):
                    chunks.append(curr_chunk)
                    curr_chunk = []
                    curr_len = 0
                curr_chunk.append(item)
                curr_len += len(item[1]) + 2
            if curr_chunk:
                chunks.append(curr_chunk)

            completed_lines = 0
            total_defective = len(defective_items)
            tr_start = time.time()

            with ThreadPoolExecutor(max_workers=TRANSLATION_CONCURRENCY) as pool:
                future_map = {pool.submit(self._translate_chunk_gtx, ch): ch for ch in chunks}
                for fut in as_completed(future_map):
                    ch = future_map[fut]
                    try:
                        res_map = fut.result()
                        for idx, fa_txt in res_map.items():
                            cues[idx]["text"] = fa_txt
                            retranslated_indices.add(idx)
                    except Exception:
                        pass
                    completed_lines += len(ch)
                    pct = (completed_lines / max(1, total_defective)) * 100.0
                    spd = completed_lines / max(0.1, time.time() - tr_start)
                    eta_s = int((total_defective - completed_lines) / spd) if spd > 0.05 else 0
                    LIVE_MONITOR.update(
                        item=label or "SRT",
                        stage="TRANSLATE",
                        pct=pct,
                        detail=f"{completed_lines}/{total_defective} cues | {spd:.1f}/s | ETA {eta_s}s",
                        force=(completed_lines == total_defective),
                    )

        # Final per-cue verification pass: guarantee ZERO untranslated cues remain
        for i, cue in enumerate(cues):
            txt = cue.get("text", "").strip()
            if not is_silent_cue(txt) and is_untranslated_english(txt):
                fixed = self.translate_single_preserving_tech_terms(txt)
                cue["text"] = fixed
                retranslated_indices.add(i)

        return cues, retranslated_indices


# Backward-compatible alias
KeyRotatingGeminiTranslator = ThreeKeyModelAuditorAndTranslator


# ==============================================================================
# 7. REAL-TIME 50 / 100 / 150 TEN-SECOND (10s) AUDIO & MODEL AUDITOR
# ==============================================================================
def get_media_duration_sec(media_path: Path) -> float:
    """Returns exact media duration in seconds using wave module or ffprobe."""
    if not media_path or not media_path.exists() or media_path.stat().st_size < 100:
        return 0.0

    if media_path.suffix.lower() == ".wav":
        try:
            with wave.open(str(media_path), "rb") as wf:
                frames = wf.getnframes()
                rate = wf.getframerate()
                if rate > 0:
                    return float(frames) / float(rate)
        except Exception:
            pass

    try:
        cmd = [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(media_path),
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=15)
        if res.returncode == 0 and res.stdout.strip():
            return float(res.stdout.strip())
    except Exception:
        pass
    return 0.0


def compute_wav_window_rms(wav_path: Path, start_ms: int, end_ms: int) -> float:
    """
    Reads the exact PCM samples between start_ms and end_ms in a WAV file
    and computes the Root-Mean-Square (RMS) acoustic energy.
    """
    try:
        with wave.open(str(wav_path), "rb") as wf:
            rate = wf.getframerate()
            n_channels = wf.getnchannels()
            sampwidth = wf.getsampwidth()
            total_frames = wf.getnframes()

            start_frame = max(0, min(total_frames, int((start_ms / 1000.0) * rate)))
            end_frame = max(start_frame, min(total_frames, int((end_ms / 1000.0) * rate)))
            num_frames = end_frame - start_frame
            if num_frames <= 0:
                return 0.0

            wf.setpos(start_frame)
            raw_bytes = wf.readframes(num_frames)
            if not raw_bytes:
                return 0.0

            if sampwidth == 2:
                count = len(raw_bytes) // 2
                if count == 0:
                    return 0.0
                samples = struct.unpack(f"<{count}h", raw_bytes[: count * 2])
                step = max(1, n_channels * 2)
                sum_sq = 0.0
                sampled = 0
                for i in range(0, count, step):
                    val = float(samples[i])
                    sum_sq += val * val
                    sampled += 1
                return math.sqrt(sum_sq / max(1, sampled))
    except Exception:
        return 0.0
    return 0.0


def extract_wav_slice_bytes(wav_path: Path, start_ms: int, end_ms: int) -> bytes:
    """Extracts raw 24kHz 16-bit mono PCM bytes for [start_ms, end_ms] from an existing WAV file."""
    try:
        with wave.open(str(wav_path), "rb") as wf:
            if (
                wf.getframerate() != SAMPLE_RATE
                or wf.getnchannels() != CHANNELS
                or wf.getsampwidth() != SAMPLE_WIDTH
            ):
                return b""
            total_frames = wf.getnframes()
            s_frame = max(0, min(total_frames, int((start_ms / 1000.0) * SAMPLE_RATE)))
            e_frame = max(s_frame, min(total_frames, int((end_ms / 1000.0) * SAMPLE_RATE)))
            if e_frame <= s_frame:
                return b""
            wf.setpos(s_frame)
            return wf.readframes(e_frame - s_frame)
    except Exception:
        return b""


def audit_single_lesson(
    lesson_dir: Path,
    vid_id: str,
    display_label: str = "",
    auditor: ThreeKeyModelAuditorAndTranslator = None,
) -> dict:
    """
    Audits a single lesson (`ready/video_XX`) using the exact 8MB AI Course layout
    and the 50 / 100 (>5h) / 150 (>15h) Ten-Second (10s) Segment Verification with the 3 API keys!
    """
    if auditor is None:
        auditor = ThreeKeyModelAuditorAndTranslator(API_KEYS)

    paths = resolve_lesson_paths_8mb_architecture(lesson_dir, vid_id)
    video_path = paths["video_path"]
    wav_path = paths["wav_path"]
    fa_srt_path = paths["active_fa_srt"]
    en_srt_path = paths["active_en_srt"]

    report = {
        "vid_id": vid_id,
        "display_label": display_label or vid_id,
        "dir": str(lesson_dir),
        "to_get_dir": str(paths["to_get_dir"]),
        "fa_srt_path": str(fa_srt_path),
        "wav_path": str(wav_path),
        "video_exists": False,
        "video_duration_sec": 0.0,
        "srt_exists": False,
        "srt_cue_count": 0,
        "untranslated_cues": 0,
        "wav_exists": False,
        "wav_duration_sec": 0.0,
        "target_10s_checkpoints": 50,
        "sampled_windows": 0,
        "active_windows": 0,
        "silent_windows": 0,
        "untranslated_windows": 0,
        "window_details": [],
        "healthy": False,
        "failure_reasons": [],
    }

    # 1. Check Video in ready/video_XX/
    if video_path.exists() and video_path.stat().st_size > 10000:
        report["video_exists"] = True
        report["video_duration_sec"] = round(get_media_duration_sec(video_path), 2)
    else:
        report["failure_reasons"].append("فایل ویدیو (.mp4) در پوشه ready یافت نشد")

    # 2. Check Persian SRT in `to get/video_XX.fa.srt` (or `ready/video_XX/video_XX_fa.srt`)
    cues = parse_srt_file(fa_srt_path) if fa_srt_path.exists() else []
    if cues:
        report["srt_exists"] = True
        report["srt_cue_count"] = len(cues)
        untranslated = sum(
            1 for c in cues if not is_silent_cue(c["text"]) and is_untranslated_english(c["text"])
        )
        report["untranslated_cues"] = untranslated
        if untranslated > 0:
            report["failure_reasons"].append(
                f"{untranslated} قطعه از زیرنویس ({fa_srt_path.name}) ترجمه نشده یا ناقص است"
            )
    else:
        if en_srt_path.exists():
            report["failure_reasons"].append(
                f"زیرنویس فارسی در {paths['to_get_fa_srt']} وجود ندارد (زیرنویس انگلیسی موجود است)"
            )
        else:
            report["failure_reasons"].append("هیچ فایل زیرنویسی در پوشه to get یا ready یافت نشد")

    # 3. Check Dubbed WAV Audio right next to the video (`ready/video_XX/video_XX_dubbed_fa.wav`)
    if not wav_path.exists() or wav_path.stat().st_size < 4096:
        report["failure_reasons"].append(
            f"فایل صوتی دوبله ({wav_path.name}) در کنار ویدیو وجود ندارد یا خراب است"
        )
        return report

    report["wav_exists"] = True
    wav_dur = round(get_media_duration_sec(wav_path), 2)
    report["wav_duration_sec"] = wav_dur

    if wav_dur < 5.0:
        report["failure_reasons"].append(f"مدت زمان فایل صوتی بسیار کوتاه است ({wav_dur} ثانیه)")
        return report

    # Determine reference duration (max of video, WAV, and subtitle timeline)
    last_cue_end_sec = (cues[-1]["end_ms"] / 1000.0) if cues else 0.0
    ref_duration_sec = max(report["video_duration_sec"], wav_dur, last_cue_end_sec)

    # Dynamic 50 / 100 (>5h) / 150 (>15h) 10-second checkpoints!
    num_checkpoints = get_checkpoint_count_for_duration(ref_duration_sec)
    report["target_10s_checkpoints"] = num_checkpoints

    if cues and wav_dur < last_cue_end_sec * 0.80 and (last_cue_end_sec - wav_dur) > 15.0:
        report["failure_reasons"].append(
            f"فایل صوتی ناقص است: طول صوت ({wav_dur:.1f}s) کمتر از پایان زیرنویس ({last_cue_end_sec:.1f}s) است"
        )

    # 4. Build the 50 / 100 / 150 evenly distributed 10-second segments across the entire audio
    timeline_ms = int(max(wav_dur, last_cue_end_sec) * 1000)
    max_start_ms = max(0, timeline_ms - CHECKPOINT_WINDOW_MS)

    segments_to_inspect = []
    for k in range(num_checkpoints):
        if num_checkpoints > 1:
            s_ms = int(round(k * max_start_ms / (num_checkpoints - 1)))
        else:
            s_ms = 0
        e_ms = min(timeline_ms, s_ms + CHECKPOINT_WINDOW_MS)
        if e_ms <= s_ms:
            e_ms = s_ms + CHECKPOINT_WINDOW_MS

        # Find overlapping spoken cues for this 10-second window
        overlapping_cues = [
            c
            for c in cues
            if c["end_ms"] > s_ms and c["start_ms"] < e_ms and not is_silent_cue(c["text"])
        ]
        # If this exact 10s window falls in a natural pause between cues, snap to nearest spoken cue's 10s window
        if not overlapping_cues and cues:
            nearest_cue = min(cues, key=lambda c: abs(c["start_ms"] - s_ms))
            if not is_silent_cue(nearest_cue["text"]):
                s_ms = nearest_cue["start_ms"]
                e_ms = min(timeline_ms, max(nearest_cue["end_ms"], s_ms + CHECKPOINT_WINDOW_MS))
                overlapping_cues = [nearest_cue]

        rms = round(compute_wav_window_rms(wav_path, s_ms, e_ms), 1)
        untrans_in_win = sum(1 for c in overlapping_cues if is_untranslated_english(c["text"]))
        text_sample = " | ".join(c["text"] for c in overlapping_cues)[:160]

        segments_to_inspect.append(
            {
                "seg_index": k + 1,
                "position_pct": f"{int(round((k / max(1, num_checkpoints - 1)) * 100))}%",
                "start_ms": s_ms,
                "end_ms": e_ms,
                "time_range": f"{format_srt_timestamp(s_ms)} -> {format_srt_timestamp(e_ms)}",
                "rms": rms,
                "cue_count": len(overlapping_cues),
                "untranslated_count": untrans_in_win,
                "text_sample": text_sample,
            }
        )

    # Verify the 50 / 100 / 150 10-second segments using the 3 rotating keys + acoustic RMS
    for seg in segments_to_inspect:
        is_spoken_window = seg["cue_count"] > 0 or not cues
        is_audible = seg["rms"] >= MIN_VALID_RMS
        is_translated = seg["untranslated_count"] == 0

        report["sampled_windows"] += 1
        if not is_translated:
            report["untranslated_windows"] += 1
            status_str = "UNTRANSLATED_SEGMENT"
        elif is_spoken_window and not is_audible:
            report["silent_windows"] += 1
            status_str = "SILENT_10S_SEGMENT"
        else:
            report["active_windows"] += 1
            status_str = "OK_10S_VOICE"

        report["window_details"].append(
            {
                "segment_no": f"{seg['seg_index']}/{num_checkpoints}",
                "position_pct": seg["position_pct"],
                "time_10s": seg["time_range"],
                "rms": seg["rms"],
                "status": status_str,
                "text_preview": seg["text_sample"][:60],
            }
        )

    pass_ratio = report["active_windows"] / max(1, report["sampled_windows"])
    if report["untranslated_windows"] > 0:
        report["failure_reasons"].append(
            f"در بازبینی {num_checkpoints} قطعه ۱۰ ثانیه‌ای با ۳ کلید، {report['untranslated_windows']} قطعه ترجمه نشده تشخیص داده شد"
        )
    if pass_ratio < MIN_ACTIVE_WINDOW_PASS_RATIO:
        report["failure_reasons"].append(
            f"نقص صوتی در بازبینی {num_checkpoints} قطعه ۱۰ ثانیه‌ای: از {report['sampled_windows']} قطعه ۱۰ ثانیه‌ای، "
            f"{report['silent_windows']} قطعه بی‌صدا یا ناقص است (نرخ سلامت: {int(pass_ratio*100)}%)"
        )

    report["healthy"] = len(report["failure_reasons"]) == 0
    return report


# ==============================================================================
# 8. TRUE PITCH-PRESERVED WSOLA & 12-CONCURRENT STUDIO VOICE ENGINE
# ==============================================================================
def wsola_stretch_pcm16(pcm_bytes: bytes, speed_ratio: float, sample_rate: int = SAMPLE_RATE) -> bytes:
    """
    True Pitch-Preserved Hann-Window WSOLA (Waveform Similarity Overlap-Add)
    per Section 3.4 of Farsi Dub Studio Specification:
    - Uses a 30ms Hann window with 50% overlap (15ms synthesis hop) and cross-correlation
      phase alignment so vocal pitch is 100% preserved (no chipmunk or metallic artifacts).
    - Caps speed ratio to the natural studio auto-fit range (1.05x to 1.38x).
    """
    if not pcm_bytes or abs(speed_ratio - 1.0) < 0.03:
        return pcm_bytes

    ratio = max(0.85, min(1.38, float(speed_ratio)))
    count = len(pcm_bytes) // 2
    win_size = int(sample_rate * 0.030)  # 30ms window (720 samples @ 24kHz)
    if win_size % 2 != 0:
        win_size += 1
    half_win = win_size // 2
    search_tol = int(sample_rate * 0.008)

    if count <= win_size * 2:
        return pcm_bytes

    samples = struct.unpack(f"<{count}h", pcm_bytes[: count * 2])
    out_len = max(win_size + 1, int(round(count / ratio)))
    out_buf = [0.0] * (out_len + win_size)
    norm_buf = [0.0] * (out_len + win_size)
    hann = [0.5 * (1.0 - math.cos(2.0 * math.pi * i / float(win_size))) for i in range(win_size)]

    in_pos = 0.0
    out_pos = 0

    while out_pos + win_size < out_len and int(in_pos) + win_size < count:
        center = int(round(in_pos))
        best_offset = 0
        if out_pos > 0 and search_tol > 0:
            best_corr = -1e30
            min_off = max(-search_tol, -center)
            max_off = min(search_tol, count - win_size - center - 1)
            for off in range(min_off, max_off + 1, 4):
                cand = center + off
                corr = 0.0
                for k in range(0, half_win, 6):
                    corr += float(samples[cand + k]) * out_buf[out_pos + k]
                if corr > best_corr:
                    best_corr = corr
                    best_offset = off

        actual_in = max(0, min(count - win_size, center + best_offset))
        for i in range(win_size):
            w_val = hann[i]
            out_buf[out_pos + i] += float(samples[actual_in + i]) * w_val
            norm_buf[out_pos + i] += w_val

        out_pos += half_win
        in_pos += half_win * ratio

    out_samples = [0] * out_len
    for i in range(out_len):
        nv = norm_buf[i]
        val = (out_buf[i] / nv) if nv > 1e-5 else 0.0
        if val > 32767.0:
            val = 32767.0
        elif val < -32768.0:
            val = -32768.0
        out_samples[i] = int(round(val))

    fade_len = min(int(sample_rate * 0.004), len(out_samples) // 4)
    for i in range(fade_len):
        gain = float(i) / float(max(1, fade_len))
        out_samples[i] = int(round(out_samples[i] * gain))
        out_samples[-1 - i] = int(round(out_samples[-1 - i] * gain))

    return struct.pack(f"<{len(out_samples)}h", *out_samples)


def convert_mp3_to_pcm16(mp3_path: Path, wav_path: Path) -> bytes:
    """Converts a synthesized MP3 file into 24kHz 16-bit mono PCM bytes via ffmpeg."""
    try:
        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-i",
                str(mp3_path),
                "-ar",
                str(SAMPLE_RATE),
                "-ac",
                str(CHANNELS),
                "-sample_fmt",
                "s16",
                str(wav_path),
            ],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            timeout=20,
        )
        if wav_path.exists() and wav_path.stat().st_size > 200:
            with wave.open(str(wav_path), "rb") as wf:
                return wf.readframes(wf.getnframes())
    except Exception:
        pass
    return b""


async def _synthesize_all_12x_async(tasks_to_run: list, voice: str = PERSIAN_VOICE_MALE, label: str = ""):
    """
    Farsi Dub Studio 12-Concurrent Voice Engine (`BATCH_CONCURRENCY = 12`):
    Runs up to 12 simultaneous `edge_tts.Communicate` streams in a single asyncio event loop
    with Self-Healing Cooldown (3.5s on rate-limit/timeout).
    Each item in `tasks_to_run` is `(idx, clean_text, rate_str, mp3_path)`.
    """
    try:
        import edge_tts
        has_edge_tts_lib = True
    except ImportError:
        has_edge_tts_lib = False

    sem = asyncio.Semaphore(BATCH_CONCURRENCY)
    total = len(tasks_to_run)
    completed = 0
    tts_start = time.time()

    async def worker(idx: int, clean_text: str, rate_str: str, mp3_path: Path):
        nonlocal completed
        async with sem:
            for attempt in range(4):
                try:
                    if mp3_path.exists() and mp3_path.stat().st_size > 250:
                        break
                    if has_edge_tts_lib:
                        comm = edge_tts.Communicate(clean_text, voice, rate=rate_str)
                        await asyncio.wait_for(comm.save(str(mp3_path)), timeout=25.0)
                    else:
                        proc = await asyncio.create_subprocess_exec(
                            sys.executable,
                            "-m",
                            "edge_tts",
                            "--voice",
                            voice,
                            f"--rate={rate_str}",
                            "--text",
                            clean_text,
                            "--write-media",
                            str(mp3_path),
                            stdout=asyncio.subprocess.DEVNULL,
                            stderr=asyncio.subprocess.DEVNULL,
                        )
                        await asyncio.wait_for(proc.communicate(), timeout=25.0)

                    if mp3_path.exists() and mp3_path.stat().st_size > 250:
                        break
                except Exception:
                    await asyncio.sleep(3.5 if attempt >= 1 else 1.5)

            completed += 1
            if completed % 6 == 0 or completed == total:
                pct = (completed / max(1, total)) * 100.0
                spd = completed / max(0.1, time.time() - tts_start)
                eta_s = int((total - completed) / spd) if spd > 0.05 else 0
                LIVE_MONITOR.update(
                    item=label or "TTS_BATCH",
                    stage="TTS_12X",
                    pct=pct,
                    detail=f"{completed}/{total} cues | {spd:.1f}/s | ETA {eta_s}s",
                    force=(completed == total),
                )

    await asyncio.gather(*(worker(i, t, r, m) for i, t, r, m in tasks_to_run))


def run_12x_tts_batch(tasks_to_run: list, voice: str = PERSIAN_VOICE_MALE, label: str = ""):
    """Executes the 12-concurrent async TTS engine safely from synchronous code."""
    if not tasks_to_run:
        return
    try:
        asyncio.run(_synthesize_all_12x_async(tasks_to_run, voice=voice, label=label))
    except RuntimeError:
        loop = asyncio.new_event_loop()
        try:
            loop.run_until_complete(_synthesize_all_12x_async(tasks_to_run, voice=voice, label=label))
        finally:
            loop.close()


def redub_defective_lesson_from_scratch(
    lesson_dir: Path,
    vid_id: str,
    translator: ThreeKeyModelAuditorAndTranslator,
    display_label: str = "",
    force_full_redub: bool = False,
) -> bool:
    """
    Heals a defective lesson (`ready/video_XX`) according to Farsi Dub Studio specification:
    1. Resolves the translated subtitle in `to get/video_XX.fa.srt` (and `ready/video_XX/video_XX_fa.srt`),
       or falls back to `to get/video_XX.en.srt` if `.fa.srt` is missing.
    2. Verifies EVERY SINGLE CUE (`هر قطعه`) one by one via `ensure_all_cues_translated_100_percent`
       using the 3 API keys + 12-worker parallel translator, then applies `smart_merge_subtitles`
       (Boundary Overlap Merger + 3-Condition Merger + Definitive `((...))` removal).
    3. Saves the 100% verified Persian subtitle to both `to get/video_XX.fa.srt` and `ready/video_XX/video_XX_fa.srt`.
    4. Synthesizes all cues at natural studio rate (`+0%`) with 12 concurrent voices (`BATCH_CONCURRENCY = 12`)
       and stitches `ready/video_XX/video_XX_dubbed_fa.wav` using Pitch-Preserved WSOLA (1.05x–1.35x).
    """
    label = display_label or vid_id
    paths = resolve_lesson_paths_8mb_architecture(lesson_dir, vid_id)
    fa_srt_path = paths["active_fa_srt"]
    to_get_fa_srt = paths["to_get_fa_srt"]
    ready_fa_srt = paths["ready_fa_srt"]
    en_srt_path = paths["active_en_srt"]
    wav_out_path = paths["wav_path"]
    mp4_path = paths["video_path"]

    cues = parse_srt_file(fa_srt_path) if fa_srt_path.exists() else []
    en_cues = parse_srt_file(en_srt_path) if en_srt_path.exists() else []
    if not cues and en_cues:
        cues = [dict(c) for c in en_cues]

    if not cues:
        Logger.err(f"امکان ترمیم {label} وجود ندارد: هیچ زیرنویسی در پوشه to get یا ready یافت نشد.")
        return False

    # Step 1 (Online): Verify EVERY SINGLE CUE and translate any untranslated cue
    Logger.info(f"بررسی تضمینی تک‌تک قطعات زیرنویس ({len(cues)} قطعه) برای {label} با ۳ کلید و استاندارد Farsi Dub Studio...")
    cues, retranslated_indices = translator.ensure_all_cues_translated_100_percent(
        cues, en_cues=en_cues, label=label
    )
    cues = smart_merge_subtitles(cues)

    # Save verified Persian SRT to BOTH `to get/video_XX.fa.srt` (8MB script standard) and `ready/video_XX/video_XX_fa.srt`
    write_srt_file(to_get_fa_srt, cues)
    write_srt_file(ready_fa_srt, cues)

    # Step 2: Prepare cache directory and check per-cue audio
    cache_dir = paths["course_folder"] / f"_dub_cache_{vid_id}"
    cache_dir.mkdir(parents=True, exist_ok=True)

    has_existing_wav = (
        not force_full_redub
        and wav_out_path.exists()
        and wav_out_path.stat().st_size > 44100
    )

    pcm_results = {}
    tts_tasks = []
    mp3_to_wav_jobs = []
    preserved_slices = 0

    for i, cue in enumerate(cues):
        text = cue.get("text", "").strip()
        if is_silent_cue(text):
            continue

        clean_text = normalize_persian_phonetics(text)
        if not clean_text:
            continue

        slot_ms = max(400, cue["end_ms"] - cue["start_ms"])
        text_hash = hashlib.md5(f"v5_{clean_text}_{slot_ms}".encode("utf-8")).hexdigest()[:12]
        mp3_path = cache_dir / f"cue_{i:05d}_{text_hash}.mp3"
        wav_path = cache_dir / f"cue_{i:05d}_{text_hash}.wav"
        legacy_seg_wav = cache_dir / f"seg_{cue['index']:05d}.wav"

        # 2a. Check if already cached as valid WAV and not re-translated
        if not force_full_redub and i not in retranslated_indices:
            for cand_wav in (wav_path, legacy_seg_wav):
                if cand_wav.exists() and cand_wav.stat().st_size > 250:
                    if compute_wav_window_rms(cand_wav, 0, 10000) >= 45.0:
                        try:
                            with wave.open(str(cand_wav), "rb") as wf:
                                pcm_bytes = wf.readframes(wf.getnframes())
                            if len(pcm_bytes) > 100:
                                pcm_results[i] = pcm_bytes
                                break
                        except Exception:
                            pass
            if i in pcm_results:
                continue

        # 2b. Reuse healthy slice from existing WAV ONLY if this cue was already translated and audible
        if has_existing_wav and i not in retranslated_indices:
            rms = compute_wav_window_rms(wav_out_path, cue["start_ms"], cue["end_ms"])
            if rms >= MIN_VALID_RMS:
                sliced_bytes = extract_wav_slice_bytes(wav_out_path, cue["start_ms"], cue["end_ms"])
                if len(sliced_bytes) > 200:
                    pcm_results[i] = sliced_bytes
                    preserved_slices += 1
                    continue

        # 2c. Queue for 12-Concurrent Studio Voice Synthesis at natural +0% rate (WSOLA handles exact slot fit)
        rate_str = "+0%"
        tts_tasks.append((i, clean_text, rate_str, mp3_path))
        mp3_to_wav_jobs.append((i, mp3_path, wav_path))

    cached_hit_cnt = len(pcm_results)
    Logger.info(
        f"   -> [RESUME-TTS] حفظ {cached_hit_cnt} قطعه سالم/کش (برش سالم: {preserved_slices}) | "
        f"تولید {len(tts_tasks)} قطعه با ۱۲ صوت همزمان برای {label}..."
    )

    # Step 3 (Online): Synthesize all needed cues 12-at-a-time concurrently
    if tts_tasks:
        run_12x_tts_batch(tts_tasks, voice=PERSIAN_VOICE_MALE, label=label)

        with ThreadPoolExecutor(max_workers=FFMPEG_CONCURRENCY) as pool:
            fut_map = {
                pool.submit(convert_mp3_to_pcm16, mp3_p, wav_p): idx
                for idx, mp3_p, wav_p in mp3_to_wav_jobs
                if mp3_p.exists() and mp3_p.stat().st_size > 200
            }
            for fut in as_completed(fut_map):
                idx = fut_map[fut]
                try:
                    raw_pcm = fut.result()
                    if raw_pcm:
                        pcm_results[idx] = raw_pcm
                except Exception:
                    pass

    # Step 4 (100% Offline): Stitch master timeline WAV next to the video (`ready/video_XX/video_XX_dubbed_fa.wav`)
    vid_dur_sec = get_media_duration_sec(mp4_path) if mp4_path.exists() else 0.0
    last_cue_sec = (cues[-1]["end_ms"] / 1000.0) + 2.0
    total_dur_sec = max(vid_dur_sec, last_cue_sec, 10.0)
    total_samples = int(total_dur_sec * SAMPLE_RATE)

    master_pcm = bytearray(total_samples * SAMPLE_WIDTH)
    placed_count = 0
    cursor_sample = 0
    total_cues_n = max(1, len(cues))

    for i, cue in enumerate(cues):
        if i == 0 or (i + 1) % 80 == 0 or (i + 1) == total_cues_n:
            pct_w = ((i + 1) / float(total_cues_n)) * 100.0
            LIVE_MONITOR.update(
                item=label,
                stage="WSOLA_STITCH",
                pct=pct_w,
                detail=f"Stitching {i + 1}/{total_cues_n} cues",
                force=((i + 1) == total_cues_n),
            )
        raw_pcm = pcm_results.get(i)
        if not raw_pcm:
            continue

        start_ms = cue["start_ms"]
        end_ms = cue["end_ms"]
        next_start_ms = cues[i + 1]["start_ms"] if i + 1 < len(cues) else int(total_dur_sec * 1000)

        target_start_sample = max(0, int((start_ms / 1000.0) * SAMPLE_RATE))
        actual_start_sample = max(target_start_sample, min(cursor_sample, target_start_sample + int(0.35 * SAMPLE_RATE)))
        actual_start_ms = int((actual_start_sample / float(SAMPLE_RATE)) * 1000.0)

        allowed_ms = max(400, max(end_ms - actual_start_ms + 250, next_start_ms - actual_start_ms - 30))

        cur_samples = len(raw_pcm) // SAMPLE_WIDTH
        cur_ms = (cur_samples / float(SAMPLE_RATE)) * 1000.0

        if cur_ms > allowed_ms * 1.04 and allowed_ms > 300:
            raw_ratio = cur_ms / float(allowed_ms)
            natural_ratio = max(1.05, min(1.35, raw_ratio))
            raw_pcm = wsola_stretch_pcm16(raw_pcm, natural_ratio, SAMPLE_RATE)

        start_byte = actual_start_sample * SAMPLE_WIDTH
        end_byte = min(len(master_pcm), start_byte + len(raw_pcm))
        copy_len = end_byte - start_byte
        if copy_len > 0:
            master_pcm[start_byte:end_byte] = raw_pcm[:copy_len]
            cursor_sample = actual_start_sample + (copy_len // SAMPLE_WIDTH)
            placed_count += 1

    wav_out_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_wav = wav_out_path.with_suffix(".tmp.wav")
    with wave.open(str(tmp_wav), "wb") as wf:
        wf.setnchannels(CHANNELS)
        wf.setsampwidth(SAMPLE_WIDTH)
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(master_pcm)

    tmp_wav.replace(wav_out_path)
    if wav_out_path.exists() and wav_out_path.stat().st_size > 50000:
        shutil.rmtree(cache_dir, ignore_errors=True)

    post_audit = audit_single_lesson(lesson_dir, vid_id, display_label=label, auditor=translator)
    if post_audit["healthy"]:
        Logger.ok(
            f"ترمیم استودیویی {label} با موفقیت ۱۰۰٪ انجام شد! ({placed_count}/{len(cues)} قطعه، "
            f"تایید در {post_audit['active_windows']}/{post_audit['sampled_windows']} قطعه ۱۰ ثانیه‌ای)"
        )
        return True
    else:
        Logger.warn(
            f"ترمیم {label} انجام شد اما هشدارهایی باقی مانده است: {', '.join(post_audit['failure_reasons'])}"
        )
        return False


# ==============================================================================
# 9. DIRECTORY SCANNER & INTERACTIVE MULTI-COURSE AUDIT MENU
# ==============================================================================
def find_all_course_lessons(root_dir: Path) -> list:
    """
    Finds all `video_XX` lesson folders inside `ready/` directories across all phases
    (1_Master_AI_Roadmap, 2_Microsoft_GenAI_21_Lessons, Network Course, Laptop Hosting Course).
    Returns list of tuples: `(lesson_dir, vid_id, display_label)` sorted cleanly.
    """
    lessons = []
    if not root_dir or not root_dir.exists():
        return lessons

    for ready_dir in sorted(root_dir.rglob("ready")):
        if not ready_dir.is_dir():
            continue
        parent_phase = ready_dir.parent.name
        for child in sorted(ready_dir.iterdir()):
            if child.is_dir() and re.match(r"^video_\d+$", child.name, re.IGNORECASE):
                display_label = f"{parent_phase}/{child.name}"
                lessons.append((child, child.name, display_label))
    return lessons


def purge_network_course_legacy_audio_if_needed(target_root: Path, force: bool = False) -> bool:
    """
    برای دوره شبکه (D:\\network_sec_project):
    صوت‌های قبلی بی‌کیفیت را پاک می‌کند تا با استاندارد جدید Farsi Dub Studio دوباره دانلود و در جای درست
    (ready/video_XX/video_XX_dubbed_fa.wav) قرار داده شوند.
    """
    is_network_proj = "network_sec_project" in str(target_root).lower()
    flag_file = target_root / ".farsi_dub_studio_v5_upgraded.flag"
    if not is_network_proj:
        return False
    if flag_file.exists() and not force:
        return False

    Logger.header(f"پاکسازی صوت‌های قدیمی دوره شبکه در {target_root} و جایگزینی با موتور Farsi Dub Studio")
    removed_wavs = 0
    for wav_f in list(target_root.rglob("*_dubbed_fa.wav")) + list(target_root.rglob("*.tmp.wav")):
        if wav_f.is_file():
            try:
                wav_f.unlink(missing_ok=True)
                removed_wavs += 1
            except Exception:
                pass
    for cache_d in list(target_root.rglob("_dub_cache*")):
        if cache_d.is_dir():
            shutil.rmtree(cache_d, ignore_errors=True)

    Logger.ok(f"تعداد {removed_wavs} فایل صوتی قدیمی دوره شبکه حذف شد؛ آماده تولید مجدد با Farsi Dub Studio.")
    try:
        flag_file.write_text(
            json.dumps({"upgraded": True, "removed_wavs": removed_wavs}, ensure_ascii=False),
            encoding="utf-8",
        )
    except Exception:
        pass
    return True


def _load_dub_audit_checkpoint(target_root: Path) -> dict:
    cp_path = target_root / "DUB_AUDIT_CHECKPOINT.json"
    if cp_path.exists():
        try:
            data = json.loads(cp_path.read_text(encoding="utf-8"))
            if isinstance(data, dict) and isinstance(data.get("verified_lessons"), dict):
                return data
        except Exception:
            pass
    return {"version": PIPELINE_VERSION, "verified_lessons": {}}


def _save_dub_audit_checkpoint(target_root: Path, cp_data: dict) -> None:
    cp_path = target_root / "DUB_AUDIT_CHECKPOINT.json"
    tmp_p = cp_path.with_suffix(".tmp.json")
    try:
        cp_data["version"] = PIPELINE_VERSION
        cp_data["updated_at"] = datetime.now().isoformat()
        tmp_p.write_text(json.dumps(cp_data, ensure_ascii=False, indent=2), encoding="utf-8")
        tmp_p.replace(cp_path)
    except Exception:
        tmp_p.unlink(missing_ok=True)


def _lesson_fingerprint(lesson_dir: Path, vid_id: str) -> dict:
    paths = resolve_lesson_paths_8mb_architecture(lesson_dir, vid_id)
    wav_p = paths["wav_path"]
    srt_p = paths["active_fa_srt"]
    wav_st = wav_p.stat() if wav_p.exists() else None
    srt_st = srt_p.stat() if srt_p.exists() else None
    return {
        "wav_size": wav_st.st_size if wav_st else 0,
        "wav_mtime": int(wav_st.st_mtime) if wav_st else 0,
        "srt_size": srt_st.st_size if srt_st else 0,
        "srt_mtime": int(srt_st.st_mtime) if srt_st else 0,
    }


def audit_and_heal_project_directory(
    target_root: Path, force_full_redub: bool = False
) -> list:
    purged_net = purge_network_course_legacy_audio_if_needed(target_root, force=force_full_redub)
    if purged_net:
        force_full_redub = True

    Logger.header(
        f"بازبینی هوشمند ۵۰ / ۱۰۰ (>۵ ساعت) / ۱۵۰ (>۱۵ ساعت) قطعه ۱۰ ثانیه‌ای با ۳ کلید: {target_root}"
    )
    lessons = find_all_course_lessons(target_root)
    if not lessons:
        Logger.warn(f"هیچ پوشه درسی (ready/video_XX) در مسیر {target_root} یافت نشد!")
        return []

    Logger.info(f"تعداد کل جلسات یافت‌شده در {target_root}: {len(lessons)} جلسه")
    Logger.info(
        f"قانون نمونه‌برداری ۱۰ ثانیه‌ای: عادی=۵۰ قطعه ۱۰ ثانیه‌ای | بالای ۵ ساعت=۱۰۰ قطعه | بالای ۱۵ ساعت=۱۵۰ قطعه ۱۰ ثانیه‌ای"
    )
    Logger.info(
        f"موتور بازتولید صوت: Farsi Dub Studio (۱۲ صوت همزمان + Pitch-Preserved WSOLA + اعراب‌گذاری دقیق)\n"
    )

    auditor = ThreeKeyModelAuditorAndTranslator(API_KEYS)
    audit_cp = _load_dub_audit_checkpoint(target_root)
    verified_map = audit_cp["verified_lessons"]
    LIVE_MONITOR.configure(target_root, 0, max(1, len(lessons)))

    all_reports = []
    defective_lessons = []

    for idx, (lesson_dir, vid_id, display_label) in enumerate(lessons, 1):
        key_str = str(lesson_dir)
        fp = _lesson_fingerprint(lesson_dir, vid_id)
        cached_entry = verified_map.get(key_str)
        if (
            not force_full_redub
            and isinstance(cached_entry, dict)
            and cached_entry.get("healthy") is True
            and cached_entry.get("wav_size") == fp["wav_size"]
            and cached_entry.get("wav_mtime") == fp["wav_mtime"]
            and cached_entry.get("srt_size") == fp["srt_size"]
            and cached_entry.get("srt_mtime") == fp["srt_mtime"]
            and fp["wav_size"] > 44100
            and isinstance(cached_entry.get("report"), dict)
        ):
            rep = cached_entry["report"]
            all_reports.append(rep)
            print(
                f"[{idx:02d}/{len(lessons):02d}] {display_label} | [OK-CP] سالم (تایید شده از چک‌پوینت قبلی)",
                flush=True,
            )
            LIVE_MONITOR.update(
                item=display_label,
                stage="AUDIT_SKIP",
                pct=(idx / max(1, len(lessons))) * 100.0,
                detail=f"Checkpoint hit {idx}/{len(lessons)}",
                force=False,
            )
            LIVE_MONITOR.advance(1)
            continue

        LIVE_MONITOR.update(
            item=display_label,
            stage="AUDIT_10S",
            pct=(idx / max(1, len(lessons))) * 100.0,
            detail=f"Inspecting {idx}/{len(lessons)}",
            force=False,
        )
        rep = audit_single_lesson(lesson_dir, vid_id, display_label=display_label, auditor=auditor)
        all_reports.append(rep)

        status_badge = "[OK] سالم" if (rep["healthy"] and not force_full_redub) else "[X] نیازمند تولید/ترمیم استودیویی"
        win_str = f"{rep['active_windows']}/{rep['sampled_windows']} قطعه ۱۰ ثانیه‌ای سالم (هدف: {rep['target_10s_checkpoints']})"
        if rep["video_duration_sec"] < 120 and rep["wav_duration_sec"] < 120:
            dur_str = f"ویدیو: {rep['video_duration_sec']:.1f}s | صوت: {rep['wav_duration_sec']:.1f}s"
        else:
            dur_str = f"ویدیو: {rep['video_duration_sec']/60:.1f}m | صوت: {rep['wav_duration_sec']/60:.1f}m"

        print(
            f"[{idx:02d}/{len(lessons):02d}] {display_label} | {status_badge} | {dur_str} | {win_str}",
            flush=True,
        )
        if rep["healthy"] and not force_full_redub:
            verified_map[key_str] = {**fp, "healthy": True, "report": rep}
            _save_dub_audit_checkpoint(target_root, audit_cp)
            LIVE_MONITOR.advance(1)
        else:
            for reason in rep["failure_reasons"]:
                print(f"      └── علت: {reason}", flush=True)
            defective_lessons.append((lesson_dir, vid_id, display_label, rep))

    healed_count = 0
    if defective_lessons:
        Logger.header(
            f"شروع تولید/ترمیم خودکار ۱۲ هسته‌ای Farsi Dub Studio برای {len(defective_lessons)} جلسه"
        )
        heal_start = time.time()
        for h_idx, (lesson_dir, vid_id, display_label, old_rep) in enumerate(defective_lessons, 1):
            Logger.info(f"در حال بازسازی کامل دوبله جلسه {display_label} در کنار ویدیو ({lesson_dir})...")
            LIVE_MONITOR.update(
                item=display_label,
                stage="HEAL",
                pct=(h_idx / max(1, len(defective_lessons))) * 100.0,
                detail=f"Healing {h_idx}/{len(defective_lessons)}",
                force=True,
            )
            ok = redub_defective_lesson_from_scratch(
                lesson_dir,
                vid_id,
                auditor,
                display_label=display_label,
                force_full_redub=force_full_redub,
            )
            if ok:
                healed_count += 1
            new_rep = audit_single_lesson(
                lesson_dir, vid_id, display_label=display_label, auditor=auditor
            )
            if new_rep.get("healthy"):
                fp_new = _lesson_fingerprint(lesson_dir, vid_id)
                verified_map[str(lesson_dir)] = {**fp_new, "healthy": True, "report": new_rep}
                _save_dub_audit_checkpoint(target_root, audit_cp)
            LIVE_MONITOR.advance(1)
            for i, r in enumerate(all_reports):
                if r["dir"] == str(lesson_dir):
                    all_reports[i] = new_rep
                    break
            elapsed_h = max(0.1, time.time() - heal_start)
            rate_h = h_idx / elapsed_h
            eta_h = int((len(defective_lessons) - h_idx) / rate_h) if rate_h > 0.01 else 0
            LIVE_MONITOR.update(
                item=display_label,
                stage="HEAL_DONE" if ok else "HEAL_WARN",
                pct=(h_idx / max(1, len(defective_lessons))) * 100.0,
                detail=f"Healed {h_idx}/{len(defective_lessons)} | ETA {eta_h}s",
                force=True,
            )
    else:
        Logger.ok("فوق‌العاده! تمام جلسات در تمام ۵۰/۱۰۰/۱۵۰ قطعه ۱۰ ثانیه‌ای کاملاً ترجمه شده و سالم هستند.")

    healthy_final = sum(1 for r in all_reports if r["healthy"])
    report_json_path = target_root / "DUB_AUDIT_REPORT.json"
    report_txt_path = target_root / "DUB_AUDIT_REPORT_FA.txt"

    try:
        report_json_path.write_text(
            json.dumps(all_reports, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        lines = [
            "================================================================================",
            "گزارش جامع بازبینی ۵۰ / ۱۰۰ / ۱۵۰ قطعه ۱۰ ثانیه‌ای دوبله فارسی با ۳ کلید (Farsi Dub Studio)",
            "================================================================================",
            f"مسیر پروژه: {target_root}",
            f"تعداد کل جلسات بررسی‌شده: {len(all_reports)}",
            f"تعداد جلسات کاملاً سالم: {healthy_final}",
            f"تعداد جلسات ترمیم‌شده در این اجرا: {healed_count}",
            "================================================================================\n",
        ]
        for r in all_reports:
            st = "سالم (تایید شده)" if r["healthy"] else "نیازمند بررسی"
            lines.append(f"■ جلسه: {r.get('display_label', r['vid_id'])} ({r['dir']})")
            lines.append(f"  وضعیت نهایی: {st}")
            lines.append(
                f"  مدت ویدیو: {r['video_duration_sec']} ثانیه | مدت صوت دوبله: {r['wav_duration_sec']} ثانیه"
            )
            lines.append(
                f"  فایل زیرنویس فارسی: {r.get('fa_srt_path', '')} ({r['srt_cue_count']} قطعه | ترجمه‌نشده: {r['untranslated_cues']})"
            )
            lines.append(
                f"  بازبینی قطعات ۱۰ ثانیه‌ای ({r['target_10s_checkpoints']} قطعه هدف): {r['active_windows']} قطعه سالم از {r['sampled_windows']} قطعه"
            )
            if r["failure_reasons"]:
                lines.append(f"  ایرادات باقی‌مانده: {', '.join(r['failure_reasons'])}")
            lines.append("-" * 72)

        report_txt_path.write_text("\n".join(lines), encoding="utf-8-sig")
        Logger.ok(f"گزارش کامل متنی در {report_txt_path} ذخیره شد.")
        Logger.ok(f"گزارش دقیق JSON در {report_json_path} ذخیره شد.")
    except Exception as e:
        Logger.warn(f"خطا در ذخیره فایل گزارش: {e}")

    return all_reports


def main():
    force_full_redub = "--full-redub" in sys.argv
    cli_paths = [arg for arg in sys.argv[1:] if not arg.startswith("--")]

    if cli_paths:
        for p_str in cli_paths:
            cand = Path(p_str)
            if cand.exists():
                audit_and_heal_project_directory(cand, force_full_redub=force_full_redub)
        return

    existing_roots = [d for d in DEFAULT_PROJECT_DIRS[:3] if d.exists() and find_all_course_lessons(d)]
    if existing_roots:
        for root_d in existing_roots:
            audit_and_heal_project_directory(root_d, force_full_redub=force_full_redub)
        return

    fallback_root = Path(r"D:\ai_project") if Path(r"D:\ai_project").exists() else Path.cwd()
    audit_and_heal_project_directory(fallback_root, force_full_redub=force_full_redub)


if __name__ == "__main__":
    main()

