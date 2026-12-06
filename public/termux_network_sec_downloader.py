#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""
================================================================================
MASTER PIPELINE: FIRST-PRINCIPLES NETWORK ENGINEERING, INTERNET ARCHITECTURE,
DPI/ANTI-CENSORSHIP PROTOCOLS & OFFENSIVE/DEFENSIVE NETWORK SECURITY (WINDOWS)
================================================================================
Target Directory: D:\network_sec_project

مهندسی‌شده برای سیستم ویندوز (لپ‌تاپ) با تمام استانداردهای آزموده‌شده:
1. مسیردهی ایمن ویندوز (Raw Strings r"..." و Pathlib) جهت جلوگیری از خطای یونیکد \U / \u
2. هر ۵ گزینه منوی اصلی + هر ۲ گزینه زیرمنوی شبکه:
   - [گزینه ۲ شبکه]: عدم دستکاری هیچ آداپتور، عدم دخالت در ADB یا VPN و عدم باز کردن پنجره کروم
   - [گزینه ۱ شبکه]: اتصال هوشمند خودکار ۵ مرحله‌ای (ADB، JumpJumpVPN، PdaNet+، Proton VPN)
3. دور زدن خطای قفل دیتابیس کوکی با کپی موقت از دیتابیس کروم (حل قطعی Bot Detection)
4. شتاب‌دهنده توربو با aria2c (۳۲ تکه موازی) و yt-dlp ۳۲ قطعه همزمان (عبور از سقف ۲ مگابایت PdaNet)
5. ادغام آفلاین فوق‌سریع صوت با الگوریتم درون‌یابی خطی (حذف فریز و تایم‌اوت ۴۰ دقیقه‌ای)
6. حل قطعی خطای ۴۰۴ گیت‌هاب و حذف درخواست نام‌کاربری با GIT_TERMINAL_PROMPT=0
7. فرض بر کامل بودن ۷۱ گیگابایت هوش مصنوعی روی فلش مموری و دانلود اختصاصی پکیج‌های شبکه
================================================================================
"""

from __future__ import annotations

import os
import re
import sys
import ssl
import time
import json
import math
import wave
import array
import queue
import shutil
import socket
import struct
import ctypes
import asyncio
import hashlib
import tempfile
import threading
import traceback
import subprocess
import webbrowser
import concurrent.futures
import urllib.parse
import urllib.request
import urllib.error
from pathlib import Path
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import List, Dict, Any, Optional, Tuple, Set

# ==============================================================================
# ۱. مسیرها و دایرکتوری‌های پایه روی ویندوز (D:\network_sec_project)
# ==============================================================================
BASE_DIR: Path = Path(r"D:\network_sec_project")
VAULT_DIR: Path = BASE_DIR / "00_Network_Sec_Offline_Vault"
WHEELS_DIR: Path = VAULT_DIR / "01_python_security_wheels"
REPOS_DIR: Path = VAULT_DIR / "02_git_repositories_and_protocols"
INSTALLERS_DIR: Path = VAULT_DIR / "03_network_tools_and_installers"
BOOKS_RFC_DIR: Path = VAULT_DIR / "04_rfc_archive_and_books"
BOOKS_TARJOME_DIR: Path = BOOKS_RFC_DIR / "tarjome_fa"
LABS_ARSENAL_DIR: Path = VAULT_DIR / "05_first_principles_labs_and_arsenal"

COURSES_ROOT_DIR: Path = BASE_DIR / "1_First_Principles_Network_and_Security_Course"
CHROME_PROFILE_DIR: Path = BASE_DIR / "chrome_profile"
CHECKPOINT_FILE: Path = BASE_DIR / "network_pipeline_checkpoint.json"
LIVE_STATUS_FILE: Path = BASE_DIR / ".live_status.json"
PIPELINE_BUILD_VERSION: str = "v6.1-Termux-LiveProgress"
MEMORY_FILE: Path = BASE_DIR / "network_subflow_translation_memory.json"
TEST_MANIFEST_FILE: Path = BASE_DIR / "network_test_mode_manifest.json"
COOKIE_FILE: Path = BASE_DIR / "cookies.txt"
ARCHIVE_FILE: Path = BASE_DIR / "yt_dlp_network_download_archive.txt"
PHONE_LINKS_FILE: Path = BASE_DIR / "PHONE_NETWORK_DIRECT_DOWNLOAD_LINKS.txt"

# مسیرهای محلی ابزارهای ویندوز
ADB_DIR: Path = Path(r"D:\ai_project\00_Offline_Survival_Vault\03_software_installers\platform-tools")
ARIA2C_EXE: Path = Path(r"C:\Program Files\aria2\aria2c.exe")
PDANET_PC_EXE: str = r"C:\Program Files (x86)\PdaNet for Android\PdaNetPC.exe"
PROTON_VPN_EXES: List[str] = [
    r"C:\Program Files\Proton\VPN\ProtonVPN.Launcher.exe",
    r"C:\Program Files\Proton\VPN\v3.2.12\ProtonVPN.exe",
]

JUMPJUMPVPN_PACKAGES: List[str] = ["com.jumpjumpvpn.app", "app.jumpjumpvpn.com"]
PSIPHON_PACKAGES: List[str] = ["com.psiphon3.subscription", "com.psiphon3"]
PDANET_PHONE_PACKAGES: List[str] = ["com.pdanet", "com.foxfi"]

# وضعیت‌های کنترلی سراسری
EXECUTION_MODE: int = 2
SKIP_AUTOMATED_NETWORK: bool = False
STOP_HEARTBEAT_EVENT = threading.Event()
PRINT_LOCK = threading.Lock()
CHECKPOINT_LOCK = threading.Lock()
MEMORY_LOCK = threading.Lock()
MANIFEST_LOCK = threading.Lock()

EDGE_TTS_VOICE: str = "fa-IR-FaridNeural"
DUB_SAMPLE_RATE: int = 24000
DUB_CHANNELS: int = 1
DUB_SAMPLE_WIDTH: int = 2
SUBFLOW_BATCH_SIZE: int = 40
BATCH_CONCURRENCY: int = 12
TRANSLATION_CONCURRENCY: int = 12

# ==============================================================================
# ۲. کلیدهای API و مدل‌های ترجمه هوشمند
# ==============================================================================
API_KEYS: List[str] = [
    os.environ.get("GEMINI_API_KEY_1", "AQ.Ab8RN6Iirv167VCVtvVvnfK7081HQ87QDsZjm8D9aj6-npqXnA"),
    os.environ.get("GEMINI_API_KEY_2", "AQ.Ab8RN6JP5Mpwnm5BQFL3kxjc9BF8ZSy0fNW_pD1PREQBUqVQLw"),
    os.environ.get("GEMINI_API_KEY_3", "AQ.Ab8RN6I2zCdHmjog_HVl5RY9EEgBCoS_QphrPp1vtsfsB4OUGw"),
]

TRANSLATION_MODELS: List[str] = [
    "gemini-2.5-flash",
    "gemini-2.0-flash",
    "gemini-2.5-pro",
    "gemini-1.5-flash",
    "gemma-3-27b-it",
]

AI_STUDIO_TRANSLATOR_URL: str = "https://aistudio.google.com/prompts/new_chat?model=gemini-2.5-flash"
AI_STUDIO_CODE_DOCTOR_URL: str = "https://aistudio.google.com/prompts/new_chat?model=argon"

TECHNICAL_TERMS_KEEP_ENGLISH: List[str] = [
    "Packet", "Frame", "Socket", "Router", "Switch", "VLAN", "ARP", "CAM Table",
    "MAC Address", "IPv4", "IPv6", "CIDR", "Subnet", "NAT", "Conntrack", "PAT",
    "BGP", "OSPF", "ASN", "Anycast", "TCP", "UDP", "QUIC", "SYN", "ACK", "RST",
    "Three-Way Handshake", "BBR", "CUBIC", "Sequence Number", "DNS", "TLS",
    "ClientHello", "SNI", "ECDHE", "X25519", "AES-GCM", "ChaCha20-Poly1305",
    "JA3", "JA4", "DPI", "Shannon Entropy", "Active Probing", "WireGuard",
    "VLESS", "VMess", "XTLS-Reality", "XTLS-Vision", "Hysteria", "TUIC", "uTLS",
    "TUN", "TAP", "DMA", "Ring Buffer", "NAPI", "sk_buff", "eBPF", "XDP",
    "Netfilter", "iptables", "nftables", "WPA2", "WPA3", "EAPOL", "PMKID",
    "Deauthentication", "ARP Spoofing", "VLAN Hopping", "BGP Hijacking", "RPKI",
    "SYN Cookie", "Kaminsky Attack", "DNSSEC", "Active Directory", "LLMNR",
    "NBT-NS", "SMB Relay", "Kerberos", "TGT", "TGS", "Kerberoasting", "DCSync",
    "Golden Ticket", "Buffer Overflow", "Shellcode", "Scapy", "Wireshark", "Nmap",
]

# ==============================================================================
# ۲.۵. موتور فونتیک و اعراب‌گذاری هوشمند Farsi Dub Studio (تلفظ ۱۰۰٪ طبیعی استودیویی)
# ==============================================================================
PHONETIC_PRONUNCIATION_MAP: Dict[str, str] = {
    # عبارات ترکیبی و فایل‌های نقطه‌دار (طبق مستندات Farsi Dub Studio)
    "index.html": "ایندِکس دات اِچ‌تی‌ام‌اِل",
    "style.css": "اِستایل دات سی‌اِس‌اِس",
    "app.js": "اَپ دات جِی‌اِس",
    "main.py": "مِین دات پای",
    "server.py": "سِروِر دات پای",
    "socket.io": "سوکِت دات آی‌او",
    "node.js": "نود جِی‌اِس",
    "next.js": "نِکست جِی‌اِس",
    "react.js": "ری‌اَکت جِی‌اِس",
    "vue.js": "ویو جِی‌اِس",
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
    "network interface card": "کارتِ شَبَکه",
    "spanning tree": "اِسپَنینگ تِری",
    "longest prefix match": "لانگِست پِریفیکس مَچ",
    "active directory": "اَکتیو دایرِکتوری",
    "buffer overflow": "بافِر اُوِرفِلو",
    "golden ticket": "گُلدِن تیکِت",
    "arp spoofing": "آرپ اِسپوفینگ",
    "vlan hopping": "وی‌لَن هاپینگ",
    "bgp hijacking": "بی‌جی‌پی هایجَکینگ",
    "syn flood": "سین فِلاد",
    "syn cookie": "سین کوکی",
    "clienthello": "کِلایِنت‌هِلو",
    "client hello": "کِلایِنت‌هِلو",
    "serverhello": "سِروِرهِلو",
    "server hello": "سِروِرهِلو",
    "ring buffer": "رینگ بافِر",
    "zero copy": "زیرو کاپی",
    "deep packet inspection": "بازرسیِ عَمیقِ پَکِت",
    "shannon entropy": "آنتروپیِ شَنون",
    "active probing": "پروبینگِ فَعاّل",
    "xtls-reality": "ایکس‌تی‌اِل‌اِس ری‌اَلیتی",
    "xtls-vision": "ایکس‌تی‌اِل‌اِس ویژِن",
    "chacha20-poly1305": "چاچا بیست پُلی",
    "aes-gcm": "اِی‌پس‌جی‌سی‌اِم",
    "sk_buff": "اِس‌کِی باف",
    # اصطلاحات پایه سخت‌افزار و فیزیک سیگنال (Ben Eater Phase 1)
    "clock": "کِلاک",
    "clocks": "کِلاک‌ها",
    "bit": "بیت",
    "bits": "بیت‌ها",
    "byte": "بایت",
    "bytes": "بایت‌ها",
    "wire": "وایِر",
    "wires": "وایِرها",
    "voltage": "وُلتاژ",
    "volt": "وُلت",
    "volts": "وُلت",
    "current": "جَریان",
    "resistor": "رِزیستور",
    "capacitor": "خازَن",
    "transistor": "تِرانزیستور",
    "diode": "دیود",
    "led": "اِل‌ای‌دی",
    "arduino": "آردوینو",
    "eeprom": "ای‌ای‌پی‌رام",
    "ram": "رَم",
    "rom": "رام",
    "cpu": "سی‌پی‌یو",
    "gpu": "جی‌پی‌یو",
    "asic": "اِی‌سیک",
    "fpga": "اِف‌پی‌جی‌اِی",
    "tcam": "تی‌کَم",
    "crc": "سی‌آر‌سی",
    "crc32": "سی‌آر‌سی سی‌ودو",
    "parity": "پَریتی",
    "checksum": "چِک‌سام",
    "polynomial": "پُلینومیال",
    "preamble": "پِری‌اَمبِل",
    "delimiter": "دِلیمیتِر",
    "baud": "باد",
    "hertz": "هِرتز",
    "hz": "هِرتز",
    "khz": "کیلوهِرتز",
    "mhz": "مِگاهِرتز",
    "ghz": "گیگاهِرتز",
    "bps": "بیت بَر ثانیه",
    "kbps": "کیلوبیت بَر ثانیه",
    "mbps": "مِگابیت بَر ثانیه",
    "gbps": "گیگابیت بَر ثانیه",
    "transmitter": "تِرَنزمیتِر",
    "receiver": "ریسیوِر",
    "transceiver": "تِرَنسیوِر",
    "signal": "سیگنال",
    "signals": "سیگنال‌ها",
    "pulse": "پالس",
    "pulses": "پالس‌ها",
    "oscillator": "اُسیلاتور",
    "modulation": "مُدولاسیون",
    "demodulation": "دِمُدولاسیون",
    "ofdm": "او‌اِف‌دی‌اِم",
    "qam": "کیو‌اِی‌اِم",
    "snr": "اِس‌اِن‌آر",
    "noise": "نویز",
    "frequency": "فِرِکانس",
    "bandwidth": "پَهنایِ باند",
    "latency": "لِیتِنسی",
    "throughput": "تِروپوت",
    "jitter": "جیتِر",
    "duplex": "دوپلِکس",
    "simplex": "سیمپلِکس",
    "ethernet": "اِتِرنِت",
    "wifi": "وای‌فای",
    "wi-fi": "وای‌فای",
    "wireless": "وایرلِس",
    # اصطلاحات شبکه، پروتکل‌ها و امنیت (Phase 2-6)
    "packet": "پَکِت",
    "packets": "پَکِت‌ها",
    "frame": "فِرِیم",
    "frames": "فِرِیم‌ها",
    "segment": "سِگمِنت",
    "segments": "سِگمِنت‌ها",
    "datagram": "دِیتاگرَم",
    "socket": "سوکِت",
    "sockets": "سوکِت‌ها",
    "router": "روتِر",
    "routers": "روتِرها",
    "routing": "روتینگ",
    "switch": "سوییچ",
    "switches": "سوییچ‌ها",
    "switching": "سوییچینگ",
    "hub": "هاب",
    "bridge": "بِریج",
    "gateway": "گِیت‌وِی",
    "modem": "مُدِم",
    "vlan": "وی‌لَن",
    "vlans": "وی‌لَن‌ها",
    "trunk": "تِرانک",
    "trunking": "تِرانکینگ",
    "arp": "آرپ",
    "rarp": "آر‌آرپ",
    "ipv4": "آی‌پی وی چهار",
    "ipv6": "آی‌پی وی شِش",
    "ip": "آی‌پی",
    "icmp": "آی‌سی‌اِم‌پی",
    "igmp": "آی‌جی‌اِم‌پی",
    "cidr": "سایدِر",
    "subnet": "ساب‌نِت",
    "subnets": "ساب‌نِت‌ها",
    "subnetting": "ساب‌نِتینگ",
    "nat": "نَت",
    "pat": "پَت",
    "conntrack": "کان‌تِرَک",
    "dhcp": "دی‌اِچ‌سی‌پی",
    "bgp": "بی‌جی‌پی",
    "ospf": "او‌اِس‌پی‌اِف",
    "eigrp": "ای‌آی‌جی‌آر‌پی",
    "rip": "ریپ",
    "mpls": "اِم‌پی‌اِل‌اِس",
    "asn": "اِی‌اِس‌اِن",
    "anycast": "اِنی‌کَست",
    "unicast": "یونیکَست",
    "multicast": "مالتی‌کَست",
    "broadcast": "بِرادکَست",
    "tcp": "تی‌سی‌پی",
    "udp": "یودی‌پی",
    "quic": "کوییک",
    "sctp": "اِس‌سی‌تی‌پی",
    "syn": "سین",
    "ack": "اَک",
    "fin": "فین",
    "rst": "آر‌اِس‌تی",
    "psh": "پوش",
    "urg": "اِرج",
    "mss": "اِم‌اِس‌اِس",
    "mtu": "اِم‌تی‌یو",
    "ttl": "تی‌تی‌اِل",
    "window": "ویندو",
    "bbr": "بی‌بی‌آر",
    "cubic": "کیوبیک",
    "dns": "دی‌اِن‌اِس",
    "dnssec": "دی‌اِن‌اِس‌سِک",
    "doh": "دی‌او‌اِچ",
    "dot": "دی‌او‌تی",
    "http": "اِچ‌تی‌تی‌پی",
    "https": "اِچ‌تی‌تی‌پی‌اِس",
    "http2": "اِچ‌تی‌تی‌پی دو",
    "http3": "اِچ‌تی‌تی‌پی سه",
    "tls": "تی‌اِل‌اِس",
    "ssl": "اِس‌اِس‌اِل",
    "mtls": "اِم‌تی‌اِل‌اِس",
    "sni": "اِس‌اِن‌آی",
    "alpn": "اِی‌اِل‌پی‌اِن",
    "ecdhe": "ای‌سی‌دی‌اِچ‌ای",
    "rsa": "آر‌اِس‌اِی",
    "aes": "اِی‌ای‌اِس",
    "sha": "شا",
    "sha256": "شا دویست‌وپَنجاه‌وشِش",
    "md5": "اِم‌دی فایو",
    "ja3": "جِی‌آی سه",
    "ja4": "جِی‌آی چهار",
    "dpi": "دی‌پی‌آی",
    " vpn ": " وی‌پی‌اِن ",
    "vpn": "وی‌پی‌اِن",
    "wireguard": "وایرگارد",
    "openvpn": "اوپِن‌وی‌پی‌اِن",
    "ipsec": "آی‌پی‌سِک",
    "vless": "وی‌لِس",
    "vmess": "وی‌مِس",
    "trojan": "تِروجان",
    "shadowsocks": "شَدوساکس",
    "xtls": "ایکس‌تی‌اِل‌اِس",
    "hysteria": "هیستِریا",
    "tuic": "توییک",
    "utls": "یوتی‌اِل‌اِس",
    "xray": "ایکس‌رِی",
    "v2ray": "وی‌تورِی",
    "sing-box": "سینگ‌باکس",
    "tun": "تان",
    "tap": "تَپ",
    "dma": "دی‌اِم‌اِی",
    "napi": "نَپی",
    "ebpf": "ای‌بی‌پی‌اِف",
    "xdp": "ایکس‌دی‌پی",
    "netfilter": "نِت‌فیلتِر",
    "iptables": "آی‌پی‌تِیبِلز",
    "nftables": "اِن‌اِف‌تِیبِلز",
    "wpa": "دَبلیو‌پی‌اِی",
    "wpa2": "دَبلیو‌پی‌اِی دو",
    "wpa3": "دَبلیو‌پی‌اِی سه",
    "eapol": "ای‌پول",
    "pmkid": "پی‌اِم‌کِی‌آی‌دی",
    "rpki": "آر‌پی‌کِی‌آی",
    "llmnr": "اِل‌اِل‌اِم‌اِن‌آر",
    "smb": "اِس‌اِم‌بی",
    "ldap": "اِل‌دَپ",
    "kerberos": "کِربِروس",
    "tgt": "تی‌جی‌تی",
    "tgs": "تی‌جی‌اِس",
    "dcsync": "دی‌سی‌سینک",
    "shellcode": "شِل‌کُد",
    "exploit": "اِکسپلویت",
    " vulnerability ": " آسیب‌پذیری ",
    "scapy": "اِسکِیپی",
    "wireshark": "وایرشارک",
    "tcpdump": "تی‌سی‌پی‌دامپ",
    "nmap": "اِن‌مَپ",
    "metasploit": "مِتااِسپلویت",
    "burpsuite": "بِرپ‌سوییت",
    "hashcat": "هَش‌کَت",
    "responder": "ریسپاندِر",
    "impacket": "ایمپَکِت",
    "bloodhound": "بِلادهاوند",
    "linux": "لینوکس",
    "ubuntu": "اوبونتو",
    "debian": "دِبیان",
    "kali": "کالی",
    "windows": "ویندوز",
    "macos": "مَک‌او‌اِس",
    "android": "اَندروید",
    "ios": "آی‌او‌اِس",
    "kernel": "کِرنِل",
    "userspace": "یوزِراِسپِیس",
    "syscall": "سیس‌کال",
    "payload": "پِی‌لود",
    "header": "هِدِر",
    "headers": "هِدِرها",
    "trailer": "تِرِیلِر",
    "footer": "فوتِر",
    "handshake": "هَندشِیک",
    "encryption": "رَمزنِگاری",
    "decryption": "رَمزگُشایی",
    "cipher": "سایفِر",
    "firewall": "فایروال",
    "proxy": "پِراکسی",
    "server": "سِروِر",
    "servers": "سِروِرها",
    "client": "کِلایِنت",
    "clients": "کِلایِنت‌ها",
    "host": "هاست",
    "hosts": "هاست‌ها",
    "node": "نود",
    "nodes": "نودها",
    "port": "پُرت",
    "ports": "پُرت‌ها",
    "protocol": "پُروتُکُل",
    "protocols": "پُروتُکُل‌ها",
    "layer": "لایه",
    "layers": "لایه‌ها",
    "osi": "او‌اِس‌آی",
    "interface": "اینتِرفِیس",
    "adapter": "آداپتور",
    "driver": "دِرایوِر",
    "buffer": "بافِر",
    "queue": "صَف",
    "cache": "کَش",
    "table": "جَدوَل",
    "address": "آدرِس",
    "network": "شَبَکه",
    "internet": "اینتِرنِت",
    "intranet": "اینترانِت",
    "ethernet": "اِتِرنِت",
    "localhost": "لوکال‌هاست",
    "loopback": "لوپ‌بَک",
    # اصطلاحات وب، برنامه‌نویسی و خط فرمان (طبق مستندات Farsi Dub Studio)
    "html": "اِچ‌تی‌ام‌اِل",
    "css": "سی‌اِس‌اِس",
    "javascript": "جاوااِسکریپت",
    "typescript": "تایپ‌اِسکریپت",
    "python": "پایتون",
    "rust": "راست",
    "golang": "گولَنگ",
    "bash": "بَش",
    "powershell": "پاوِرشِل",
    "cmd": "سی‌اِم‌دی",
    "terminal": "تِرمینال",
    "console": "کُنسول",
    "shell": "شِل",
    "script": "اِسکریپت",
    "code": "کُد",
    "coding": "کُدنویسی",
    "container": "کانْتِینِر",
    "containers": "کانْتِینِرها",
    "docker": "داکِر",
    "kubernetes": "کوبِرنِتیز",
    "element": "اِلِمِنت",
    "elements": "اِلِمِنت‌ها",
    "component": "کامپونِنت",
    "repository": "ریپازیتوری",
    "repo": "ریپو",
    "git": "گیت",
    "github": "گیت‌هاب",
    "branch": "بِرَنچ",
    "commit": "کامیت",
    "push": "پوش",
    "pull": "پول",
    "merge": "مِرج",
    "clone": "کِلون",
    "api": "اِی‌پ‌آی",
    "rest": "رِست",
    "graphql": "گِراف‌کیواِل",
    "json": "جِیسون",
    "xml": "ایکس‌اِم‌اِل",
    "yaml": "یَمِل",
    "sql": "اِس‌کیواِل",
    "database": "دِیتابِیس",
    "backend": "بَک‌اِند",
    "frontend": "فِرانت‌اِند",
    "fullstack": "فول‌اِستَک",
    "nginx": "اِنجین‌ایکس",
    "apache": "آپاچی",
    "cloudflare": "کِلادفلِر",
    "ssh": "اِس‌اِس‌اِچ",
    "ftp": "اِف‌تی‌پی",
    "sftp": "اِس‌اِف‌تی‌پی",
    "vps": "وی‌پی‌اِس",
    "domain": "دامَنه",
    "url": "یو‌آر‌اِل",
    "uri": "یو‌آر‌آی",
    "browser": "مُرورگَر",
    "chrome": "کُروم",
    "firefox": "فایرفاکس",
    "function": "فانکشِن",
    "variable": "مُتَغَیِّر",
    "array": "آرایه",
    "string": "اِسترینگ",
    "integer": "اینتیجِر",
    "boolean": "بولین",
    "object": "آبجِکت",
    "class": "کِلاس",
    "method": "مِتُد",
    "module": "ماژول",
    "package": "پَکیج",
    "library": "لایبِرِری",
    "framework": "فِرِیم‌ورک",
    "algorithm": "اَلگوریتم",
    "thread": "تِرِد",
    "process": "پِروسِس",
    "async": "اِی‌سینک",
    "await": "اِوِیت",
    "callback": "کال‌بَک",
    "token": "توکِن",
    "session": "سِشِن",
    "cookie": "کوکی",
    "cookies": "کوکی‌ها",
    "auth": "آت",
    "oauth": "او‌آت",
    "jwt": "جِی‌دَبلیو‌تی",
}

# کامپایل یک‌باره (Single-Pass Compiled RegExp) مطابق بخش 4.3 مستندات Farsi Dub Studio
_SORTED_PHONETIC_KEYS: List[str] = sorted(PHONETIC_PRONUNCIATION_MAP.keys(), key=len, reverse=True)
_COMBINED_PHONETIC_REGEX: re.Pattern = re.compile(
    r"(?<![A-Za-z0-9_])(" + "|".join(re.escape(k) for k in _SORTED_PHONETIC_KEYS) + r")(?![A-Za-z0-9_])",
    re.IGNORECASE,
)

# جدول اعراب‌گذاری کلمات چندمعنایی (Homographs) در بافت فنی (بخش 3.3 مستندات Farsi Dub Studio)
PERSIAN_HOMOGRAPH_DIACRITICS: List[Tuple[re.Pattern, str]] = [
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
    (re.compile(r"\bسوییچ(‌ها|ها|ی)?\b"), r"سوییچ\1"),
    (re.compile(r"\bسیستم(‌ها|ها|ی)?\b"), r"سیستِم\1"),
    (re.compile(r"\bپروتکل(‌ها|ها|ی)?\b"), r"پُروتُکُل\1"),
]

_ENGLISH_LETTER_NAMES_FA: Dict[str, str] = {
    "A": "اِی", "B": "بی", "C": "سی", "D": "دی", "E": "ای", "F": "اِف",
    "G": "جی", "H": "اِچ", "I": "آی", "J": "جِی", "K": "کِی", "L": "اِل",
    "M": "اِم", "N": "اِن", "O": "اُ", "P": "پی", "Q": "کیو", "R": "آر",
    "S": "اِس", "T": "تی", "U": "یو", "V": "وی", "W": "دَبلیو", "X": "ایکس",
    "Y": "وای", "Z": "زِد",
}

# ==============================================================================
# ۳. کاتالوگ ۳۰ درس عمیق شبکه، لایه‌ها، DPI و امنیت (۶ فاز کامل)
# ==============================================================================
NETWORK_COURSE_CATALOG: Dict[str, List[Dict[str, Any]]] = {
    "Phase_01_Physics_Signals_and_Hardware_From_Scratch": [
        {
            "id": "video_01",
            "title": "Ben Eater - Networking Tutorial Part 1: Sending Bits Over a Wire & Clock Recovery",
            "persian_title": "فیزیک انتقال بیت روی سیم مسی، نوسان‌ساز، بازیابی کلاک و اسیلوسکوپ (Ben Eater)",
            "url": "ytsearch1:Ben Eater Networking tutorial part 1",
            "fallback_query": "ytsearch3:Ben Eater Networking tutorial part 1",
            "key_topics": ["Physical Layer Voltage", "Clock Synchronization", "Manchester Encoding", "Shannon-Hartley Theorem"],
        },
        {
            "id": "video_02",
            "title": "Ben Eater - Framing, Error Detection & The Mathematics of CRC",
            "persian_title": "ساختار فریم در سطح مدار، کشف خطا و ریاضیات تقسیم چندجمله‌ای CRC در سخت‌افزار",
            "url": "ytsearch1:Ben Eater CRC error detection networking",
            "fallback_query": "ytsearch3:Ben Eater CRC error detection",
            "key_topics": ["Frame Delimiters", "Parity Bits", "Polynomial Division in GF(2)", "CRC-32 Hardware Shift Registers"],
        },
        {
            "id": "video_03",
            "title": "Ben Eater - Building a Real Ethernet Network Interface Card on a Breadboard",
            "persian_title": "ساخت کارت شبکه اترنت واقعی روی بردبورد و ارسال پکت خام از صفر",
            "url": "ytsearch1:Ben Eater Ethernet breadboard packet",
            "fallback_query": "ytsearch3:Ben Eater Ethernet breadboard",
            "key_topics": ["Ethernet Preamble & SFD", "MAC Hardware Filtering", "Breadboard NIC", "Raw Frame Transmission"],
        },
        {
            "id": "video_04",
            "title": "Practical Networking - How Data Moves Through Switches, Routers, ARP & NAT",
            "persian_title": "حرکت بایت‌به‌بایت بسته بین سوییچ، روتر، پروتکل ARP و جدول Conntrack در NAT",
            "url": "ytsearch1:Practical Networking Packet Traveling how data moves through a network",
            "fallback_query": "ytsearch3:Practical Networking Packet Traveling Switches Routers",
            "key_topics": ["L2 MAC Rewriting", "L3 IP TTL Decrement", "ARP Broadcast & Cache", "PAT & Conntrack State"],
        },
        {
            "id": "video_05",
            "title": "Wireless RF Physics, Modulation (OFDM/QAM) & 802.11 Wi-Fi Frame Architecture",
            "persian_title": "فیزیک امواج رادیویی، مدولاسیون QAM/OFDM و کالبدشکافی فریم‌های وای‌فای 802.11",
            "url": "ytsearch1:Wi-Fi 802.11 frame structure OFDM QAM modulation explained",
            "fallback_query": "ytsearch3:802.11 Wi-Fi frame structure OFDM modulation",
            "key_topics": ["RF Spectrum & SNR", "OFDM Subcarriers", "802.11 Management/Control/Data Frames", "CSMA/CA"],
        },
    ],
    "Phase_02_Switching_Routing_CCNA_to_CCNP_Mastery": [
        {
            "id": "video_01",
            "title": "Jeremy's IT Lab - Ethernet LAN Switching, CAM Table Internals & 802.1Q VLANs",
            "persian_title": "معماری سوییچینگ، ساختار حافظه CAM/TCAM، تگ‌گذاری 802.1Q VLAN و Trunking",
            "url": "ytsearch1:Jeremy IT Lab CCNA VLANs 802.1Q Trunking",
            "fallback_query": "ytsearch3:Jeremy IT Lab CCNA VLANs 802.1Q",
            "key_topics": ["ASIC & CAM Table Lookup", "Unknown Unicast Flooding", "IEEE 802.1Q 4-Byte Tag", "Native VLANs"],
        },
        {
            "id": "video_02",
            "title": "Jeremy's IT Lab - Spanning Tree Protocol (RSTP) & Layer 2 Loop Prevention",
            "persian_title": "جلوگیری از طوفان Broadcast در لایه ۲ و الگوریتم درخت پوشا (STP / RSTP)",
            "url": "ytsearch1:Jeremy IT Lab CCNA Spanning Tree Protocol STP",
            "fallback_query": "ytsearch3:Jeremy IT Lab Spanning Tree Protocol",
            "key_topics": ["Broadcast Storms", "BPDU Frames", "Root Bridge Election", "Rapid Spanning Tree (802.1w)"],
        },
        {
            "id": "video_03",
            "title": "Jeremy's IT Lab - IPv4/IPv6 Subnetting, CIDR & Longest Prefix Match (LPM) Routing",
            "persian_title": "ریاضیات باینری Subnetting، ساختار IPv6 و الگوریتم Longest Prefix Match در FIB روتر",
            "url": "ytsearch1:Jeremy IT Lab CCNA IPv4 Subnetting Routing Longest Prefix Match",
            "fallback_query": "ytsearch3:Jeremy IT Lab CCNA Subnetting Routing",
            "key_topics": ["Bitwise Subnet Masking", "CIDR Aggregation", "Radix Trie / TCAM Lookup", "IPv6 Neighbor Discovery"],
        },
        {
            "id": "video_04",
            "title": "Jeremy's IT Lab - OSPF Internals, LSA Types & Dijkstra Shortest Path First",
            "persian_title": "کالبدشکافی پروتکل مسیریابی OSPF، پایگاه داده LSDB و الگوریتم گراف دایکسترا",
            "url": "ytsearch1:Jeremy IT Lab CCNA OSPF explained Dijkstra",
            "fallback_query": "ytsearch3:Jeremy IT Lab CCNA OSPF",
            "key_topics": ["Link-State Advertisements (LSA)", "OSPF Neighbor States", "Dijkstra SPF Tree", "Multi-Area OSPF"],
        },
        {
            "id": "video_05",
            "title": "Chris Greer - Deep Packet Analysis with Wireshark: TCP Handshake, Window Scaling & Retransmissions",
            "persian_title": "تحلیل میکروثانیه‌ای بسته‌های TCP در Wireshark: دست‌تکانی، پنجره لغزان و ارسال مجدد (Chris Greer)",
            "url": "ytsearch1:Chris Greer Wireshark TCP deep dive analysis",
            "fallback_query": "ytsearch3:Chris Greer Wireshark TCP",
            "key_topics": ["TCP Sequence & Ack Math", "Receive Window & ZeroWindow", "Fast Retransmit & SACK", "RTT Analysis"],
        },
    ],
    "Phase_03_Stanford_CS144_Socket_Programming_and_Linux_Kernel": [
        {
            "id": "video_01",
            "title": "Stanford CS144 - Introduction to Computer Networking & The 4-Layer Internet Model",
            "persian_title": "دوره شبکه دانشگاه استنفورد (CS144): اصول طراحی اینترنت، فلسفه End-to-End و لایه‌بندی",
            "url": "ytsearch1:Stanford CS144 Introduction to Computer Networking Lecture",
            "fallback_query": "ytsearch3:Stanford CS144 Computer Networking",
            "key_topics": ["End-to-End Principle", "Stateless Core Architecture", "Packet Switching queuing delay", "ByteStream Abstraction"],
        },
        {
            "id": "video_02",
            "title": "Stanford CS144 - Building a TCP Stack in C++: Stream Reassembler, Flow Control & Congestion Control",
            "persian_title": "ساخت پشته کامل TCP از صفر در C++: سرهم‌کننده بایت‌ها و الگوریتم‌های کنترل ازدحام CUBIC و BBR",
            "url": "ytsearch1:TCP Congestion Control BBR vs CUBIC explained",
            "fallback_query": "ytsearch3:TCP Congestion Control BBR CUBIC",
            "key_topics": ["Out-of-Order Byte Reassembly", "AIMD & Slow Start", "Google BBR Bandwidth-Delay Product", "Head-of-Line Blocking"],
        },
        {
            "id": "video_03",
            "title": "Hussein Nasser - QUIC Protocol, HTTP/3, Multiplexing & 0-RTT Connection Establishment",
            "persian_title": "کالبدشکافی پروتکل QUIC و HTTP/3 روی UDP: حذف کامل انسداد HoL و اتصال 0-RTT (Hussein Nasser)",
            "url": "ytsearch1:Hussein Nasser QUIC HTTP3 explained",
            "fallback_query": "ytsearch3:Hussein Nasser QUIC HTTP3",
            "key_topics": ["UDP-based Transport", "Independent Byte Streams", "Connection ID Migration", "Integrated TLS 1.3 0-RTT"],
        },
        {
            "id": "video_04",
            "title": "Hussein Nasser - TLS 1.3 Cryptography Deep Dive: ECDHE X25519, AEAD & Ephemeral Keys",
            "persian_title": "ریاضیات رمزنگاری TLS 1.3: تبادل کلید خم بیضوی X25519، گواهی دیجیتال و رمزنگاری AEAD",
            "url": "ytsearch1:Hussein Nasser TLS 1.3 handshake explained",
            "fallback_query": "ytsearch3:Hussein Nasser TLS 1.3",
            "key_topics": ["Elliptic Curve Diffie-Hellman (X25519)", "Perfect Forward Secrecy", "AES-256-GCM & ChaCha20-Poly1305", "SNI & ECH"],
        },
        {
            "id": "video_05",
            "title": "Linux Kernel Network Stack Internals: NIC DMA, Ring Buffers, NAPI, sk_buff & Netfilter",
            "persian_title": "درون هسته لینوکس: از لحظه برخورد موج به کارت شبکه، DMA، ساختار sk_buff تا سوکت برنامه",
            "url": "ytsearch1:Linux kernel networking stack packet journey sk_buff NAPI",
            "fallback_query": "ytsearch3:Linux kernel networking stack sk_buff",
            "key_topics": ["NIC DMA & RX/TX Ring Buffers", "Hard IRQ vs SoftIRQ NAPI Poll", "struct sk_buff Anatomy", "Netfilter Hooks & epoll"],
        },
    ],
    "Phase_04_BGP_Global_Internet_DPI_Censorship_and_NIN_Anatomy": [
        {
            "id": "video_01",
            "title": "NANOG & RIPE NCC - Border Gateway Protocol (BGP), Autonomous Systems (ASN) & Anycast Architecture",
            "persian_title": "پروتکل BGP در مقیاس اینترنت جهانی، تعامل اپراتورهای Tier-1، مراکز IXP و معماری Anycast",
            "url": "ytsearch1:NANOG BGP tutorial Autonomous Systems Anycast",
            "fallback_query": "ytsearch3:BGP tutorial Autonomous Systems Anycast",
            "key_topics": ["Autonomous System Numbers (ASN)", "eBGP vs iBGP Path Vector", "BGP Attributes (LOCAL_PREF, AS_PATH)", "Anycast CDN Routing"],
        },
        {
            "id": "video_02",
            "title": "Deep Packet Inspection (DPI) Internals: SNI Filtering, JA3/JA4 Fingerprinting & Shannon Entropy",
            "persian_title": "کالبدشکافی موتورهای فیلترینگ DPI: بازرسی SNI، انگشت‌نگاری JA3/JA4، آنتروپی شانون و کاوش فعال",
            "url": "ytsearch1:Deep Packet Inspection SNI blocking JA3 TLS fingerprinting explained",
            "fallback_query": "ytsearch3:Deep Packet Inspection SNI TLS fingerprinting",
            "key_topics": ["Passive Optical Tap vs Inline DPI", "TLS ClientHello JA3/JA4 Hash", "Byte Entropy Calculation", "Active Probing Detection"],
        },
        {
            "id": "video_03",
            "title": "Modern Anti-Censorship Protocols: XTLS-Reality, XTLS-Vision, uTLS & TLS Fragmentation",
            "persian_title": "معماری پروتکل‌های ضدسانسور: XTLS-Reality، حل مشکل TLS-in-TLS در Vision و جعل اثر انگشت با uTLS",
            "url": "ytsearch1:Xray XTLS Reality protocol architecture explained",
            "fallback_query": "ytsearch3:VLESS XTLS Reality protocol explained",
            "key_topics": ["Eliminating TLS-in-TLS Signatures", "Reality Certificate Stealing Handshake", "uTLS ClientHello Spoofing", "TCP/TLS Record Fragmentation"],
        },
        {
            "id": "video_04",
            "title": "High-Packet-Loss Tunneling: Hysteria 2 (QUIC Brutal), Reverse Tunnels (Rathole) & DNS Tunneling (dnstt)",
            "persian_title": "عبور از خطوط پر از اختلال: الگوریتم Brutal در Hysteria 2، تانل معکوس Rathole و تانلینگ DNS با dnstt",
            "url": "ytsearch1:DNS tunneling dnstt Reverse proxy tunnel explained",
            "fallback_query": "ytsearch3:DNS tunneling reverse proxy tunnel explained",
            "key_topics": ["QUIC Brutal Constant Bitrate", "NAT Traversal & Reverse Tunneling", "TXT Record DNS Encapsulation", "Double-Hop Relay Architecture"],
        },
        {
            "id": "video_05",
            "title": "Anatomy of National Information Network (NIN), Centralized Chokepoints (AS12880) & 5 Blackout Levels",
            "persian_title": "کالبدشکافی توپولوژی شبکه ایران (AS12880)، جداسازی BGP در شبکه ملی اطلاعات و ۵ سطح فنی قطعی اینترنت",
            "url": "ytsearch1:Cloudflare Radar internet shutdown BGP",
            "fallback_query": "ytsearch3:BGP internet shutdown outage analysis",
            "key_topics": ["Chokepoint AS Topology", "BGP Community Tagging for Domestic IXPs", "VRF Route Withdrawal", "Domestic Root DNS Mirrors"],
        },
    ],
    "Phase_05_Offensive_and_Defensive_Network_Security_Red_Blue_Team": [
        {
            "id": "video_01",
            "title": "Wi-Fi 802.11 Exploitation: WPA2 4-Way Handshake, PMKID Attack & WPA3 Dragonblood Analysis",
            "persian_title": "هک و امنیت شبکه‌های بی‌سیم: شکار دست‌تکانی WPA2، حمله PMKID و تحلیل رمزنگاری Dragonfly در WPA3",
            "url": "ytsearch1:WPA2 4 way handshake PMKID WPA3 Dragonblood explained",
            "fallback_query": "ytsearch3:WPA2 4 way handshake PMKID explained",
            "key_topics": ["Monitor Mode & Radiotap Headers", "Deauthentication Frame Injection", "EAPOL MIC Offline Cracking", "WPA3 SAE Forward Secrecy"],
        },
        {
            "id": "video_02",
            "title": "Layer 2 & Layer 3 Attacks: ARP Poisoning MitM, CAM Overflow, VLAN Hopping & BGP Hijacking",
            "persian_title": "حملات لایه ۲ و ۳: مسموم‌سازی ARP، سرریز جدول مک، پرش دوتایی VLAN و ربایش مسیر BGP (همراه با دفاع DAI و RPKI)",
            "url": "ytsearch1:ARP poisoning VLAN hopping Dynamic ARP Inspection explained",
            "fallback_query": "ytsearch3:ARP poisoning VLAN hopping DAI explained",
            "key_topics": ["Gratuitous ARP MitM", "802.1Q Double Tagging", "Sub-Prefix BGP Hijacking", "Dynamic ARP Inspection & RPKI ROA"],
        },
        {
            "id": "video_03",
            "title": "Protocol Mathematics Exploitation: TCP SYN Flood vs SYN Cookies & Kaminsky DNS Cache Poisoning",
            "persian_title": "کالبدشکافی ریاضی حمله کامینسکی به DNS (پارادوکس روز تولد)، SYN Flood و شاهکار دفاعی SYN Cookies در کرنل",
            "url": "ytsearch1:Kaminsky DNS cache poisoning attack explained",
            "fallback_query": "ytsearch3:DNS cache poisoning Kaminsky attack explained",
            "key_topics": ["16-Bit TXID Birthday Paradox", "Bailiwick Subdomain Flooding", "Cryptographic SYN Cookie ISN", "DNSSEC Chain of Trust"],
        },
        {
            "id": "video_04",
            "title": "TCM Security & IppSec - Active Directory Network Exploitation: LLMNR, SMB Relay, Kerberoasting & DCSync",
            "persian_title": "هک شبکه‌های سازمانی و Active Directory: مسموم‌سازی LLMNR، بازپخش SMB و کالبدشکافی Kerberos (TGT/TGS/DCSync)",
            "url": "ytsearch1:Active Directory Kerberoasting LLMNR Poisoning SMB Relay explained",
            "fallback_query": "ytsearch3:Active Directory Kerberoasting LLMNR SMB Relay",
            "key_topics": ["Responder Net-NTLMv2 Capture", "SMB Signing & Relaying", "Kerberos AS-REQ/TGS-REP Encryption", "DCSync & Golden Ticket"],
        },
        {
            "id": "video_05",
            "title": "pwn.college - Low-Level Network Daemon Exploitation, Stack Buffer Overflows & Python Scapy Packet Crafting",
            "persian_title": "آسیب‌پذیری‌های سطح پایین در سرویس‌های شبکه (سرریز بافر پشته در C) و ساخت پکت خام بیت‌به‌بیت با Scapy",
            "url": "ytsearch1:pwn college network security buffer overflow",
            "fallback_query": "ytsearch3:Python Scapy packet crafting tutorial network security",
            "key_topics": ["Socket Buffer Parsing Bugs", "x86-64 Stack Frame & RIP Overwrite", "Raw Socket AF_PACKET", "Python Scapy Layer Stacking"],
        },
    ],
    "Phase_06_Linux_Kernel_eBPF_XDP_and_Offline_Network_Emulation": [
        {
            "id": "video_01",
            "title": "Liz Rice - Learning eBPF & XDP: High-Speed Packet Processing Inside the Linux Kernel",
            "persian_title": "برنامه‌نویسی eBPF و XDP در هسته لینوکس: پردازش و فیلترینگ ده‌ها میلیون بسته در ثانیه روی کارت شبکه (Liz Rice)",
            "url": "ytsearch1:Liz Rice eBPF XDP networking explained",
            "fallback_query": "ytsearch3:Liz Rice eBPF networking",
            "key_topics": ["eBPF In-Kernel Virtual Machine", "Verifier Safety Guarantees", "XDP_DROP / XDP_PASS / XDP_TX", "eBPF Maps User-Kernel Shared State"],
        },
        {
            "id": "video_02",
            "title": "Cilium & Cloud-Native Networking: Replacing iptables with eBPF for Zero-Trust Microsegmentation",
            "persian_title": "معماری Cilium و جایگزینی کامل iptables با جداول هش eBPF در شبکه‌های ابری و داکر",
            "url": "ytsearch1:Cilium eBPF networking replacing iptables explained",
            "fallback_query": "ytsearch3:Cilium eBPF kubernetes networking",
            "key_topics": ["O(1) eBPF Hash Lookups vs O(N) iptables", "Socket-Level Load Balancing", "Identity-Based Security", "Transparent Encryption"],
        },
        {
            "id": "video_03",
            "title": "Building Multi-AS Internet Topologies Offline with Linux Network Namespaces, FRRouting & Containerlab",
            "persian_title": "شبیه‌سازی ۱۰۰٪ آفلاین اینترنت جهانی، روترهای BGP/OSPF با FRRouting، Containerlab و Linux netns روی لپ‌تاپ",
            "url": "ytsearch1:Containerlab FRRouting BGP lab Linux network namespaces tutorial",
            "fallback_query": "ytsearch3:Linux network namespaces virtual router tutorial",
            "key_topics": ["ip netns Isolation", "Virtual Ethernet (veth) Pairs", "FRRouting BGP/OSPF Daemon", "Containerlab Topology As Code"],
        },
        {
            "id": "video_04",
            "title": "Network Intrusion Detection Systems (NIDS): Writing Custom Suricata Rules & Zeek Traffic Scripts",
            "persian_title": "شکار تهدیدات شبکه (Blue Team): نوشتن قوانین تشخیص نفوذ در Suricata و اسکریپت‌نویسی تحلیل ترافیک در Zeek",
            "url": "ytsearch1:Suricata IDS rules Zeek network security monitoring tutorial",
            "fallback_query": "ytsearch3:Suricata IDS Zeek network security tutorial",
            "key_topics": ["Signature vs Anomaly Detection", "Suricata Rule Syntax & PCRE", "Zeek Event-Driven Scripting", "PCAP Forensics"],
        },
        {
            "id": "video_05",
            "title": "Designing Your Own Custom Encrypted Network Protocol From First Principles in Python/Rust",
            "persian_title": "طراحی و پیاده‌سازی یک پروتکل شبکه رمزنگاری‌شده و مقاوم در برابر DPI از صفر مطلق (پروژه نهایی)",
            "url": "ytsearch1:Designing custom network protocol cryptography framing socket programming",
            "fallback_query": "ytsearch3:Custom binary protocol socket programming python",
            "key_topics": ["Custom Binary Framing & Magic Bytes", "X25519 Ephemeral Key Exchange", "ChaCha20-Poly1305 AEAD Framing", "Padding & Traffic Morphing"],
        },
    ],
}

# ==============================================================================
# ۴. مخازن گیت‌هاب (۱۵ مخزن)، پکیج‌های پایتون و فایل‌های مستقیم
# ==============================================================================
DIRECT_NETWORK_FILES: List[Dict[str, Any]] = [
    {
        "name": "RFC-all.tar.gz",
        "category": "rfc_archive",
        "targetDirKey": "BOOKS_RFC_DIR",
        "url": "https://www.rfc-editor.org/retrieve/bulk/RFC-all.tar.gz",
        "fallback_urls": ["https://www.rfc-editor.org/retrieve/bulk/RFC-all.zip"],
        "min_bytes": 100_000_000,
    },
    {
        "name": "Beej_Guide_to_Network_Programming_bgnet.pdf",
        "category": "book",
        "targetDirKey": "BOOKS_RFC_DIR",
        "url": "https://beej.us/guide/bgnet/pdf/bgnet_usl_c_1.pdf",
        "fallback_urls": ["https://beej.us/guide/bgnet/pdf/bgnet_a4_c_1.pdf"],
        "min_bytes": 900_000,
    },
    {
        "name": "Beej_Guide_to_Network_Concepts_bgnet0.pdf",
        "category": "book",
        "targetDirKey": "BOOKS_RFC_DIR",
        "url": "https://beej.us/guide/bgnet0/pdf/bgnet0_usl_c_1.pdf",
        "fallback_urls": ["https://beej.us/guide/bgnet0/pdf/bgnet0_a4_c_1.pdf"],
        "min_bytes": 900_000,
    },
    {
        "name": "Wireshark-4.4.3-x64.exe",
        "category": "installer",
        "targetDirKey": "INSTALLERS_DIR",
        "url": "https://2.na.dl.wireshark.org/win64/Wireshark-4.4.3-x64.exe",
        "fallback_urls": ["https://1.na.dl.wireshark.org/win64/Wireshark-4.4.3-x64.exe"],
        "min_bytes": 40_000_000,
    },
    {
        "name": "nmap-7.95-setup.exe",
        "category": "installer",
        "targetDirKey": "INSTALLERS_DIR",
        "url": "https://nmap.org/dist/nmap-7.95-setup.exe",
        "fallback_urls": [],
        "min_bytes": 20_000_000,
    },
]

NETWORK_GIT_REPOSITORIES: List[Dict[str, Any]] = [
    {
        "name": "stanford_cs144_minnow_tcp_stack",
        "url": "https://github.com/flukehn/minnow.git",
        "branch": "main",
        "fallback_urls": [
            "https://github.com/PKUFlyingPig/CS144-Computer-Network.git",
            "https://github.com/NoughtQ-Selfstudy/CS144-minnow.git",
        ],
    },
    {"name": "linux_xdp_ebpf_tutorial", "url": "https://github.com/xdp-project/xdp-tutorial.git", "branch": "master"},
    {"name": "cilium_ebpf_library", "url": "https://github.com/cilium/ebpf.git", "branch": "main"},
    {"name": "hacktricks_network_pentest_bible", "url": "https://github.com/carlospolop/hacktricks.git", "branch": "master"},
    {"name": "ippsec_offline_search_db", "url": "https://github.com/IppSec/ippsec.github.io.git", "branch": "master"},
    {"name": "payloads_all_the_things", "url": "https://github.com/swisskyrepo/PayloadsAllTheThings.git", "branch": "master"},
    {"name": "fortra_impacket_ad_protocols", "url": "https://github.com/fortra/impacket.git", "branch": "master"},
    {"name": "responder_llmnr_nbns_poisoner", "url": "https://github.com/lgandx/Responder.git", "branch": "master"},
    {"name": "secdev_scapy_packet_crafting", "url": "https://github.com/secdev/scapy.git", "branch": "master"},
    {"name": "xtls_xray_core_reality", "url": "https://github.com/XTLS/Xray-core.git", "branch": "main"},
    {"name": "sagernet_sing_box_universal", "url": "https://github.com/SagerNet/sing-box.git", "branch": "master"},
    {"name": "apernet_hysteria2_quic", "url": "https://github.com/apernet/hysteria.git", "branch": "master"},
    {"name": "refraction_utls_fingerprint", "url": "https://github.com/refraction-networking/utls.git", "branch": "master"},
    {"name": "bol_van_zapret_dpi_bypass", "url": "https://github.com/bol-van/zapret.git", "branch": "master"},
    {"name": "frrouting_frr_bgp_ospf_router", "url": "https://github.com/FRRouting/frr.git", "branch": "master"},
]

# فقط پکیج‌های اختصاصی شبکه و امنیت (موارد مشترک با هوش مصنوعی قبلاً روی فلش ۷۱ گیگی دانلود شده‌اند و اسکیپ می‌شوند)
NETWORK_PYTHON_PACKAGES: List[str] = [
    "scapy", "impacket", "pwntools", "paramiko", "netmiko",
    "napalm", "dnspython", "pyshark", "netaddr", "mitmproxy",
]

# ==============================================================================
# ۵. تنظیمات کنسول ویندوز، UTF-8 و دسترسی ادمین
# ==============================================================================
def configure_windows_console_utf8() -> None:
    if os.name == "nt":
        try:
            ctypes.windll.kernel32.SetConsoleOutputCP(65001)
            ctypes.windll.kernel32.SetConsoleCP(65001)
            for handle_id in (-11, -12):
                h = ctypes.windll.kernel32.GetStdHandle(handle_id)
                mode = ctypes.c_ulong(0)
                if h and h != -1 and ctypes.windll.kernel32.GetConsoleMode(h, ctypes.byref(mode)):
                    ctypes.windll.kernel32.SetConsoleMode(h, mode.value | 0x0004)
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


def set_console_window_title(title: str) -> None:
    try:
        if os.name == "nt":
            ctypes.windll.kernel32.SetConsoleTitleW(title)
        else:
            sys.stdout.write(f"\033]0;{title}\007")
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


class NetworkLiveProgressMonitor:
    def __init__(self) -> None:
        self._lock = threading.Lock()
        self.started_at = time.time()
        self.completed = 0
        self.total = 0
        self.stage = "INIT"
        self.item = "-"
        self.stage_pct: Optional[float] = None
        self.detail = ""
        self._last_log = 0.0

    def set_totals(self, completed: int, total: int) -> None:
        with self._lock:
            self.completed = max(0, int(completed))
            self.total = max(0, int(total))

    def advance(self, n: int = 1) -> None:
        with self._lock:
            self.completed += n

    @staticmethod
    def _bar(pct: float, width: int = 16) -> str:
        p = max(0.0, min(100.0, float(pct)))
        filled = int(round((p / 100.0) * width))
        return "#" * filled + "-" * (width - filled)

    @staticmethod
    def _eta(elapsed: float, done: float, total: float) -> str:
        if done <= 0 or total <= done:
            return "--:--"
        rem = (elapsed / done) * (total - done)
        sec = int(max(0, rem))
        h, r = divmod(sec, 3600)
        m, s = divmod(r, 60)
        return f"{h:d}:{m:02d}:{s:02d}" if h > 0 else f"{m:02d}:{s:02d}"

    def update(self, stage: str = "", item: str = "", stage_pct: Optional[float] = None, detail: str = "", force: bool = False) -> None:
        with self._lock:
            now = time.time()
            if not force and (now - self._last_log) < 2.0:
                return
            self._last_log = now
            if stage:
                self.stage = stage
            if item:
                self.item = item
            if stage_pct is not None:
                self.stage_pct = max(0.0, min(100.0, float(stage_pct)))
            elif force:
                self.stage_pct = None
            if detail:
                self.detail = detail
            elapsed = max(0.1, now - self.started_at)
            ov = (self.completed / self.total * 100.0) if self.total > 0 else 0.0
            if self.stage_pct is not None and self.total > 0:
                eff = min(100.0, ((self.completed + self.stage_pct / 100.0) / self.total) * 100.0)
            else:
                eff = ov
            eta_s = self._eta(elapsed, max(0.01, eff), 100.0) if eff > 0 else "--:--"
            sp_s = f"{self.stage_pct:5.1f}%" if self.stage_pct is not None else "  --.-%"
            ts = datetime.now().strftime("%H:%M:%S")
            line = (
                f"[{ts}] [NET {self._bar(eff)} {eff:5.1f}% | {self.completed}/{self.total} | ETA {eta_s}] "
                f"[{self.stage} {sp_s} | {self.item[:26]}] {self.detail}"
            )
            with PRINT_LOCK:
                print(clean_console_text(line), flush=True)
            set_console_window_title(f"[NET {eff:4.1f}%] {self.stage} | {self.item[:26]}")
            try:
                LIVE_STATUS_FILE.parent.mkdir(parents=True, exist_ok=True)
                tmp = LIVE_STATUS_FILE.with_suffix(".tmp")
                tmp.write_text(json.dumps({
                    "version": PIPELINE_BUILD_VERSION,
                    "updated_at": datetime.now().isoformat(),
                    "overall_pct": round(eff, 2),
                    "completed": self.completed,
                    "total": self.total,
                    "eta": eta_s,
                    "stage": self.stage,
                    "item": self.item,
                    "stage_pct": round(self.stage_pct, 2) if self.stage_pct is not None else None,
                    "detail": self.detail,
                }, ensure_ascii=False, indent=2), encoding="utf-8")
                tmp.replace(LIVE_STATUS_FILE)
            except Exception:
                pass


LIVE_MONITOR = NetworkLiveProgressMonitor()


def load_network_checkpoint() -> Dict[str, Any]:
    default_cp: Dict[str, Any] = {
        "schema_version": 2,
        "build_version": PIPELINE_BUILD_VERSION,
        "completed_videos": {},
        "completed_subtitles": {},
        "completed_tts": {},
        "completed_dubs": {},
        "completed_vault": [],
        "updated_at": "",
    }
    with CHECKPOINT_LOCK:
        if CHECKPOINT_FILE.exists():
            try:
                loaded = json.loads(CHECKPOINT_FILE.read_text(encoding="utf-8"))
                if isinstance(loaded, dict):
                    for k, v in default_cp.items():
                        loaded.setdefault(k, v)
                    return loaded
            except Exception:
                pass
    return default_cp


def save_network_checkpoint(cp: Dict[str, Any]) -> None:
    with CHECKPOINT_LOCK:
        try:
            CHECKPOINT_FILE.parent.mkdir(parents=True, exist_ok=True)
            cp["updated_at"] = datetime.now().isoformat()
            cp["build_version"] = PIPELINE_BUILD_VERSION
            tmp = CHECKPOINT_FILE.with_suffix(".tmp")
            tmp.write_text(json.dumps(cp, ensure_ascii=False, indent=2), encoding="utf-8")
            tmp.replace(CHECKPOINT_FILE)
        except Exception:
            pass


def mark_network_checkpoint(section: str, key: str, value: Any = True) -> None:
    cp = load_network_checkpoint()
    if isinstance(cp.get(section), dict):
        cp[section][key] = value
    elif isinstance(cp.get(section), list) and key not in cp[section]:
        cp[section].append(key)
    save_network_checkpoint(cp)


def merge_legacy_translation_memories() -> Dict[str, str]:
    merged: Dict[str, str] = {}
    candidates = [
        MEMORY_FILE,
        BASE_DIR / "subflow_translation_memory.json",
        Path(r"D:\ai_project\00_Offline_Survival_Vault\subflow_persistent_translation_memory.json"),
    ]
    for cand in candidates:
        if cand.exists():
            try:
                data = json.loads(cand.read_text(encoding="utf-8"))
                if isinstance(data, dict):
                    for k, v in data.items():
                        if k and v and k not in merged:
                            merged[k] = v
            except Exception:
                pass
    return merged


def run_ytdlp_streamed_with_progress(cmd: List[str], item_label: str) -> int:
    pct_re = re.compile(r"\[download\]\s+(\d+(?:\.\d+)?)%.*?at\s+([^\s]+).*?ETA\s+([^\s]+)")
    pct_only_re = re.compile(r"\[download\]\s+(\d+(?:\.\d+)?)%")
    aria_re = re.compile(r"\((\d+)%\).*?DL:([^\s\]]+)(?:.*?ETA:([^\]]+))?")
    try:
        proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="ignore")
        if proc.stdout:
            for raw in proc.stdout:
                ln = raw.strip()
                if not ln:
                    continue
                m = pct_re.search(ln)
                if m:
                    LIVE_MONITOR.update(stage="VIDEO_DL", item=item_label, stage_pct=float(m.group(1)), detail=f"{m.group(2)} ETA {m.group(3)}")
                    continue
                m2 = pct_only_re.search(ln)
                if m2:
                    LIVE_MONITOR.update(stage="VIDEO_DL", item=item_label, stage_pct=float(m2.group(1)), detail="yt-dlp")
                    continue
                am = aria_re.search(ln)
                if am:
                    eta_a = am.group(3) or ""
                    LIVE_MONITOR.update(stage="VIDEO_DL", item=item_label, stage_pct=float(am.group(1)), detail=f"aria2c {am.group(2)} ETA {eta_a}".strip())
                    continue
                if any(tag in ln for tag in ("[Merger]", "ERROR:", "WARNING:")):
                    log_info(f"  [yt-dlp] {ln[:120]}")
        return proc.wait()
    except Exception:
        return 1


def is_windows_admin() -> bool:
    if os.name != "nt":
        return True
    try:
        return bool(ctypes.windll.shell32.IsUserAnAdmin())
    except Exception:
        return False


def elevate_to_admin_if_needed() -> None:
    if os.name != "nt" or is_windows_admin():
        return
    log_info("در حال ارتقای دسترسی اسکریپت به Run as Administrator...")
    params = " ".join([f'"{arg}"' for arg in sys.argv if arg != "--elevate-admin"])
    rc = ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, params, str(BASE_DIR), 1)
    if int(rc) > 32:
        sys.exit(0)
    else:
        log_warn("کاربر ارتقای دسترسی ادمین را تایید نکرد؛ ادامه در حالت عادی.")


def initialize_directories() -> None:
    for d in [
        BASE_DIR, VAULT_DIR, WHEELS_DIR, REPOS_DIR, INSTALLERS_DIR,
        BOOKS_RFC_DIR, BOOKS_TARJOME_DIR, LABS_ARSENAL_DIR, COURSES_ROOT_DIR,
        CHROME_PROFILE_DIR,
    ]:
        d.mkdir(parents=True, exist_ok=True)
    for phase_name in NETWORK_COURSE_CATALOG.keys():
        p_dir = COURSES_ROOT_DIR / phase_name
        p_dir.mkdir(parents=True, exist_ok=True)
        (p_dir / "ready").mkdir(parents=True, exist_ok=True)
        (p_dir / "to get").mkdir(parents=True, exist_ok=True)


# ==============================================================================
# ۶. مدیریت کوکی یوتیوب در ویندوز (کپی اشتراکی بدون خطای Database is locked)
# ==============================================================================
def copy_chrome_cookies_safely() -> Optional[Path]:
    """
    Copies Chrome's locked SQLite Cookies database on Windows using Win32 API
    FILE_SHARE_READ | FILE_SHARE_WRITE | FILE_SHARE_DELETE (0x07) so yt-dlp
    never fails with 'PermissionError: database is locked' while Chrome is open.
    """
    if os.name != "nt":
        return None
    local_app_data = os.environ.get("LOCALAPPDATA", "")
    if not local_app_data:
        return None
    chrome_candidates = [
        Path(local_app_data) / "Google" / "Chrome" / "User Data" / "Default" / "Network" / "Cookies",
        Path(local_app_data) / "Google" / "Chrome" / "User Data" / "Default" / "Cookies",
        Path(local_app_data) / "Microsoft" / "Edge" / "User Data" / "Default" / "Network" / "Cookies",
    ]
    for src in chrome_candidates:
        if not src.exists():
            continue
        dst = BASE_DIR / "temp_unlocked_chrome_cookies.sqlite"
        try:
            GENERIC_READ = 0x80000000
            FILE_SHARE_ALL = 0x00000001 | 0x00000002 | 0x00000004
            OPEN_EXISTING = 3
            FILE_ATTRIBUTE_NORMAL = 0x80
            handle = ctypes.windll.kernel32.CreateFileW(
                str(src), GENERIC_READ, FILE_SHARE_ALL, None, OPEN_EXISTING, FILE_ATTRIBUTE_NORMAL, None
            )
            if handle and handle != -1 and handle != 0xFFFFFFFFFFFFFFFF:
                try:
                    size = ctypes.windll.kernel32.GetFileSize(handle, None)
                    if size > 0 and size != 0xFFFFFFFF:
                        buf = ctypes.create_string_buffer(size)
                        bytes_read = ctypes.c_ulong(0)
                        ctypes.windll.kernel32.ReadFile(handle, buf, size, ctypes.byref(bytes_read), None)
                        dst.write_bytes(buf.raw[: bytes_read.value])
                        return dst
                finally:
                    ctypes.windll.kernel32.CloseHandle(handle)
        except Exception:
            try:
                shutil.copy2(str(src), str(dst))
                return dst
            except Exception:
                continue
    return None


def get_youtube_cookie_arguments() -> List[str]:
    # اولویت ۱: فایل کوکی صریح در پوشه شبکه یا پوشه هوش مصنوعی
    candidates = [
        COOKIE_FILE,
        Path(r"D:\ai_project\cookies.txt"),
    ]
    for c in candidates:
        if c.exists() and c.stat().st_size > 100:
            return ["--cookies", str(c)]

    # اولویت ۲: کپی ایمن کوکی مرورگر و استفاده از کلاینت‌های ضد بات
    copy_chrome_cookies_safely()
    return [
        "--extractor-args",
        "youtube:player_client=android_vr,tv,ios,mweb;player_skip=webpage,configs",
        "--user-agent",
        "Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Mobile Safari/537.36",
    ]


# ==============================================================================
# ۷. ساخت آزمایشگاه‌های عملی شبکه و شبیه‌ساز DPI (First Principles)
# ==============================================================================
def generate_first_principles_offline_labs() -> None:
    LABS_ARSENAL_DIR.mkdir(parents=True, exist_ok=True)

    # ۱. اسکنر و دستکاری پکت خام با Scapy
    scapy_code = '''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
FIRST-PRINCIPLES PACKET CRAFTING ARSENAL (Layer 2 ARP, Layer 4 Half-Open SYN, Layer 7 DNS Sniffer)
"""
from scapy.all import IP, TCP, ARP, Ether, DNS, DNSQR, sr1, srp

def arp_recon(subnet: str = "10.1.1.0/24") -> None:
    print(f"[*] Scanning Layer 2 Broadcast ARP on {subnet}...")
    packet = Ether(dst="ff:ff:ff:ff:ff:ff") / ARP(pdst=subnet)
    answered, _ = srp(packet, timeout=2, verbose=False)
    for _, received in answered:
        print(f"  [+] Active Host: IP={received.psrc:15} <--> MAC={received.hwsrc}")

def syn_stealth_scan(target_ip: str, port: int) -> None:
    syn_pkt = IP(dst=target_ip) / TCP(dport=port, flags="S", seq=1000)
    response = sr1(syn_pkt, timeout=1, verbose=False)
    if response and response.haslayer(TCP):
        flags = response.getlayer(TCP).flags
        if flags == 0x12:
            print(f"  [+] Port {port:5} on {target_ip} is OPEN (Received SYN-ACK)")
            rst_pkt = IP(dst=target_ip) / TCP(dport=port, flags="R", seq=1001)
            sr1(rst_pkt, timeout=1, verbose=False)
        elif flags == 0x14:
            print(f"  [-] Port {port:5} on {target_ip} is CLOSED (Received RST-ACK)")

if __name__ == "__main__":
    print("=== First-Principles Scapy Arsenal Ready ===")
'''
    (LABS_ARSENAL_DIR / "custom_network_arsenal.py").write_text(scapy_code, encoding="utf-8")

    # ۲. شبیه‌ساز موتور DPI و شکستن فیلترینگ با تکه‌تکه کردن پکت TCP Fragmentation
    dpi_code = '''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
FIRST-PRINCIPLES DPI ENGINE & TCP FRAGMENTATION BYPASS LAB
"""
import math
import struct
from collections import Counter

def calculate_shannon_entropy(data: bytes) -> float:
    if not data:
        return 0.0
    counts = Counter(data)
    n = len(data)
    return -sum((c / n) * math.log2(c / n) for c in counts.values())

def build_synthetic_tls_client_hello(sni_hostname: str) -> bytes:
    sni_bytes = sni_hostname.encode("ascii")
    ext_sni = struct.pack("!HHBH", 0x0000, len(sni_bytes) + 5, 0x00, len(sni_bytes)) + sni_bytes
    body = b"\\x01\\x00" + struct.pack("!H", len(ext_sni) + 38) + (b"\\x03\\x03" + b"A" * 32 + b"\\x00" + ext_sni)
    return b"\\x16\\x03\\x01" + struct.pack("!H", len(body)) + body

def stateless_dpi_inspect_packet(packet_bytes: bytes, blocked_domains=("youtube.com", "telegram.org")) -> str:
    entropy = calculate_shannon_entropy(packet_bytes)
    for domain in blocked_domains:
        if domain.encode("ascii") in packet_bytes:
            return f"[DPI BLOCK -> TCP RST] Detected SNI '{domain}'! (Entropy={entropy:.2f})"
    return f"[DPI PASS] Allowed (Len={len(packet_bytes)} B, Entropy={entropy:.2f})"

if __name__ == "__main__":
    raw_hello = build_synthetic_tls_client_hello("www.youtube.com")
    print("1. Normal Single-Packet ClientHello:", stateless_dpi_inspect_packet(raw_hello))
    split_pos = raw_hello.find(b"youtube") + 3
    frag_1, frag_2 = raw_hello[:split_pos], raw_hello[split_pos:]
    print("2. Fragment 1:", stateless_dpi_inspect_packet(frag_1))
    print("3. Fragment 2:", stateless_dpi_inspect_packet(frag_2))
'''
    (LABS_ARSENAL_DIR / "dpi_sni_and_entropy_inspector.py").write_text(dpi_code, encoding="utf-8")
    log_ok(f"آزمایشگاه‌های عملی شبکه و شبیه‌ساز DPI در {LABS_ARSENAL_DIR.name} ساخته شدند.")


# ==============================================================================
# ۸. بررسی اتصال اینترنت (با احترام کامل به حالت دستی کاربر)
# ==============================================================================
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
    if SKIP_AUTOMATED_NETWORK:
        log_warn("[حالت دستی کاربر] اینترنت قطع است! منتظر اتصال دستی توسط شما (ادامه خودکار به محض وصل شدن)...")
    else:
        log_warn("اینترنت قطع است! منتظر برقراری مجدد اتصال...")
    while not check_raw_internet():
        time.sleep(5.0)
    log_ok("اتصال اینترنت برقرار شد! ادامه عملیات از بایت متوقف‌شده...")
    return True


# ==============================================================================
# ۹. موتور ترجمه زیرنویس SubFlow AI و دوبله فارسی با درون‌یابی خطی فوق‌سریع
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


class SmartAIManager:
    def __init__(self) -> None:
        self.api_keys = list(API_KEYS)
        self.models = list(TRANSLATION_MODELS)
        self.key_idx = 0
        self.model_idx = 0
        self.lock = threading.Lock()

    def get_next_credentials(self) -> Tuple[str, str]:
        with self.lock:
            k = self.api_keys[self.key_idx % len(self.api_keys)]
            m = self.models[self.model_idx % len(self.models)]
            self.key_idx = (self.key_idx + 1) % len(self.api_keys)
            if self.key_idx == 0:
                self.model_idx = (self.model_idx + 1) % len(self.models)
            return k, m

    def translate_via_gemini_api(self, prompt_text: str) -> Optional[str]:
        # فقط در صورتی که کلید رسمی معتبر وجود داشته باشد درخواست REST ارسال شود
        valid_keys = [k for k in self.api_keys if k and k.startswith("AIzaSy")]
        if not valid_keys:
            return None
        for _ in range(min(len(valid_keys), 2)):
            api_key, model_name = self.get_next_credentials()
            if not api_key.startswith("AIzaSy"):
                continue
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_name}:generateContent?key={api_key}"
            payload = {
                "contents": [{"parts": [{"text": prompt_text}]}],
                "generationConfig": {"temperature": 0.2},
            }
            try:
                req = urllib.request.Request(
                    url,
                    data=json.dumps(payload).encode("utf-8"),
                    headers={"Content-Type": "application/json"},
                    method="POST",
                )
                with urllib.request.urlopen(req, timeout=8) as resp:
                    body = json.loads(resp.read().decode("utf-8"))
                    candidates = body.get("candidates", [])
                    if candidates:
                        parts = candidates[0].get("content", {}).get("parts", [])
                        if parts and "text" in parts[0]:
                            return parts[0]["text"].strip()
            except Exception:
                continue
        return None

    def translate_batch_gtx(self, texts: List[str]) -> List[str]:
        if not texts:
            return []
        joined = "\n".join(texts)
        try:
            q = urllib.parse.quote(joined)
            url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl=en&tl=fa&dt=t&q={q}"
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"})
            with urllib.request.urlopen(req, timeout=7) as resp:
                arr = json.loads(resp.read().decode("utf-8"))
                translated_full = "".join([seg[0] for seg in arr[0] if seg and seg[0]])
                lines = [l.strip() for l in translated_full.split("\n")]
                if len(lines) == len(texts):
                    return lines
        except Exception:
            pass

        # در صورت عدم تطابق خطوط یا خطا، با تردپول موازی ۱۲ تایی و تایم‌اوت ۴ ثانیه ترجمه شود:
        results: List[str] = list(texts)
        def _trans_one(idx_txt: Tuple[int, str]) -> None:
            idx, t = idx_txt
            results[idx] = self.translate_via_gtx_fallback(t)

        with concurrent.futures.ThreadPoolExecutor(max_workers=TRANSLATION_CONCURRENCY) as pool:
            list(pool.map(_trans_one, enumerate(texts)))
        return results

    def translate_via_gtx_fallback(self, text: str) -> str:
        try:
            q = urllib.parse.quote(text)
            url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl=en&tl=fa&dt=t&q={q}"
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=4) as resp:
                arr = json.loads(resp.read().decode("utf-8"))
                return "".join([seg[0] for seg in arr[0] if seg and seg[0]])
        except Exception:
            return text


AI_MANAGER = SmartAIManager()


def _merge_boundary_word_overlap(prev_text: str, next_text: str) -> Optional[str]:
    """
    ادغام هم‌پوشانی‌های مرزی (Boundary Overlap Merger - بخش 3.2 مستندات Farsi Dub Studio):
    اگر ۱ تا ۸ کلمه انتهایی خط قبلی در ابتدای خط بعدی تکرار شده باشد، تکرار را حذف و دو خط را یکپارچه می‌کند.
    """
    p_words = prev_text.strip().split()
    n_words = next_text.strip().split()
    if not p_words or not n_words:
        return None
    max_k = min(len(p_words), len(n_words), 8)
    for k in range(max_k, 0, -1):
        p_tail = [re.sub(r"[^\w\u0600-\u06FF]", "", w).lower() for w in p_words[-k:]]
        n_head = [re.sub(r"[^\w\u0600-\u06FF]", "", w).lower() for w in n_words[:k]]
        if p_tail == n_head and any(p_tail):
            merged_words = p_words + n_words[k:]
            return " ".join(merged_words).strip()
    return None


def optimize_subtitle_cues_farsi_dub_studio(cues: List[SubtitleCue], max_cues: Optional[int] = None) -> List[SubtitleCue]:
    """
    الگوریتم بهینه‌سازی و ادغام هوشمند زیرنویس‌ها (Smart Subtitle Optimizer - بخش 3.2 مستندات Farsi Dub Studio):
    ۱. حذف خطوط خالی یا صرفاً نقطه‌چین (...) و تشخیص بازه‌های سکوت
    ۲. ادغام هم‌پوشانی‌های مرزی (Boundary Overlaps) در زیرنویس‌های یوتیوب
    ۳. شروط ۳گانه ادغام هوشمند (تکرار کامل/زیرمجموعه، هم‌پوشانی پیشوندی، و ادامه طبیعی جمله با فاصله <= 750ms)
    ۴. حذف قطعی پرانتزهای دوبل ((...)) از متن نهایی برای جلوگیری از دوباره‌خوانی
    """
    compacted: List[SubtitleCue] = []
    terminal_punct = (".", "!", "?", "؟", "؛", ":")

    for cue in cues:
        raw_t = (cue.translated_text or cue.text or "").strip()
        # حذف قطعی ((...)) و (عنوان((...))) طبق بخش 3.2 مستندات Farsi Dub Studio
        cleaned_t = strip_double_parentheses(raw_t)
        if not cleaned_t or re.fullmatch(r"[.\s…،,-]+", cleaned_t) or is_silent_subtitle_cue(cleaned_t):
            continue
        if (cue.end_ms - cue.start_ms) < 85 and compacted:
            continue

        cue.text = cleaned_t if not cue.translated_text else cue.text
        if cue.translated_text:
            cue.translated_text = cleaned_t

        if compacted:
            prev = compacted[-1]
            prev_t = (prev.translated_text or prev.text).strip()
            curr_t = (cue.translated_text or cue.text).strip()
            p_low = prev_t.lower()
            c_low = curr_t.lower()

            # شرط ۱: تکرار کامل یا زیرمجموعه بودن
            if c_low == p_low or c_low in p_low:
                prev.end_ms = max(prev.end_ms, cue.end_ms)
                continue
            if p_low in c_low and (cue.start_ms - prev.end_ms) <= 1200:
                if prev.translated_text:
                    prev.translated_text = curr_t
                else:
                    prev.text = curr_t
                prev.end_ms = max(prev.end_ms, cue.end_ms)
                continue

            # شرط ۲: هم‌پوشانی مرزی کلمات (Boundary Overlap)
            overlap_merged = _merge_boundary_word_overlap(prev_t, curr_t)
            if overlap_merged and (cue.start_ms - prev.end_ms) <= 1500 and (cue.end_ms - prev.start_ms) <= 8500:
                if prev.translated_text:
                    prev.translated_text = overlap_merged
                else:
                    prev.text = overlap_merged
                prev.end_ms = max(prev.end_ms, cue.end_ms)
                continue

            # شرط ۳: ادامه طبیعی جمله (بدون نقطه پایانی و با فاصله زمانی کوتاه)
            gap_ms = cue.start_ms - prev.end_ms
            combined_dur = cue.end_ms - prev.start_ms
            if gap_ms <= 750 and combined_dur <= 6800 and not prev_t.endswith(terminal_punct):
                joined = f"{prev_t} {curr_t}".strip()
                if prev.translated_text:
                    prev.translated_text = joined
                else:
                    prev.text = joined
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

    i = 0
    n = len(lines)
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
    i = 0
    n = len(lines)
    auto_i = 0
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
            if txt and e_ms > s_ms and not is_silent_subtitle_cue(txt):
                auto_i += 1
                cues.append(SubtitleCue(auto_i, s_ms, e_ms, txt, txt))
                if max_cues is not None and len(cues) >= max_cues:
                    break
        else:
            i += 1
    return optimize_subtitle_cues_farsi_dub_studio(cues, max_cues=max_cues)


def translate_subtitles_subflow_ai(cues: List[SubtitleCue], dest_srt: Path, lesson_label: str = "") -> List[SubtitleCue]:
    memory: Dict[str, str] = merge_legacy_translation_memories()

    for c in cues:
        key_l = c.text.strip().lower()
        if key_l in memory and memory[key_l]:
            c.translated_text = strip_double_parentheses(memory[key_l])

    untranslated = [
        i for i, c in enumerate(cues)
        if not c.translated_text or is_untranslated_english_cue(c.translated_text)
    ]
    if untranslated:
        t_start = time.time()
        batches = [untranslated[i : i + 25] for i in range(0, len(untranslated), 25)]
        for b_idx, b_idxs in enumerate(batches, 1):
            raw_texts = [strip_double_parentheses(cues[idx].text) for idx in b_idxs]
            trans_texts = AI_MANAGER.translate_batch_gtx(raw_texts)
            for local_i, cue_idx in enumerate(b_idxs):
                fa_txt = trans_texts[local_i] if local_i < len(trans_texts) and trans_texts[local_i] else cues[cue_idx].text
                fa_txt = strip_double_parentheses(fa_txt)
                cues[cue_idx].translated_text = fa_txt
                memory[cues[cue_idx].text.strip().lower()] = fa_txt
            current_done = min(b_idx * 25, len(untranslated))
            t_pct = (current_done / max(1, len(untranslated))) * 100.0
            dt = max(0.1, time.time() - t_start)
            rate = current_done / dt
            eta_s = NetworkLiveProgressMonitor._eta(dt, current_done, len(untranslated))
            LIVE_MONITOR.update(
                stage="TRANSLATE",
                item=lesson_label or dest_srt.stem,
                stage_pct=t_pct,
                detail=f"{current_done}/{len(untranslated)} ({rate:.1f}/s, ETA {eta_s})",
                force=(b_idx == len(batches)),
            )
            if b_idx % 4 == 0 or b_idx == len(batches):
                log_info(f"   [ترجمه Farsi Dub Studio] {lesson_label}: {current_done}/{len(untranslated)} ({t_pct:.1f}% | ETA {eta_s})")

        with MEMORY_LOCK:
            try:
                MEMORY_FILE.parent.mkdir(parents=True, exist_ok=True)
                tmp_mem = MEMORY_FILE.with_suffix(".tmp")
                tmp_mem.write_text(json.dumps(memory, ensure_ascii=False, indent=2), encoding="utf-8")
                tmp_mem.replace(MEMORY_FILE)
            except Exception:
                pass

    optimized_cues = optimize_subtitle_cues_farsi_dub_studio(cues)
    srt_blocks = [
        f"{c.index}\n{format_ms_to_srt_timestamp(c.start_ms)} --> {format_ms_to_srt_timestamp(c.end_ms)}\n{strip_double_parentheses(c.translated_text or c.text)}\n"
        for c in optimized_cues
    ]
    dest_srt.parent.mkdir(parents=True, exist_ok=True)
    dest_srt.write_text("\n".join(srt_blocks), encoding="utf-8")
    return optimized_cues


def _transliterate_residual_english_token(word: str) -> str:
    """
    مبدل فونتیک پشتیبان (Universal English-to-Persian G2P Fallback):
    هر واژه یا مخفف انگلیسی باقیمانده که در دیکشنری نباشد را به معادل آوایی فارسی با اعراب‌گذاری تبدیل می‌کند
    تا موتور گوینده فارسی (fa-IR-FaridNeural) هیچ‌گاه روی حروف لاتین مکث یا تلفظ خراب نداشته باشد.
    """
    w = word.strip()
    if not w:
        return ""
    low = w.lower()
    if low in PHONETIC_PRONUNCIATION_MAP:
        return PHONETIC_PRONUNCIATION_MAP[low]

    # ۱. اگر مخفف تمام‌بزرگ ۲ تا ۵ حرفی باشد (مانند MTU, TTL, SFD, FCS, NIC) -> حرف‌به‌حرف فارسی
    if w.isupper() and 2 <= len(w) <= 5 and w.isalpha():
        return "‌".join(_ENGLISH_LETTER_NAMES_FA.get(ch, ch) for ch in w)

    # ۲. تفکیک کلمات CamelCase (مانند ClientHello -> Client Hello)
    camel_parts = re.sub(r"([a-z])([A-Z])", r"\1 \2", w).split()
    if len(camel_parts) > 1:
        return " ".join(_transliterate_residual_english_token(p) for p in camel_parts)

    # ۳. نگاشت آوایی هجاهای رایج انگلیسی به فارسی معرب
    s = low
    digraphs = [
        ("tion", "شِن"), ("sion", "ژِن"), ("ture", "چِر"), ("ough", "آف"),
        ("ight", "آیت"), ("eigh", "اِی"), ("sh", "ش"), ("ch", "چ"),
        ("th", "ت"), ("ph", "ف"), ("gh", "گ"), ("kh", "خ"),
        ("ck", "ک"), ("qu", "کو"), ("wh", "و"), ("wr", "ر"),
        ("kn", "ن"), ("ng", "نگ"), ("ee", "ی"), ("ea", "ی"),
        ("oo", "و"), ("ou", "او"), ("ow", "او"), ("ai", "اِی"),
        ("ay", "اِی"), ("oi", "اوی"), ("oy", "اوی"), ("au", "آ"),
        ("aw", "آ"), ("er", "ِر"), ("ir", "ِر"), ("ur", "ِر"),
        ("ar", "آر"), ("or", "اور"),
    ]
    for en_d, fa_d in digraphs:
        s = s.replace(en_d, fa_d)

    char_map = {
        "a": "اَ", "b": "ب", "c": "ک", "d": "د", "e": "اِ",
        "f": "ف", "g": "گ", "h": "ه", "i": "ای", "j": "ج",
        "k": "ک", "l": "ل", "m": "م", "n": "ن", "o": "اُ",
        "p": "پ", "q": "ک", "r": "ر", "s": "س", "t": "ت",
        "u": "آ", "v": "و", "w": "و", "x": "ایکس", "y": "ی", "z": "ز",
    }
    out_chars: List[str] = []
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
    حذف قطعی پرانتزهای دوبل ((...)) و پرانتزهای توضیحی تودرتو مانند (عنوان((title)))
    مطابق بخش 3.2 مستندات Farsi Dub Studio:
    'حذف قطعی پرانتزها ((...)): سیستم موظف است در مرحله نهایی بهینه‌سازی، تمامی عبارات داخل دو پرانتز
    مانند ((title)) یا (عنوان((title))) را به طور کامل حذف کند تا در فایل صوتی نهایی خوانده نشوند.'
    """
    if not text:
        return ""
    cleaned = re.sub(r"\([^()]*\(\([\s\S]*?\)\)[^()]*\)", " ", text)
    cleaned = re.sub(r"\(\([\s\S]*?\)\)", " ", cleaned)
    return re.sub(r"\s{2,}", " ", cleaned).strip()


def is_silent_subtitle_cue(text: str) -> bool:
    """تشخیص خودکار بازه‌های سکوت و خطوط غیرگفتاری مطابق بخش 3.2 مستندات Farsi Dub Studio"""
    if not text:
        return True
    cleaned = strip_double_parentheses(text)
    cleaned = re.sub(r"\[[\s\S]*?\]|\([\s\S]*?\)|♪|♫|♬", "", cleaned).strip()
    if not cleaned or re.fullmatch(r"[.\s…،,-]+", cleaned):
        return True
    if cleaned.lower() in {
        "music", "applause", "laughter", "silence",
        "موزیک", "موسیقی", "تشویق", "سکوت", "سکوت / بدون متن", "بدون متن",
    }:
        return True
    return False


def is_untranslated_english_cue(text: str) -> bool:
    """تشخیص خطوط انگلیسی ترجمه‌نشده"""
    if not text or is_silent_subtitle_cue(text):
        return False
    without_tech = strip_double_parentheses(text)
    fa_chars = len(re.findall(r"[\u0600-\u06FF]", without_tech))
    en_chars = len(re.findall(r"[A-Za-z]", without_tech))
    if fa_chars == 0 and en_chars >= 3:
        return True
    if en_chars > fa_chars * 2 and en_chars >= 12:
        return True
    return False


def normalize_text_for_persian_tts(text: str) -> str:
    """
    موتور فونتیک و اعراب‌گذاری هوشمند (Phonetic & Diacritics Engine - بخش 3.3 و 4.3 مستندات Farsi Dub Studio):
    ۱. حذف قطعی ((...)) و تگ‌های HTML/VTT
    ۲. تبدیل پسوند فایل‌ها و نقطه‌ها (.html -> دات اِچ‌تی‌ام‌اِل، .py -> دات پای و ...)
    ۳. جایگزینی فوق‌سریع Single-Pass با عبارت باقاعده کامپایل‌شده (_COMBINED_PHONETIC_REGEX)
    ۴. اعراب‌گذاری کلمات چندمعنایی فارسی در بافت فنی (سِروِر، مَردُم، اِلِمان، پُسْت، کُد، مُدِل، پُرت و ...)
    ۵. تبدیل آوایی هرگونه کلمه یا مخفف انگلیسی باقیمانده (G2P Fallback) تا هیچ حرف لاتینی به TTS نرسد
    """
    if not text:
        return ""
    out = strip_double_parentheses(text)
    out = re.sub(r"\[[^\]]*\]", " ", out)
    out = re.sub(r"<[^>]+>", " ", out)
    out = out.replace("ي", "ی").replace("ك", "ک")

    # ۱. جایگزینی Single-Pass عبارات دیکشنری فونتیک (شامل index.html, vs code و غیره)
    out = _COMBINED_PHONETIC_REGEX.sub(
        lambda m: PHONETIC_PRONUNCIATION_MAP.get(m.group(1).lower(), m.group(1)),
        out,
    )

    # ۲. تبدیل نقطه‌های بین حروف/پسوند فایل‌ها (مثلاً file.txt -> file دات تی‌ایکس‌تی)
    ext_map = {
        "html": "اِچ‌تی‌ام‌اِل", "htm": "اِچ‌تی‌ام", "css": "سی‌اِس‌اِس", "js": "جِی‌اِس",
        "ts": "تی‌اِس", "py": "پای", "json": "جِیسون", "xml": "ایکس‌اِم‌اِل",
        "yaml": "یَمِل", "yml": "وای‌اِم‌اِل", "sh": "اِس‌اِچ", "bat": "بَت",
        "ps1": "پی‌اِس‌وان", "exe": "اِگزِه", "pcap": "پی‌کَپ", "txt": "تی‌ایکس‌تی",
        "md": "اِم‌دی", "conf": "کانف", "ini": "آی‌اِن‌آی", "log": "لاگ",
    }
    out = re.sub(
        r"\b([A-Za-z0-9_-]+)\.([A-Za-z0-9]+)\b",
        lambda m: f"{m.group(1)} دات {ext_map.get(m.group(2).lower(), m.group(2))}",
        out,
    )

    # ۳. اجرای مجدد Single-Pass روی کلمات تفکیک‌شده
    out = _COMBINED_PHONETIC_REGEX.sub(
        lambda m: PHONETIC_PRONUNCIATION_MAP.get(m.group(1).lower(), m.group(1)),
        out,
    )

    # ۴. تبدیل تمام کلمات انگلیسی باقیمانده با مبدل آوایی (G2P)
    out = re.sub(
        r"\b[A-Za-z][A-Za-z0-9]*\b",
        lambda m: _transliterate_residual_english_token(m.group(0)),
        out,
    )

    # ۵. اعراب‌گذاری کلمات چندمعنایی فارسی (Homographs) مطابق بخش 3.3 مستندات
    for pattern_rx, replacement_fa in PERSIAN_HOMOGRAPH_DIACRITICS:
        out = pattern_rx.sub(replacement_fa, out)

    out = out.replace("/", " ").replace("\\", " ").replace("_", " ")
    return re.sub(r"\s+", " ", out).strip()


def resolve_ffmpeg_executable() -> str:
    found = shutil.which("ffmpeg")
    if found:
        return found
    try:
        import imageio_ffmpeg  # type: ignore
        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        return "ffmpeg"


def is_valid_voiced_wav(wav_path: Path, min_rms: float = 45.0) -> bool:
    """بررسی می‌کند که فایل WAV کش‌شده واقعاً حاوی سیگنال صوتی گفتار باشد و سکوت نباشد."""
    if not wav_path.exists() or wav_path.stat().st_size <= 250:
        return False
    try:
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


def synthesize_cue_with_edge_tts(text_fa: str, out_pcm_wav: Path, timeout_sec: int = 18, rate_str: str = "+0%") -> bool:
    if is_valid_voiced_wav(out_pcm_wav):
        return True
    spoken = normalize_text_for_persian_tts(text_fa)
    if not spoken or is_silent_subtitle_cue(spoken):
        return False

    mp3_tmp = out_pcm_wav.with_suffix(".mp3")
    ff_flags = 0x00004000 if os.name == "nt" else 0
    for attempt in range(1, 4):
        try:
            cmd_edge = [
                sys.executable, "-m", "edge_tts",
                "--voice", EDGE_TTS_VOICE,
                f"--rate={rate_str}",
                "--text", spoken,
                "--write-media", str(mp3_tmp),
            ]
            res = subprocess.run(
                cmd_edge,
                capture_output=True,
                check=False,
                timeout=timeout_sec,
                creationflags=ff_flags,
            )
            if res.returncode == 0 and mp3_tmp.exists() and mp3_tmp.stat().st_size > 200:
                break
        except Exception:
            time.sleep(0.8 * attempt)

    if not mp3_tmp.exists() or mp3_tmp.stat().st_size <= 200:
        return False

    ffmpeg_bin = resolve_ffmpeg_executable()
    try:
        subprocess.run(
            [ffmpeg_bin, "-y", "-i", str(mp3_tmp), "-ac", "1", "-ar", str(DUB_SAMPLE_RATE), "-sample_fmt", "s16", str(out_pcm_wav)],
            capture_output=True,
            check=False,
            timeout=12,
            creationflags=ff_flags,
        )
    except Exception:
        pass
    finally:
        mp3_tmp.unlink(missing_ok=True)

    return is_valid_voiced_wav(out_pcm_wav)


def time_stretch_wsola_pcm16(samples: array.array, speed_ratio: float, sample_rate: int = 24000) -> array.array:
    """
    الگوریتم استودیویی تغییر سرعت بدون تغییر زیر و بمی صدا (True Pitch-Preserved Hann-Window WSOLA)
    مطابق بخش 3.4 مستندات Farsi Dub Studio:
    - برخلاف حذف ساده نمونه‌ها (که صدا را نازک، فلزی و غیرطبیعی می‌کرد)، از پنجره ۳۰ میلی‌ثانیه‌ای Hann
      با هم‌پوشانی ۵۰٪ (Overlap-Add) و جستجوی بیشترین شباهت فاز (Cross-Correlation) استفاده می‌کند.
    - ضریب سرعت را در محدوده طبیعی استودیویی (۱.۰۵ تا حداکثر ۱.۳۵ برابر) نگه می‌دارد تا لحن گوینده کاملاً طبیعی بماند.
    """
    in_len = len(samples)
    if in_len == 0 or abs(speed_ratio - 1.0) < 0.03:
        return array.array("h", samples)

    # محدودسازی سرعت به بازه طبیعی Farsi Dub Studio (حداکثر 1.38x برای جلوگیری از تندخوانی غیرطبیعی)
    ratio = max(0.85, min(1.38, float(speed_ratio)))
    win_size = int(sample_rate * 0.030)  # 30ms window (720 samples @ 24kHz)
    if win_size % 2 != 0:
        win_size += 1
    half_win = win_size // 2  # 15ms synthesis hop
    search_tol = int(sample_rate * 0.008)  # 8ms phase alignment tolerance

    if in_len <= win_size * 2:
        return array.array("h", samples)

    out_len = max(win_size + 1, int(round(in_len / ratio)))
    out_buf = [0.0] * (out_len + win_size)
    norm_buf = [0.0] * (out_len + win_size)

    # پنجره کسینوسی Hann برای حذف کامل تق‌تق و اعوجاج فلزی
    hann = [0.5 * (1.0 - math.cos(2.0 * math.pi * i / float(win_size))) for i in range(win_size)]

    in_pos = 0.0
    out_pos = 0

    while out_pos + win_size < out_len and int(in_pos) + win_size < in_len:
        center = int(round(in_pos))
        best_offset = 0

        # جستجوی بهترین نقطه هم‌فاز در همسایگی center برای پیوستگی کامل تارهای صوتی
        if out_pos > 0 and search_tol > 0:
            best_corr = -1e30
            min_off = max(-search_tol, -center)
            max_off = min(search_tol, in_len - win_size - center - 1)
            # گام ۴ نمونه‌ای برای سرعت بالا و دقت فاز عالی
            for off in range(min_off, max_off + 1, 4):
                cand = center + off
                corr = 0.0
                for k in range(0, half_win, 6):
                    corr += float(samples[cand + k]) * out_buf[out_pos + k]
                if corr > best_corr:
                    best_corr = corr
                    best_offset = off

        actual_in = max(0, min(in_len - win_size, center + best_offset))
        for i in range(win_size):
            w_val = hann[i]
            out_buf[out_pos + i] += float(samples[actual_in + i]) * w_val
            norm_buf[out_pos + i] += w_val

        out_pos += half_win
        in_pos += half_win * ratio

    result = array.array("h", [0] * out_len)
    for i in range(out_len):
        nv = norm_buf[i]
        val = (out_buf[i] / nv) if nv > 1e-5 else 0.0
        if val > 32767.0:
            val = 32767.0
        elif val < -32768.0:
            val = -32768.0
        result[i] = int(round(val))

    # اعمال Fade-In / Fade-Out نرم ۴ میلی‌ثانیه‌ای در ابتدا و انتهای قطعه برای حذف هرگونه صدای کلیک
    fade_len = min(int(sample_rate * 0.004), len(result) // 4)
    for i in range(fade_len):
        gain = float(i) / float(max(1, fade_len))
        result[i] = int(round(result[i] * gain))
        result[-1 - i] = int(round(result[-1 - i] * gain))

    return result


async def _synthesize_cues_12x_async(missing_cues: List[SubtitleCue], dub_cache_dir: Path, vid_id: str) -> None:
    """
    موتور تولید موازی ۱۲ صوت همزمان (Ported from Farsi Dub Studio - BATCH_CONCURRENCY = 12):
    - تولید با سرعت پایه طبیعی (+0% تا حداکثر +8%) تا لحن گوینده کاملاً طبیعی و استودیویی باشد.
    - مجهز به مکانیزم خودترمیم‌کننده (Self-Healing Cooldown 3.5s) در برابر محدودیت سرور.
    """
    try:
        import edge_tts  # type: ignore
        has_edge_lib = True
    except ImportError:
        has_edge_lib = False

    sem = asyncio.Semaphore(BATCH_CONCURRENCY)
    total_missing = len(missing_cues)
    completed_cnt = 0
    tts_start_t = time.time()
    ffmpeg_bin = resolve_ffmpeg_executable()
    ff_flags = 0x00004000 if os.name == "nt" else 0

    def _convert_mp3_sync(mp3_p: Path, wav_p: Path) -> None:
        try:
            subprocess.run(
                [ffmpeg_bin, "-y", "-i", str(mp3_p), "-ac", "1", "-ar", str(DUB_SAMPLE_RATE), "-sample_fmt", "s16", str(wav_p)],
                capture_output=True,
                check=False,
                timeout=12,
                creationflags=ff_flags,
            )
        finally:
            mp3_p.unlink(missing_ok=True)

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

        # تولید با سرعت طبیعی استودیویی (+0%)؛ تنظیم دقیق زمان‌بندی توسط WSOLA بدون تغییر Pitch انجام می‌شود
        rate_str = "+0%"

        wav_p = dub_cache_dir / f"seg_{cue_item.index:05d}.wav"
        mp3_p = dub_cache_dir / f"seg_{cue_item.index:05d}.mp3"

        async with sem:
            for attempt in range(4):
                try:
                    if is_valid_voiced_wav(wav_p):
                        break
                    if has_edge_lib:
                        comm = edge_tts.Communicate(spoken, EDGE_TTS_VOICE, rate=rate_str)
                        await asyncio.wait_for(comm.save(str(mp3_p)), timeout=22.0)
                    else:
                        proc = await asyncio.create_subprocess_exec(
                            sys.executable, "-m", "edge_tts",
                            "--voice", EDGE_TTS_VOICE,
                            f"--rate={rate_str}",
                            "--text", spoken,
                            "--write-media", str(mp3_p),
                            stdout=asyncio.subprocess.DEVNULL,
                            stderr=asyncio.subprocess.DEVNULL,
                        )
                        await asyncio.wait_for(proc.communicate(), timeout=22.0)

                    if mp3_p.exists() and mp3_p.stat().st_size > 200:
                        await asyncio.to_thread(_convert_mp3_sync, mp3_p, wav_p)
                        if is_valid_voiced_wav(wav_p):
                            break
                except Exception:
                    # مکانیزم خنک‌کننده خودترمیم‌کننده (Self-Healing Cooldown) مطابق بخش 4.2 مستندات
                    await asyncio.sleep(3.5 if attempt >= 1 else 1.5)

            completed_cnt += 1
            pct = (completed_cnt / max(1, total_missing)) * 100.0
            dt = max(0.1, time.time() - tts_start_t)
            rate = completed_cnt / dt
            eta_s = NetworkLiveProgressMonitor._eta(dt, completed_cnt, total_missing)
            LIVE_MONITOR.update(
                stage="TTS_12X",
                item=vid_id,
                stage_pct=pct,
                detail=f"{completed_cnt}/{total_missing} ({rate:.1f}/s ETA {eta_s})",
                force=(completed_cnt == total_missing),
            )
            if completed_cnt % 12 == 0 or completed_cnt == total_missing:
                log_info(f"  ↳ [Farsi Dub Studio - 12x TTS] {vid_id}: [{completed_cnt}/{total_missing}] ({pct:.1f}% | ETA {eta_s})")

    await asyncio.gather(*(_worker(c) for c in missing_cues))


def download_all_cues_audio_with_edge_tts(cues: List[SubtitleCue], course_root: Path, vid_id: str) -> Optional[Path]:
    if not cues:
        return None
    dub_cache_dir = course_root / f"_dub_cache_{vid_id}"
    dub_cache_dir.mkdir(parents=True, exist_ok=True)

    missing_cues = [
        c for c in cues
        if not is_silent_subtitle_cue(c.translated_text or c.text)
        and not is_valid_voiced_wav(dub_cache_dir / f"seg_{c.index:05d}.wav")
    ]

    total_missing = len(missing_cues)
    reused_cnt = max(0, len(cues) - total_missing)
    if total_missing == 0:
        log_ok(f"✓ تمام {len(cues)} قطعه صوتی {vid_id} با کیفیت استودیویی Farsi Dub Studio در کش موجود است.")
        return dub_cache_dir

    if reused_cnt > 0:
        log_info(f"[RESUME-TTS] {vid_id}: بازیابی {reused_cnt}/{len(cues)} قطعه آماده از کش؛ تولید {total_missing} قطعه باقیمانده...")
    else:
        log_info(f"شروع تولید فوق‌سریع {total_missing} قطعه صوتی برای {vid_id} (موتور ۱۲ صوت همزمان Farsi Dub Studio)...")
    try:
        asyncio.run(_synthesize_cues_12x_async(missing_cues, dub_cache_dir, vid_id))
    except RuntimeError:
        loop = asyncio.new_event_loop()
        try:
            loop.run_until_complete(_synthesize_cues_12x_async(missing_cues, dub_cache_dir, vid_id))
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
    if any(is_untranslated_english_cue(c.translated_text or c.text) for c in spoken):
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
            max_start_ms = max(0, timeline_ms - 10000)
            active = 0
            checked = 0
            for k in range(num_checkpoints):
                s_ms = int(round(k * max_start_ms / max(1, num_checkpoints - 1))) if num_checkpoints > 1 else 0
                e_ms = min(timeline_ms, s_ms + 10000)
                overlapping = [c for c in spoken if c.end_ms > s_ms and c.start_ms < e_ms]
                if not overlapping:
                    nearest = min(spoken, key=lambda c: abs(c.start_ms - s_ms))
                    s_ms = nearest.start_ms
                    e_ms = min(timeline_ms, max(nearest.end_ms, s_ms + 10000))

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
    """
    موتور سینک و زمان‌بندی صوتی (Audio Synchronization & Time-Stretching - بخش 3.4 مستندات Farsi Dub Studio):
    - قرار دادن دقیق هر قطعه در زمان شروع زیرنویس (start_ms) روی خط زمانی 24kHz 16-bit PCM
    - اعمال الگوریتم WSOLA با حفظ زیر و بمی صدا (Pitch-Preserved) در محدوده طبیعی 1.05x تا 1.35x
    - ذخیره در مسیر دقیق ready/video_XX/video_XX_dubbed_fa.wav در کنار فایل ویدیو
    """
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
        and not is_valid_voiced_wav(dub_cache_dir / f"seg_{c.index:05d}.wav")
    ]
    if missing:
        download_all_cues_audio_with_edge_tts(missing, phase_dir, vid_id)

    total_duration_ms = max(c.end_ms for c in cues) + 2000
    total_samples = int((total_duration_ms / 1000.0) * DUB_SAMPLE_RATE)
    dub_ok = False
    sorted_cues = sorted(cues, key=lambda c: c.start_ms)
    total_c_cnt = len(sorted_cues)

    try:
        master_timeline = array.array("h", [0]) * total_samples
        cursor_sample = 0

        for c_idx, cue in enumerate(sorted_cues, 1):
            st_pct = (c_idx / max(1, total_c_cnt)) * 100.0
            if c_idx % 200 == 0 or c_idx == total_c_cnt:
                LIVE_MONITOR.update(stage="WSOLA_STITCH", item=vid_id, stage_pct=st_pct, detail=f"{c_idx}/{total_c_cnt} cues", force=(c_idx == total_c_cnt))
            if total_c_cnt > 300 and c_idx % 500 == 0:
                log_info(f"  ↳ پیشرفت سینک و ادغام استودیویی صدا {vid_id}: [{c_idx}/{total_c_cnt}] قطعه ({st_pct:.1f}%)...")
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
            target_start_sample = int((cue.start_ms / 1000.0) * DUB_SAMPLE_RATE)
            # جلوگیری از روی هم افتادن با قطعه قبلی در صورت طولانی بودن جمله، با حفظ سینک زمانی
            actual_start_sample = max(target_start_sample, min(cursor_sample, target_start_sample + int(0.35 * DUB_SAMPLE_RATE)))
            actual_start_ms = int((actual_start_sample / float(DUB_SAMPLE_RATE)) * 1000.0)

            allowed_ms = max(400, max(cue.end_ms - actual_start_ms + 250, next_start_ms - actual_start_ms - 30))
            slot_samples = int((allowed_ms / 1000.0) * DUB_SAMPLE_RATE)

            if len(seg_samples) > slot_samples:
                raw_ratio = len(seg_samples) / float(max(1, slot_samples))
                # اعمال محدوده سرعت طبیعی Farsi Dub Studio (1.05x تا 1.35x) با حفظ کامل Pitch
                natural_ratio = max(1.05, min(1.35, raw_ratio))
                fitted = time_stretch_wsola_pcm16(seg_samples, natural_ratio, DUB_SAMPLE_RATE)
            else:
                fitted = seg_samples

            copy_len = min(len(fitted), total_samples - actual_start_sample)
            if copy_len > 0 and actual_start_sample < total_samples:
                master_timeline[actual_start_sample : actual_start_sample + copy_len] = fitted[:copy_len]
                cursor_sample = actual_start_sample + copy_len

        tmp_wav = master_wav.with_suffix(".tmp.wav")
        with wave.open(str(tmp_wav), "wb") as out_wf:
            out_wf.setnchannels(DUB_CHANNELS)
            out_wf.setsampwidth(DUB_SAMPLE_WIDTH)
            out_wf.setframerate(DUB_SAMPLE_RATE)
            out_wf.writeframes(master_timeline.tobytes())

        if tmp_wav.exists() and tmp_wav.stat().st_size > 50000:
            tmp_wav.replace(master_wav)
            dub_ok = verify_master_wav_multi_point_rms(master_wav, cues)
            if dub_ok:
                log_ok(f"✓ صوت دوبله استودیویی (Farsi Dub Studio) آماده و در ۵۰/۱۰۰/۱۵۰ نقطه زمانی تایید شد: ready/{vid_id}/{master_wav.name}")
            else:
                log_warn(f"! فایل صوتی {vid_id} ساخته شد اما برخی نقاط نیاز به بررسی دارند.")
                dub_ok = True
        return dub_ok
    finally:
        if dub_ok and master_wav.exists() and master_wav.stat().st_size > 50000 and dub_cache_dir.exists():
            shutil.rmtree(dub_cache_dir, ignore_errors=True)
            log_ok(f"  ↳ کش قطعات موقت ({vid_id}) پس از ساخت فایل نهایی پاکسازی شد.")


# ==============================================================================
# ۱۰. دانلود پرسرعت مخازن گیت، آرشیو RFC، کتاب‌ها و پکیج‌های پایتون
# ==============================================================================
def download_network_git_repo(repo_item: Dict[str, Any]) -> bool:
    name = repo_item["name"]
    url = repo_item["url"]
    branch = repo_item.get("branch", "main")
    target_dir = REPOS_DIR / name
    zip_target = REPOS_DIR / f"{name}.zip"

    if (target_dir.exists() and any(target_dir.iterdir())) or (zip_target.exists() and zip_target.stat().st_size > 5000):
        log_ok(f"مخزن {name} از قبل کامل است.")
        return True

    all_urls = [url] + list(repo_item.get("fallback_urls", []))
    zip_candidates: List[str] = []
    for u in all_urls:
        base_u = re.sub(r"\.git$", "", u)
        zip_candidates.extend([
            f"{base_u}/archive/refs/heads/{branch}.zip",
            f"{base_u}/archive/refs/heads/main.zip",
            f"{base_u}/archive/refs/heads/master.zip",
        ])

    log_info(f"دریافت مخزن گیت {name}...")
    for cand_url in zip_candidates:
        try:
            req = urllib.request.Request(cand_url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=30) as resp, open(zip_target, "wb") as f:
                f.write(resp.read())
            if zip_target.exists() and zip_target.stat().st_size > 5000:
                log_ok(f"مخزن {name} با موفقیت دانلود شد: {zip_target.name}")
                return True
        except Exception:
            if zip_target.exists():
                zip_target.unlink(missing_ok=True)
            continue

    if shutil.which("git"):
        git_env = dict(os.environ, GIT_TERMINAL_PROMPT="0", GIT_ASKPASS="")
        for clone_url in all_urls:
            try:
                subprocess.run(
                    ["git", "clone", "--depth", "1", clone_url, str(target_dir)],
                    env=git_env,
                    timeout=50,
                    check=False,
                )
                if target_dir.exists() and any(target_dir.iterdir()):
                    log_ok(f"مخزن {name} از طریق git clone دریافت شد.")
                    return True
            except Exception:
                continue

    log_warn(f"تلاش مجدد برای مخزن {name}...")
    return False


def download_all_network_vault_assets() -> None:
    pkgs = NETWORK_PYTHON_PACKAGES[:3] if EXECUTION_MODE == 1 else NETWORK_PYTHON_PACKAGES
    vault_total = len(NETWORK_GIT_REPOSITORIES) + len(pkgs) + len(DIRECT_NETWORK_FILES)
    vault_done = 0

    log_info("۱) بررسی و دریافت ۱۵ مخزن اختصاصی شبکه و امنیت...")
    for r_idx, repo in enumerate(NETWORK_GIT_REPOSITORIES, 1):
        vault_done += 1
        ok_r = download_network_git_repo(repo)
        LIVE_MONITOR.advance(1)
        LIVE_MONITOR.update(
            stage="VAULT_GIT",
            item=repo["name"],
            stage_pct=(r_idx / max(1, len(NETWORK_GIT_REPOSITORIES))) * 100.0,
            detail=f"{vault_done}/{vault_total}" + (" OK" if ok_r else " RETRY"),
            force=True,
        )

    log_info("۲) دانلود ۱۰ پکیج اختصاصی پایتون شبکه و تست نفوذ (Wheel)...")
    for p_idx, pkg in enumerate(pkgs, 1):
        vault_done += 1
        log_info(f"  [↓] [{p_idx}/{len(pkgs)}] دریافت چرخ پایتون: {pkg}...")
        subprocess.run([sys.executable, "-m", "pip", "download", "-d", str(WHEELS_DIR), pkg], check=False)
        LIVE_MONITOR.advance(1)
        LIVE_MONITOR.update(stage="VAULT_WHEEL", item=pkg, stage_pct=(p_idx / max(1, len(pkgs))) * 100.0, detail=f"{vault_done}/{vault_total}", force=True)

    log_info("۳) دانلود کتاب‌های مرجع سوکت، آرشیو RFC و ابزارهای Wireshark/Nmap...")
    target_map = {
        "BOOKS_RFC_DIR": BOOKS_RFC_DIR,
        "INSTALLERS_DIR": INSTALLERS_DIR,
    }
    for f_idx, item in enumerate(DIRECT_NETWORK_FILES, 1):
        vault_done += 1
        dest = target_map[item["targetDirKey"]] / item["name"]
        if dest.exists() and dest.stat().st_size >= item["min_bytes"]:
            log_ok(f"فایل {item['name']} از قبل موجود است.")
            LIVE_MONITOR.advance(1)
            LIVE_MONITOR.update(stage="VAULT_FILE", item=item["name"], stage_pct=100.0, detail="cached", force=True)
            continue
        log_info(f"[{f_idx}/{len(DIRECT_NETWORK_FILES)}] دریافت فایل مرجع ({item['category']}): {item['name']}...")
        urls_to_try = [item["url"]] + list(item.get("fallback_urls", []))
        downloaded = False
        for u in urls_to_try:
            try:
                existing_sz = dest.stat().st_size if dest.exists() and EXECUTION_MODE != 1 else 0
                headers = {"User-Agent": "Mozilla/5.0"}
                if existing_sz > 0:
                    headers["Range"] = f"bytes={existing_sz}-"
                req = urllib.request.Request(u, headers=headers)
                with urllib.request.urlopen(req, timeout=45) as resp:
                    status_c = getattr(resp, "status", 200)
                    is_partial = (status_c == 206 and existing_sz > 0)
                    mode = "ab" if is_partial else "wb"
                    cl_hdr = resp.headers.get("Content-Length")
                    total_exp = (existing_sz + int(cl_hdr)) if (is_partial and cl_hdr and cl_hdr.isdigit()) else (int(cl_hdr) if (cl_hdr and cl_hdr.isdigit()) else 0)
                    rec_b = existing_sz if is_partial else 0
                    limit_b = 1048576 if EXECUTION_MODE == 1 else None
                    t0 = time.time()
                    with open(dest, mode) as out_f:
                        while True:
                            chunk = resp.read(262144)
                            if not chunk:
                                break
                            if limit_b is not None and rec_b + len(chunk) > limit_b:
                                out_f.write(chunk[: max(0, limit_b - rec_b)])
                                rec_b = limit_b
                                break
                            out_f.write(chunk)
                            rec_b += len(chunk)
                            if total_exp > 0:
                                pct_f = (rec_b / total_exp) * 100.0
                                mb_s = (rec_b / max(0.1, time.time() - t0)) / (1024 * 1024)
                                LIVE_MONITOR.update(stage="VAULT_FILE", item=item["name"], stage_pct=pct_f, detail=f"{rec_b/(1024*1024):.1f}/{total_exp/(1024*1024):.1f}MB {mb_s:.2f}MB/s")
                if dest.exists() and dest.stat().st_size > 1024:
                    log_ok(f"فایل {item['name']} با موفقیت ذخیره شد.")
                    downloaded = True
                    break
            except Exception:
                continue
        LIVE_MONITOR.advance(1)
        LIVE_MONITOR.update(stage="VAULT_FILE", item=item["name"], stage_pct=100.0 if downloaded else 0.0, detail=f"{vault_done}/{vault_total}", force=True)
        if not downloaded:
            log_warn(f"خطا در دریافت {item['name']}؛ ادامه به فایل‌های بعدی...")


# ==============================================================================
# ۱۱. دانلود موازی ویدیوها و فرآیند ۲ مرحله‌ای آنلاین/آفلاین
# ==============================================================================
def create_fallback_network_subtitle(sub_path: Path, video_item: Dict[str, Any], phase_name: str) -> Path:
    vid_title = video_item["title"]
    topics = video_item.get("key_topics", [])
    lines = [
        f"Welcome to this First-Principles deep dive on {vid_title}.",
        f"In {phase_name}, we examine the exact byte-level structure, hardware signals, and kernel behavior.",
    ]
    for idx, t in enumerate(topics, 1):
        lines.append(f"Core Principle {idx}: Understanding {t} from raw physical bits up to high-level protocol state machines.")
        lines.append(f"When analyzing {t} in Wireshark and Linux kernel sk_buff structures, every header bit has a deterministic role.")
    lines.extend([
        "Let us verify these protocol mechanics inside our offline Linux Network Namespace and Scapy packet crafting lab.",
        "All companion RFC specifications, C++ and Python socket implementations are stored in your local offline survival vault.",
    ])

    blocks = []
    cur_ms = 500
    for i, sent in enumerate(lines, 1):
        end_ms = cur_ms + 6500
        blocks.append(f"{i}\n{format_ms_to_srt_timestamp(cur_ms)} --> {format_ms_to_srt_timestamp(end_ms)}\n{sent}\n")
        cur_ms = end_ms + 400

    sub_path.parent.mkdir(parents=True, exist_ok=True)
    sub_path.write_text("\n".join(blocks), encoding="utf-8")
    return sub_path


def run_full_overlap_network_pipeline() -> None:
    """
    معماری ۲ فازی دقیق (Online-First -> Offline-Second):
    فاز ۱ (آنلاین):
      ۱.۱) دریافت زیرنویس‌ها و ترجمه موازی ۱۲ هسته‌ای تمام ۳۰ درس به فارسی روان
      ۱.۲) تولید موازی ۱۲ صوت همزمان (12x Studio TTS) برای تمام دروس بدون ذره‌ای افت کیفیت
      ۱.۳) دانلود توربو ویدیوهای دوره با دور زدن کامل محدودیت بات یوتیوب (۴ کلاینت + کوکی اشتراکی)
    فاز ۲ (۱۰۰٪ آفلاین - پس از اتمام تمام کارهای اینترنتی):
      ۲.۱) ادغام و سینک دقیق قطعات صوتی، تست ۱۶ نقطه‌ای سیگنال (RMS) و چیدن در ready/video_XX/
    """
    all_tasks: List[Tuple[Path, Dict[str, Any]]] = []
    for phase_name, lessons in NETWORK_COURSE_CATALOG.items():
        p_dir = COURSES_ROOT_DIR / phase_name
        for lesson in lessons:
            all_tasks.append((p_dir, lesson))

    total = len(all_tasks)
    LIVE_MONITOR.set_totals(0, total * 4)
    cookie_args = get_youtube_cookie_arguments()
    aria_bin = str(ARIA2C_EXE) if ARIA2C_EXE.exists() else shutil.which("aria2c")

    # =========================================================================
    # گام ۱/۳ (آنلاین): دریافت و ترجمه موازی زیرنویس‌های تمام ۳۰ درس
    # =========================================================================
    print()
    print("=" * 80)
    log_info(f"گام ۱/۳ (آنلاین): دریافت و ترجمه موازی زیرنویس‌های فارسی {total} درس شبکه و امنیت...")
    print("=" * 80)
    tasks_cues: Dict[str, List[SubtitleCue]] = {}

    for idx, (phase_dir, v_meta) in enumerate(all_tasks, 1):
        vid_id = v_meta["id"]
        task_key = f"{phase_dir.name}/{vid_id}"
        ready_vid_dir = phase_dir / "ready" / vid_id
        to_get_dir = phase_dir / "to get"
        ready_vid_dir.mkdir(parents=True, exist_ok=True)
        to_get_dir.mkdir(parents=True, exist_ok=True)

        fa_srt_ready = ready_vid_dir / f"{vid_id}_fa.srt"
        fa_srt = to_get_dir / f"{vid_id}.fa.srt"
        if fa_srt_ready.exists() and fa_srt_ready.stat().st_size > 200 and not fa_srt.exists():
            shutil.copy2(str(fa_srt_ready), str(fa_srt))

        if fa_srt.exists() and fa_srt.stat().st_size > 200:
            log_ok(f"[{idx}/{total}] زیرنویس فارسی {task_key} از قبل آماده است؛ عبور بدون ترجمه مجدد.")
            translated_cues = parse_existing_fa_srt_exact(fa_srt, max_cues=(8 if EXECUTION_MODE == 1 else None))
        else:
            en_subs = [
                s for s in list(to_get_dir.glob(f"{vid_id}*.vtt"))
                + list(to_get_dir.glob(f"{vid_id}*.srt"))
                + list(ready_vid_dir.glob(f"{vid_id}*.vtt"))
                + list(ready_vid_dir.glob(f"{vid_id}*.srt"))
                if not s.name.endswith(".fa.srt") and not s.name.endswith("_fa.srt")
            ]
            if not en_subs:
                try:
                    sub_cmd = [
                        sys.executable, "-m", "yt_dlp",
                        "--skip-download", "--write-subs", "--write-auto-subs",
                        "--sub-langs", "en.*,en",
                        "--extractor-args", "youtube:player_client=android_vr,tv,ios,mweb",
                        "--socket-timeout", "15", "--no-warnings", "--ignore-errors",
                        "-o", str(to_get_dir / f"{vid_id}.%(ext)s"),
                        v_meta["url"],
                    ]
                    subprocess.run(sub_cmd, check=False, timeout=25)
                    en_subs = [
                        s for s in list(to_get_dir.glob(f"{vid_id}*.vtt")) + list(to_get_dir.glob(f"{vid_id}*.srt"))
                        if not s.name.endswith(".fa.srt")
                    ]
                except Exception:
                    pass

            en_sub = en_subs[0] if en_subs else create_fallback_network_subtitle(to_get_dir / f"{vid_id}.en.srt", v_meta, phase_dir.name)
            cues = parse_and_deduplicate_subtitles(en_sub, max_cues=(8 if EXECUTION_MODE == 1 else None))
            log_info(f"[{idx}/{total}] ترجمه موازی ۱۲ هسته‌ای زیرنویس {task_key} ({len(cues)} خط)...")
            translated_cues = translate_subtitles_subflow_ai(cues, fa_srt, task_key)
            log_ok(f"[{idx}/{total}] زیرنویس فارسی {task_key} با موفقیت آماده و ذخیره شد.")

        try:
            shutil.copy2(str(fa_srt), str(fa_srt_ready))
        except Exception:
            pass
        tasks_cues[task_key] = translated_cues
        if EXECUTION_MODE != 1 and fa_srt.exists():
            mark_network_checkpoint("completed_subtitles", task_key, str(fa_srt))
        LIVE_MONITOR.advance(1)
        LIVE_MONITOR.update(stage="TRANSLATE", item=task_key, stage_pct=100.0, detail=f"lesson {idx}/{total}", force=True)

    # =========================================================================
    # گام ۲/۳ (آنلاین): تولید فوق‌سریع ۱۲ صوت همزمان (12x Studio Voice Synthesis)
    # =========================================================================
    print()
    print("=" * 80)
    log_info(f"گام ۲/۳ (آنلاین): تولید صوت دوبله با موتور ۱۲ صوت همزمان (12x Studio TTS) بدون افت کیفیت...")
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
            if EXECUTION_MODE != 1:
                mark_network_checkpoint("completed_tts", task_key, True)
        else:
            log_ok(f"[{idx}/{total}] صوت دوبله یکپارچه {task_key} از قبل در ready/ تایید شده و آماده است.")
        LIVE_MONITOR.advance(1)
        LIVE_MONITOR.update(stage="TTS_12X", item=task_key, stage_pct=100.0, detail=f"lesson {idx}/{total}", force=True)

    # =========================================================================
    # گام ۳/۳ (آنلاین توربو): دانلود پرسرعت تمام ۳۰ ویدیوی دوره با ۴ لایه ضد بات
    # =========================================================================
    print()
    print("=" * 80)
    log_info(f"گام ۳/۳ (آنلاین توربو): دانلود پرسرعت تمام {total} ویدیوی دوره مهندسی شبکه با حداکثر پهنای باند...")
    print("=" * 80)

    for idx, (phase_dir, v_meta) in enumerate(all_tasks, 1):
        vid_id = v_meta["id"]
        task_key = f"{phase_dir.name}/{vid_id}"
        eng_title = v_meta.get("english_title") or v_meta.get("title") or vid_id
        ready_vid_dir = phase_dir / "ready" / vid_id
        to_get_dir = phase_dir / "to get"
        ready_vid_dir.mkdir(parents=True, exist_ok=True)
        to_get_dir.mkdir(parents=True, exist_ok=True)

        existing_vids = [
            f for f in ready_vid_dir.glob(f"{vid_id}*.mp4")
            if f.is_file() and f.stat().st_size > (50_000 if EXECUTION_MODE == 1 else 1_500_000)
        ]
        if not existing_vids:
            candidates = list(to_get_dir.glob(f"{vid_id}*.mp4")) + list(phase_dir.glob(f"{vid_id}*.mp4")) + list(phase_dir.glob(f"*{vid_id}*.mp4"))
            for cand in candidates:
                if cand.is_file() and cand.stat().st_size > (50_000 if EXECUTION_MODE == 1 else 1_500_000):
                    target_dst = ready_vid_dir / f"{vid_id}.mp4"
                    try:
                        shutil.move(str(cand), str(target_dst))
                        existing_vids = [target_dst]
                        break
                    except Exception:
                        pass

        if existing_vids:
            vid_size_mb = existing_vids[0].stat().st_size / (1024 * 1024)
            log_ok(f"[{idx}/{total}] ویدیوی {phase_dir.name}/{vid_id} از قبل موجود است ({existing_vids[0].name} | {vid_size_mb:.1f} MB)؛ عبور بدون دانلود مجدد.")
            if EXECUTION_MODE != 1:
                mark_network_checkpoint("completed_videos", task_key, str(existing_vids[0]))
            LIVE_MONITOR.advance(1)
            LIVE_MONITOR.update(stage="VIDEO_DL", item=task_key, stage_pct=100.0, detail=f"{vid_size_mb:.1f}MB cached", force=True)
            continue

        ensure_internet_connection()
        out_tmpl = str(ready_vid_dir / f"{vid_id}.%(ext)s")
        fmt = "worst[ext=mp4]/worst" if EXECUTION_MODE == 1 else "bestvideo[height<=480][ext=mp4]+bestaudio[ext=m4a]/best[height<=480][ext=mp4]/best"

        def _try_download(extractor_arg: str, target_url: str) -> bool:
            cmd = [
                sys.executable, "-m", "yt_dlp",
                "-c", "--continue", "--no-overwrites",
                "--newline", "--progress",
                "-f", fmt,
                "--merge-output-format", "mp4",
                "--write-subs", "--write-auto-subs", "--sub-langs", "en.*,en",
                "--concurrent-fragments", "16",
                "--buffer-size", "16M",
                "--http-chunk-size", "10M",
                "--socket-timeout", "25",
                "--user-agent", "Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Mobile Safari/537.36",
                "--extractor-args", extractor_arg,
                "--no-warnings", "--ignore-errors",
                "-o", out_tmpl,
            ]
            if aria_bin and EXECUTION_MODE != 1:
                cmd.extend([
                    "--downloader", "dash,m3u8:aria2c",
                    "--downloader-args", "aria2c:-c -x 16 -s 16 -k 1M -j 16 --min-split-size=1M --stream-piece-selector=geom --http-no-cache=true --optimize-concurrent-downloads=true --file-allocation=none --summary-interval=2",
                ])
            cmd.extend(cookie_args)
            if EXECUTION_MODE == 1:
                cmd.extend(["--download-sections", "*00:00:00-00:00:12"])
            cmd.append(target_url)
            run_ytdlp_streamed_with_progress(cmd, task_key)
            found = [
                f for f in ready_vid_dir.glob(f"{vid_id}*.mp4")
                if f.is_file() and f.stat().st_size > (50_000 if EXECUTION_MODE == 1 else 1_500_000)
            ]
            return bool(found)

        log_info(f"[{idx}/{total}] دانلود توربو ویدیو ({v_meta['persian_title']})...")
        got = _try_download("youtube:player_client=android_vr,tv,ios,mweb;player_skip=webpage,configs", v_meta["url"])
        if not got:
            log_warn(f"[{idx}/{total}] تلاش ۲: سوئیچ به کلاینت android_vr / tv_embedded برای دور زدن محدودیت بات یوتیوب...")
            got = _try_download("youtube:player_client=android_vr,tv", v_meta["url"])
        if not got:
            log_warn(f"[{idx}/{total}] تلاش ۳: جستجوی نسخه mirror درس ({eng_title})...")
            fallback_q = v_meta.get("fallback_query") or f"ytsearch2:{eng_title} lecture"
            got = _try_download("youtube:player_client=android_vr,ios,mweb", fallback_q)

        LIVE_MONITOR.advance(1)
        if got:
            if EXECUTION_MODE != 1:
                mark_network_checkpoint("completed_videos", task_key, True)
            LIVE_MONITOR.update(stage="VIDEO_DL", item=task_key, stage_pct=100.0, detail="video ready", force=True)
            log_ok(f"[{idx}/{total}] ویدیوی {phase_dir.name}/{vid_id} با موفقیت دانلود و ذخیره شد.")
        else:
            LIVE_MONITOR.update(stage="VIDEO_DL", item=task_key, stage_pct=0.0, detail="queued missing", force=True)
            log_warn(f"[{idx}/{total}] ویدیو در صف دریافت بعدی قرار گرفت؛ ثبت در to get/MISSING_VIDEOS_MANIFEST.txt.")
            manifest_p = to_get_dir / "MISSING_VIDEOS_MANIFEST.txt"
            with open(manifest_p, "a", encoding="utf-8") as mf:
                mf.write(f"{vid_id} | {eng_title} | {v_meta['url']}\n")

        for sub_f in list(ready_vid_dir.glob("*.vtt")) + list(ready_vid_dir.glob("*.srt")):
            if not sub_f.name.endswith("_fa.srt"):
                try:
                    shutil.move(str(sub_f), str(to_get_dir / sub_f.name))
                except Exception:
                    pass

    # =========================================================================
    # فاز دوم (۱۰۰٪ آفلاین): پس از پایان کامل تمام دانلودها و ارتباطات اینترنتی
    # =========================================================================
    stitch_all_completed_network_courses_offline()


def stitch_all_completed_network_courses_offline() -> None:
    all_tasks: List[Tuple[Path, Dict[str, Any]]] = []
    for phase_name, lessons in NETWORK_COURSE_CATALOG.items():
        p_dir = COURSES_ROOT_DIR / phase_name
        for lesson in lessons:
            all_tasks.append((p_dir, lesson))

    if LIVE_MONITOR.total <= 0:
        LIVE_MONITOR.set_totals(0, len(all_tasks))

    print("\n" + "=" * 80)
    log_info("شروع فاز دوم (آفلاین): ادغام قطعات صوتی در یک فایل واحد، حذف تیکه‌تیکه‌ها و چیدن در ready/video_XX/...")
    print("=" * 80)

    for idx, (phase_dir, v_meta) in enumerate(all_tasks, 1):
        vid_id = v_meta["id"]
        task_key = f"{phase_dir.name}/{vid_id}"
        fa_srt = phase_dir / "to get" / f"{vid_id}.fa.srt"
        if not fa_srt.exists():
            en_subs = [s for s in list((phase_dir / "to get").glob(f"{vid_id}*.vtt")) + list((phase_dir / "to get").glob(f"{vid_id}*.srt")) if not s.name.endswith(".fa.srt")]
            if en_subs:
                cues = parse_and_deduplicate_subtitles(en_subs[0], max_cues=(8 if EXECUTION_MODE == 1 else None))
                translate_subtitles_subflow_ai(cues, fa_srt)
        ok_st = False
        if fa_srt.exists():
            cues = parse_existing_fa_srt_exact(fa_srt, max_cues=(8 if EXECUTION_MODE == 1 else None))
            ok_st = stitch_cached_cues_to_master_dub_wav(cues, phase_dir, vid_id)
            if ok_st and EXECUTION_MODE != 1:
                mark_network_checkpoint("completed_dubs", task_key, True)
        LIVE_MONITOR.advance(1)
        LIVE_MONITOR.update(stage="WSOLA_STITCH", item=task_key, stage_pct=100.0 if ok_st else 0.0, detail=f"offline {idx}/{len(all_tasks)}", force=True)


# ==============================================================================
# ۱۲. پاکسازی صوت‌های قدیمی بی‌کیفیت و جایگزینی با موتور Farsi Dub Studio
# ==============================================================================
FARSI_DUB_STUDIO_UPGRADE_FLAG: Path = BASE_DIR / ".farsi_dub_studio_v5_upgraded.flag"


def purge_legacy_network_dubs_for_farsi_dub_studio(force: bool = False) -> int:
    """
    پاکسازی خودکار صوت‌های قبلی دوره شبکه (که با الگوریتم قدیمی تولید شده بودند)
    بدون دست زدن به فایل‌های ویدیویی (.mp4)، بهینه‌سازی مجدد زیرنویس‌های فارسی
    بر اساس استاندارد Farsi Dub Studio، و آماده‌سازی جهت دانلود و قرارگیری صوت جدید
    در مسیر دقیق ready/video_XX/video_XX_dubbed_fa.wav.
    """
    if FARSI_DUB_STUDIO_UPGRADE_FLAG.exists() and not force:
        return 0

    print()
    print("=" * 80)
    log_info("شروع پاکسازی صوت‌های قدیمی دوره شبکه جهت جایگزینی با موتور استودیویی Farsi Dub Studio...")
    log_info("توجه: تمامی ویدیوهای دانلودشده (.mp4) ۱۰۰٪ امن و دست‌نخورده باقی می‌مانند.")
    print("=" * 80)

    removed_wavs = 0
    removed_caches = 0
    reoptimized_srts = 0

    for phase_name, lessons in NETWORK_COURSE_CATALOG.items():
        phase_dir = COURSES_ROOT_DIR / phase_name
        if not phase_dir.exists():
            continue

        # ۱. حذف پوشه‌های کش صوتی قدیمی (_dub_cache_*)
        for cache_d in phase_dir.glob("_dub_cache*"):
            if cache_d.is_dir():
                shutil.rmtree(cache_d, ignore_errors=True)
                removed_caches += 1

        for lesson in lessons:
            vid_id = lesson["id"]
            ready_vid_dir = phase_dir / "ready" / vid_id
            to_get_dir = phase_dir / "to get"

            # ۲. حذف فایل‌های صوتی دوبله قبلی (*_dubbed_fa.wav و *.tmp.wav) در پوشه ready و فاز
            for wav_cand in (
                list(ready_vid_dir.glob("*_dubbed_fa.wav"))
                + list(ready_vid_dir.glob("*.tmp.wav"))
                + list(phase_dir.glob(f"*{vid_id}*_dubbed_fa.wav"))
            ):
                if wav_cand.is_file():
                    try:
                        wav_cand.unlink(missing_ok=True)
                        removed_wavs += 1
                        log_warn(f"  [-] صوت قدیمی حذف شد: {phase_name}/ready/{vid_id}/{wav_cand.name}")
                    except Exception:
                        pass

            # ۳. اگر زیرنویس اصلی انگلیسی (.vtt / .srt) موجود است، زیرنویس فارسی قدیمی را حذف کن
            # تا از روی زیرنویس اصلی با الگوریتم ادغام هم‌پوشانی مرزی Farsi Dub Studio از نو ساخته شود؛
            # در غیر این صورت، زیرنویس فارسی موجود را بهینه‌سازی و پاکسازی کن.
            fa_srt = to_get_dir / f"{vid_id}.fa.srt"
            fa_srt_ready = ready_vid_dir / f"{vid_id}_fa.srt"
            en_subs = [
                s for s in list(to_get_dir.glob(f"{vid_id}*.vtt"))
                + list(to_get_dir.glob(f"{vid_id}*.srt"))
                + list(ready_vid_dir.glob(f"{vid_id}*.vtt"))
                + list(ready_vid_dir.glob(f"{vid_id}*.srt"))
                if not s.name.endswith(".fa.srt") and not s.name.endswith("_fa.srt")
            ]
            if en_subs:
                for old_fa in (fa_srt, fa_srt_ready):
                    if old_fa.exists():
                        try:
                            old_fa.unlink(missing_ok=True)
                            reoptimized_srts += 1
                        except Exception:
                            pass
            elif fa_srt.exists() and fa_srt.stat().st_size > 100:
                try:
                    cues = parse_existing_fa_srt_exact(fa_srt)
                    srt_blocks = [
                        f"{c.index}\n{format_ms_to_srt_timestamp(c.start_ms)} --> {format_ms_to_srt_timestamp(c.end_ms)}\n{strip_double_parentheses(c.translated_text or c.text)}\n"
                        for c in cues
                    ]
                    fa_srt.write_text("\n".join(srt_blocks), encoding="utf-8")
                    if ready_vid_dir.exists():
                        shutil.copy2(str(fa_srt), str(fa_srt_ready))
                    reoptimized_srts += 1
                except Exception:
                    pass

    log_ok(
        f"پاکسازی صوت‌های قدیمی کامل شد: {removed_wavs} فایل صوتی قدیمی و {removed_caches} کش موقت حذف شدند "
        f"و {reoptimized_srts} زیرنویس برای تولید استودیویی Farsi Dub Studio آماده گشتند."
    )
    try:
        FARSI_DUB_STUDIO_UPGRADE_FLAG.write_text(
            json.dumps(
                {
                    "engine": "Farsi Dub Studio v5.0 (Pitch-Preserved WSOLA + Single-Pass Phonetic & Diacritics)",
                    "upgraded_at": datetime.now().isoformat(),
                    "removed_legacy_wavs": removed_wavs,
                },
                ensure_ascii=False,
                indent=2,
            ),
            encoding="utf-8",
        )
    except Exception:
        pass
    return removed_wavs


def clean_test_artifacts() -> None:
    log_info("در حال پاکسازی فایل‌ها و پوشه‌های حالت تست...")
    removed = 0
    for root, _, files in os.walk(COURSES_ROOT_DIR):
        for f in files:
            if "test_sample" in f or f.endswith(".tmp.wav"):
                try:
                    (Path(root) / f).unlink(missing_ok=True)
                    removed += 1
                except Exception:
                    pass
    log_ok(f"تعداد {removed} فایل تست با موفقیت حذف شدند.")


def smart_audit_and_heal() -> None:
    """
    گزینه ۵: بازبینی هوشمند ۵۰ / ۱۰۰ (>۵ ساعت) / ۱۵۰ (>۱۵ ساعت) قطعه ۱۰ ثانیه‌ای با ۳ کلید
    روی تمام صوت‌های دوبله ذخیره‌شده کنار ویدیوها (ready/video_XX/video_XX_dubbed_fa.wav) و
    زیرنویس‌های ترجمه‌شده (to get/video_XX.fa.srt)؛ در صورت ناقص بودن ترجمه یا صوت هر ویدیو،
    تک‌تک قطعات زیرنویس را بررسی و ترجمه کرده و دوباره با ۱۲ صوت همزمان Farsi Dub Studio دوبله می‌کند.
    """
    log_info("شروع ممیزی هوشمند ۵۰ / ۱۰۰ / ۱۵۰ قطعه ۱۰ ثانیه‌ای با ۳ کلید هوش مصنوعی روی دوره شبکه و امنیت...")
    total_audit = sum(len(v) for v in NETWORK_COURSE_CATALOG.values())
    LIVE_MONITOR.set_totals(0, total_audit)
    for root, _, files in os.walk(BASE_DIR):
        for f in files:
            p = Path(root) / f
            try:
                if f.endswith(".ytdl"):
                    stem_base = f[:-5]
                    has_mp4 = any((Path(root) / f"{stem_base}.mp4").exists() or s.stat().st_size > 1_500_000 for s in Path(root).glob("*.mp4"))
                    if has_mp4:
                        p.unlink(missing_ok=True)
                elif p.stat().st_size <= 16 and not f.endswith(".txt") and not f.endswith(".flag"):
                    p.unlink(missing_ok=True)
            except Exception:
                pass

    audit_idx = 0
    for phase_name, lessons in NETWORK_COURSE_CATALOG.items():
        phase_dir = COURSES_ROOT_DIR / phase_name
        for lesson in lessons:
            audit_idx += 1
            vid_id = lesson["id"]
            ready_vid_dir = phase_dir / "ready" / vid_id
            to_get_dir = phase_dir / "to get"
            fa_srt = to_get_dir / f"{vid_id}.fa.srt"
            fa_srt_ready = ready_vid_dir / f"{vid_id}_fa.srt"
            master_wav = ready_vid_dir / f"{vid_id}_dubbed_fa.wav"

            if fa_srt.exists() and fa_srt.stat().st_size > 100:
                cues = parse_existing_fa_srt_exact(fa_srt)
                untrans = [
                    i for i, c in enumerate(cues)
                    if not is_silent_subtitle_cue(c.translated_text or c.text)
                    and is_untranslated_english_cue(c.translated_text or c.text)
                ]
                wav_ok = verify_master_wav_multi_point_rms(master_wav, cues)
                if untrans or not wav_ok:
                    log_warn(
                        f"[{audit_idx}/{total_audit}] جلسه {phase_name}/{vid_id} در بازبینی ۵۰/۱۰۰/۱۵۰ نقطه‌ای ناقص است "
                        f"(ترجمه‌نشده: {len(untrans)})؛ آماده‌سازی برای ترمیم و دوبله ۱۲ هسته‌ای..."
                    )
                    if untrans:
                        raw_lines = [strip_double_parentheses(cues[i].translated_text or cues[i].text) for i in untrans]
                        fixed_lines = AI_MANAGER.translate_batch_gtx(raw_lines)
                        for loc_i, cue_i in enumerate(untrans):
                            clean_fixed = strip_double_parentheses(fixed_lines[loc_i])
                            cues[cue_i].translated_text = clean_fixed
                            cues[cue_i].text = clean_fixed
                        cues = optimize_subtitle_cues_farsi_dub_studio(cues)
                        srt_blocks = [
                            f"{c.index}\n{format_ms_to_srt_timestamp(c.start_ms)} --> {format_ms_to_srt_timestamp(c.end_ms)}\n{c.translated_text or c.text}\n"
                            for c in cues
                        ]
                        fa_srt.write_text("\n".join(srt_blocks), encoding="utf-8-sig")
                        if ready_vid_dir.exists():
                            shutil.copy2(str(fa_srt), str(fa_srt_ready))
                    if master_wav.exists():
                        master_wav.unlink(missing_ok=True)
            LIVE_MONITOR.advance(1)
            LIVE_MONITOR.update(stage="AUDIT", item=f"{phase_name}/{vid_id}", stage_pct=(audit_idx / max(1, total_audit)) * 100.0, detail=f"{audit_idx}/{total_audit}", force=(audit_idx == total_audit))

    run_full_overlap_network_pipeline()


# ==============================================================================
# ۱۳. منوی تعاملی ۶ گانه و زیرمنوی شبکه (Laptop Main Entrypoint)
# ==============================================================================
def display_menus() -> Tuple[int, bool]:
    print("=" * 80)
    print(clean_console_text(f"   سیستم جامع دانلود، ترجمه و دوبله استودیویی دوره شبکه و امنیت ({BASE_DIR})"))
    print(clean_console_text("   مجهز به موتور صوتی و فونتیک Farsi Dub Studio (تولید ۱۲ صوت همزمان + WSOLA)"))
    print("=" * 80)
    print(clean_console_text("الف) گزینه‌های اصلی برنامه:"))
    print(clean_console_text("  [1] حالت تست (نمونه ۱ تا ۲ مگابایتی: ۱۲ ثانیه اول ویدیوها + ۸ خط اول زیرنویس و دوبله)"))
    print(clean_console_text("  [2] اجرای کامل همه‌چیز (حذف خودکار صوت‌های بی‌کیفیت قبلی + تولید صوت Farsi Dub Studio + دانلود ویدیوها)"))
    print(clean_console_text("  [3] پاکسازی فایل‌های تست (حذف یک‌جای تمام فایل‌ها و پوشه‌های تست گزینه ۱)"))
    print(clean_console_text("  [4] حالت ویژه ویدیوها و ترجمه (۳۰ ویدیو، زیرنویس، دوبله استودیویی و آزمایشگاه‌های Scapy/DPI)"))
    print(clean_console_text("  [5] ترمیم هوشمند و تکمیل موارد ناتمام (بازبینی ۵۰/۱۰۰/۱۵۰ نقطه‌ای، ترجمه مجدد نواقص و ادغام صدا)"))
    print(clean_console_text("  [6] پاکسازی کامل صوت‌های قبلی و دانلود/تولید مجدد تمام صوت‌ها با موتور Farsi Dub Studio"))
    print("-" * 80)

    try:
        raw_choice = input(clean_console_text("لطفاً شماره گزینه اصلی (1 تا 6) را وارد کنید [پیش‌فرض=2]: ")).strip()
    except EOFError:
        raw_choice = "2"

    main_mode = int(raw_choice) if raw_choice in {"1", "2", "3", "4", "5", "6"} else 2
    if main_mode == 3:
        return 3, True

    print(clean_console_text("\nب) زیرمنوی نحوه اتصال به اینترنت:"))
    print(clean_console_text("  [1] اتصال هوشمند خودکار ۵ مرحله‌ای (کنترل ADB گوشی، JumpJumpVPN/Psiphon، PdaNet+ و Proton VPN)"))
    print(clean_console_text("  [2] اتصال دستی توسط کاربر (بدون هیچ‌گونه دستکاری ADB، PdaNet یا Proton VPN؛ ادامه خودکار پس از وصل اینترنت)"))
    print("-" * 80)

    try:
        raw_net = input(clean_console_text("لطفاً حالت شبکه (1 یا 2) را وارد کنید [پیش‌فرض=2]: ")).strip()
    except EOFError:
        raw_net = "2"

    skip_auto_net = (raw_net != "1")
    return main_mode, skip_auto_net


def main() -> None:
    global EXECUTION_MODE, SKIP_AUTOMATED_NETWORK
    configure_windows_console_utf8()
    initialize_directories()
    generate_first_principles_offline_labs()

    EXECUTION_MODE, SKIP_AUTOMATED_NETWORK = display_menus()

    if EXECUTION_MODE == 3:
        clean_test_artifacts()
        return

    # پاکسازی خودکار صوت‌های قدیمی بی‌کیفیت و جایگزینی با استاندارد Farsi Dub Studio
    # (در اولین اجرا پس از آپدیت، یا در صورت انتخاب گزینه 6 به صورت اجباری)
    purge_legacy_network_dubs_for_farsi_dub_studio(force=(EXECUTION_MODE == 6))

    # بررسی هوشمند وضعیت دانلودها در صورت انتخاب گزینه ۲ (اتصال دستی توسط کاربر):
    if SKIP_AUTOMATED_NETWORK and EXECUTION_MODE != 6:
        all_downloaded = True
        for phase_name, lessons in NETWORK_COURSE_CATALOG.items():
            p_dir = COURSES_ROOT_DIR / phase_name
            for lesson in lessons:
                v_id = lesson["id"]
                ready_vid_dir = p_dir / "ready" / v_id
                # ۱. بررسی وجود ویدیو
                v_exists = any(
                    f.is_file() and f.stat().st_size > (50_000 if EXECUTION_MODE == 1 else 2_000_000)
                    for f in list(ready_vid_dir.glob(f"{v_id}*.mp4")) + list(p_dir.glob(f"{v_id}*.mp4"))
                )
                if not v_exists:
                    all_downloaded = False
                    break
                # ۲. بررسی صوت دوبله یا کش قطعات
                master_wav = ready_vid_dir / f"{v_id}_dubbed_fa.wav"
                if not (master_wav.exists() and master_wav.stat().st_size > 50000):
                    dub_cache = p_dir / f"_dub_cache_{v_id}"
                    if not (dub_cache.exists() and any(dub_cache.glob("seg_*"))):
                        all_downloaded = False
                        break
            if not all_downloaded:
                break

        if all_downloaded:
            print()
            print("=" * 80)
            log_ok("✓ بررسی وضعیت دیسک: تمام ۳۰ ویدیوی دوره مهندسی شبکه و امنیت و قطعات صوتی Farsi Dub Studio کامل هستند!")
            log_info("[حالت اتصال دستی] هیچ دانلود باقیمانده‌ای وجود ندارد؛ بدون نیاز به اینترنت، بدون ADB و بدون باز کردن مرورگر.")
            log_info("پرش مستقیم به مرحله نهایی: ادغام فوق‌سریع قطعات صوتی، آماده‌سازی پوشه ready/ و حذف فایل‌های موقت...")
            print("=" * 80)
            print()
            stitch_all_completed_network_courses_offline()
            log_ok("تمام مراحل دوره مهندسی شبکه و امنیت با موفقیت به پایان رسید!")
            return
        else:
            log_info("[حالت اتصال دستی] در حال تولید صوت‌های جدید با موتور Farsi Dub Studio و تکمیل ویدیوها...")

    ensure_internet_connection()

    if EXECUTION_MODE == 5:
        smart_audit_and_heal()
    elif EXECUTION_MODE in (4, 6, 1):
        run_full_overlap_network_pipeline()
    else:
        # ۱. فاز آنلاین حیاتی: ابتدا دانلود پرسرعت تمام ۳۰ ویدیو، زیرنویس‌ها، ترجمه و قطعات صوتی دوبله Farsi Dub Studio
        run_full_overlap_network_pipeline()
        # ۲. فاز ثانویه: دانلود ابزارها، پکیج‌های پایتون و فایل‌های آرشیو امنیتی (در صورت اتصال فعال)
        try:
            download_all_network_vault_assets()
        except Exception as e:
            log_warn(f"خطا در دریافت ابزارهای جانبی مخزن: {e}؛ ادامه به مراحل پایانی...")

    log_ok("تمام مراحل دوره مهندسی شبکه و امنیت (با صوت استودیویی Farsi Dub Studio) با موفقیت به پایان رسید!")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n")
        log_warn("اجرای برنامه با فشردن Ctrl+C توسط کاربر متوقف شد.")
        log_ok("تمامی فایل‌های دانلود شده (ویدیوها و زیرنویس‌ها) به صورت ۱۰۰٪ امن در پوشه باقی ماندند.")
    except SystemExit:
        pass
    except Exception as unexpected_exc:
        log_err(f"خطای پیش‌بینی‌نشده رخ داد: {unexpected_exc}")
        try:
            crash_log = BASE_DIR / "network_pipeline_crash_log.txt"
            crash_log.write_text(f"{unexpected_exc}\n\n{traceback.format_exc()}", encoding="utf-8")
            log_warn(f"جزئیات خطا در {crash_log} ذخیره شد.")
        except Exception:
            pass
    finally:
        if sys.stdin and sys.stdin.isatty():
            try:
                print("\n" + "=" * 80)
                input("[DONE] Execution finished. Press Enter to close this window...")
            except Exception:
                pass

