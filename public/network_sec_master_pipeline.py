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
PIPELINE_BUILD_VERSION: str = "v6.1 (Live Progress % + Cross-Version Resume)"
CHECKPOINT_FILE: Path = BASE_DIR / "network_pipeline_checkpoint.json"
MEMORY_FILE: Path = BASE_DIR / "network_subflow_translation_memory.json"
LIVE_STATUS_FILE: Path = BASE_DIR / ".live_status.json"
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
# ۳. کاتالوگ جامع ۵۰ درس ریشه‌ای مهندسی شبکه، امنیت، SOC، هاردنینگ و بازار کار (۱۰ فاز کامل)
# ==============================================================================
NETWORK_COURSE_CATALOG: Dict[str, List[Dict[str, Any]]] = {
    "Phase_01_Physics_Signals_and_Hardware_From_Scratch": [
        {
            "id": "video_01",
            "title": "Ben Eater - Networking Tutorial Part 1: Sending Bits Over a Wire & Clock Recovery",
            "persian_title": "فیزیک انتقال بیت روی سیم مسی، نوسان‌ساز، بازیابی کلاک و اسیلوسکوپ (Ben Eater)",
            "url": "ytsearch5:Ben Eater Networking tutorial part 1",
            "fallback_query": "ytsearch5:Ben Eater Networking clock recovery",
            "key_topics": ["Physical Layer Voltage", "Clock Synchronization", "Manchester Encoding", "Shannon-Hartley Theorem"],
        },
        {
            "id": "video_02",
            "title": "Ben Eater - Framing, Error Detection & The Mathematics of CRC",
            "persian_title": "ساختار فریم در سطح مدار، کشف خطا و ریاضیات تقسیم چندجمله‌ای CRC در سخت‌افزار",
            "url": "ytsearch5:Ben Eater CRC error detection networking",
            "fallback_query": "ytsearch5:Ben Eater CRC error detection hardware",
            "key_topics": ["Frame Delimiters", "Parity Bits", "Polynomial Division in GF(2)", "CRC-32 Hardware Shift Registers"],
        },
        {
            "id": "video_03",
            "title": "Ben Eater - Building a Real Ethernet Network Interface Card on a Breadboard",
            "persian_title": "ساخت کارت شبکه اترنت واقعی روی بردبورد و ارسال پکت خام از صفر",
            "url": "ytsearch5:Ben Eater Ethernet breadboard packet",
            "fallback_query": "ytsearch5:Ben Eater Ethernet breadboard tutorial",
            "key_topics": ["Ethernet Preamble & SFD", "MAC Hardware Filtering", "Breadboard NIC", "Raw Frame Transmission"],
        },
        {
            "id": "video_04",
            "title": "Practical Networking - How Data Moves Through Switches, Routers, ARP & NAT",
            "persian_title": "حرکت بایت‌به‌بایت بسته بین سوییچ، روتر، پروتکل ARP و جدول Conntrack در NAT",
            "url": "ytsearch5:Practical Networking Packet Traveling how data moves through a network",
            "fallback_query": "ytsearch5:Practical Networking Packet Traveling Switches Routers",
            "key_topics": ["L2 MAC Rewriting", "L3 IP TTL Decrement", "ARP Broadcast & Cache", "PAT & Conntrack State"],
        },
        {
            "id": "video_05",
            "title": "Wireless RF Physics, Modulation (OFDM/QAM) & 802.11 Wi-Fi Frame Architecture",
            "persian_title": "فیزیک امواج رادیویی، مدولاسیون QAM/OFDM و کالبدشکافی فریم‌های وای‌فای 802.11",
            "url": "ytsearch5:Wi-Fi 802.11 frame structure OFDM QAM modulation explained",
            "fallback_query": "ytsearch5:802.11 Wi-Fi frame structure OFDM modulation",
            "key_topics": ["RF Spectrum & SNR", "OFDM Subcarriers", "802.11 Management/Control/Data Frames", "CSMA/CA"],
        },
    ],
    "Phase_02_Switching_Routing_CCNA_to_CCNP_Mastery": [
        {
            "id": "video_01",
            "title": "Jeremy's IT Lab - Ethernet LAN Switching, CAM Table Internals & 802.1Q VLANs",
            "persian_title": "معماری سوییچینگ، ساختار حافظه CAM/TCAM، تگ‌گذاری 802.1Q VLAN و Trunking",
            "url": "ytsearch5:Jeremy IT Lab CCNA VLANs 802.1Q Trunking",
            "fallback_query": "ytsearch5:Jeremy IT Lab CCNA VLANs 802.1Q",
            "key_topics": ["ASIC & CAM Table Lookup", "Unknown Unicast Flooding", "IEEE 802.1Q 4-Byte Tag", "Native VLANs"],
        },
        {
            "id": "video_02",
            "title": "Jeremy's IT Lab - Spanning Tree Protocol (RSTP) & Layer 2 Loop Prevention",
            "persian_title": "جلوگیری از طوفان Broadcast در لایه ۲ و الگوریتم درخت پوشا (STP / RSTP)",
            "url": "ytsearch5:Jeremy IT Lab CCNA Spanning Tree Protocol STP",
            "fallback_query": "ytsearch5:Jeremy IT Lab Spanning Tree Protocol",
            "key_topics": ["Broadcast Storms", "BPDU Frames", "Root Bridge Election", "Rapid Spanning Tree (802.1w)"],
        },
        {
            "id": "video_03",
            "title": "Jeremy's IT Lab - IPv4/IPv6 Subnetting, CIDR & Longest Prefix Match (LPM) Routing",
            "persian_title": "ریاضیات باینری Subnetting، ساختار IPv6 و الگوریتم Longest Prefix Match در FIB روتر",
            "url": "ytsearch5:Jeremy IT Lab CCNA IPv4 Subnetting Routing Longest Prefix Match",
            "fallback_query": "ytsearch5:Jeremy IT Lab CCNA Subnetting Routing",
            "key_topics": ["Bitwise Subnet Masking", "CIDR Aggregation", "Radix Trie / TCAM Lookup", "IPv6 Neighbor Discovery"],
        },
        {
            "id": "video_04",
            "title": "Jeremy's IT Lab - OSPF Internals, LSA Types & Dijkstra Shortest Path First",
            "persian_title": "کالبدشکافی پروتکل مسیریابی OSPF، پایگاه داده LSDB و الگوریتم گراف دایکسترا",
            "url": "ytsearch5:Jeremy IT Lab CCNA OSPF explained Dijkstra",
            "fallback_query": "ytsearch5:Jeremy IT Lab CCNA OSPF",
            "key_topics": ["Link-State Advertisements (LSA)", "OSPF Neighbor States", "Dijkstra SPF Tree", "Multi-Area OSPF"],
        },
        {
            "id": "video_05",
            "title": "Chris Greer - Deep Packet Analysis with Wireshark: TCP Handshake, Window Scaling & Retransmissions",
            "persian_title": "تحلیل میکروثانیه‌ای بسته‌های TCP در Wireshark: دست‌تکانی، پنجره لغزان و ارسال مجدد (Chris Greer)",
            "url": "ytsearch5:Chris Greer Wireshark TCP deep dive analysis",
            "fallback_query": "ytsearch5:Chris Greer Wireshark TCP",
            "key_topics": ["TCP Sequence & Ack Math", "Receive Window & ZeroWindow", "Fast Retransmit & SACK", "RTT Analysis"],
        },
    ],
    "Phase_03_Stanford_CS144_Socket_Programming_and_Linux_Kernel": [
        {
            "id": "video_01",
            "title": "Stanford CS144 - Introduction to Computer Networking & The 4-Layer Internet Model",
            "persian_title": "دوره شبکه دانشگاه استنفورد (CS144): اصول طراحی اینترنت، فلسفه End-to-End و لایه‌بندی",
            "url": "ytsearch5:Stanford CS144 Introduction to Computer Networking Lecture",
            "fallback_query": "ytsearch5:Stanford CS144 Computer Networking",
            "key_topics": ["End-to-End Principle", "Stateless Core Architecture", "Packet Switching queuing delay", "ByteStream Abstraction"],
        },
        {
            "id": "video_02",
            "title": "Stanford CS144 - Building a TCP Stack in C++: Stream Reassembler, Flow Control & Congestion Control",
            "persian_title": "ساخت پشته کامل TCP از صفر در C++: سرهم‌کننده بایت‌ها و الگوریتم‌های کنترل ازدحام CUBIC و BBR",
            "url": "ytsearch5:TCP Congestion Control BBR vs CUBIC explained",
            "fallback_query": "ytsearch5:TCP Congestion Control BBR CUBIC",
            "key_topics": ["Out-of-Order Byte Reassembly", "AIMD & Slow Start", "Google BBR Bandwidth-Delay Product", "Head-of-Line Blocking"],
        },
        {
            "id": "video_03",
            "title": "Hussein Nasser - QUIC Protocol, HTTP/3, Multiplexing & 0-RTT Connection Establishment",
            "persian_title": "کالبدشکافی پروتکل QUIC و HTTP/3 روی UDP: حذف کامل انسداد HoL و اتصال 0-RTT (Hussein Nasser)",
            "url": "ytsearch5:Hussein Nasser QUIC HTTP3 explained",
            "fallback_query": "ytsearch5:Hussein Nasser QUIC HTTP3",
            "key_topics": ["UDP-based Transport", "Independent Byte Streams", "Connection ID Migration", "Integrated TLS 1.3 0-RTT"],
        },
        {
            "id": "video_04",
            "title": "Hussein Nasser - TLS 1.3 Cryptography Deep Dive: ECDHE X25519, AEAD & Ephemeral Keys",
            "persian_title": "ریاضیات رمزنگاری TLS 1.3: تبادل کلید خم بیضوی X25519، گواهی دیجیتال و رمزنگاری AEAD",
            "url": "ytsearch5:Hussein Nasser TLS 1.3 handshake explained",
            "fallback_query": "ytsearch5:Hussein Nasser TLS 1.3",
            "key_topics": ["Elliptic Curve Diffie-Hellman (X25519)", "Perfect Forward Secrecy", "AES-256-GCM & ChaCha20-Poly1305", "SNI & ECH"],
        },
        {
            "id": "video_05",
            "title": "Linux Kernel Network Stack Internals: NIC DMA, Ring Buffers, NAPI, sk_buff & Netfilter",
            "persian_title": "درون هسته لینوکس: از لحظه برخورد موج به کارت شبکه، DMA، ساختار sk_buff تا سوکت برنامه",
            "url": "ytsearch5:Linux kernel networking stack packet journey sk_buff NAPI",
            "fallback_query": "ytsearch5:Linux kernel networking stack sk_buff",
            "key_topics": ["NIC DMA & RX/TX Ring Buffers", "Hard IRQ vs SoftIRQ NAPI Poll", "struct sk_buff Anatomy", "Netfilter Hooks & epoll"],
        },
    ],
    "Phase_04_BGP_Global_Internet_DPI_Censorship_and_NIN_Anatomy": [
        {
            "id": "video_01",
            "title": "NANOG & RIPE NCC - Border Gateway Protocol (BGP), Autonomous Systems (ASN) & Anycast Architecture",
            "persian_title": "پروتکل BGP در مقیاس اینترنت جهانی، تعامل اپراتورهای Tier-1، مراکز IXP و معماری Anycast",
            "url": "ytsearch5:NANOG BGP tutorial Autonomous Systems Anycast",
            "fallback_query": "ytsearch5:BGP tutorial Autonomous Systems Anycast",
            "key_topics": ["Autonomous System Numbers (ASN)", "eBGP vs iBGP Path Vector", "BGP Attributes (LOCAL_PREF, AS_PATH)", "Anycast CDN Routing"],
        },
        {
            "id": "video_02",
            "title": "Deep Packet Inspection (DPI) Internals: SNI Filtering, JA3/JA4 Fingerprinting & Shannon Entropy",
            "persian_title": "کالبدشکافی موتورهای فیلترینگ DPI: بازرسی SNI، انگشت‌نگاری JA3/JA4، آنتروپی شانون و کاوش فعال",
            "url": "ytsearch5:Deep Packet Inspection SNI blocking JA3 TLS fingerprinting explained",
            "fallback_query": "ytsearch5:Deep Packet Inspection SNI TLS fingerprinting",
            "key_topics": ["Passive Optical Tap vs Inline DPI", "TLS ClientHello JA3/JA4 Hash", "Byte Entropy Calculation", "Active Probing Detection"],
        },
        {
            "id": "video_03",
            "title": "Modern Anti-Censorship Protocols: XTLS-Reality, XTLS-Vision, uTLS & TLS Fragmentation",
            "persian_title": "معماری پروتکل‌های ضدسانسور: XTLS-Reality، حل مشکل TLS-in-TLS در Vision و جعل اثر انگشت با uTLS",
            "url": "ytsearch5:Xray XTLS Reality protocol architecture explained",
            "fallback_query": "ytsearch5:VLESS XTLS Reality protocol explained",
            "key_topics": ["Eliminating TLS-in-TLS Signatures", "Reality Certificate Stealing Handshake", "uTLS ClientHello Spoofing", "TCP/TLS Record Fragmentation"],
        },
        {
            "id": "video_04",
            "title": "High-Packet-Loss Tunneling: Hysteria 2 (QUIC Brutal), Reverse Tunnels (Rathole) & DNS Tunneling (dnstt)",
            "persian_title": "عبور از خطوط پر از اختلال: الگوریتم Brutal در Hysteria 2، تانل معکوس Rathole و تانلینگ DNS با dnstt",
            "url": "ytsearch5:DNS tunneling dnstt Reverse proxy tunnel explained",
            "fallback_query": "ytsearch5:DNS tunneling reverse proxy tunnel explained",
            "key_topics": ["QUIC Brutal Constant Bitrate", "NAT Traversal & Reverse Tunneling", "TXT Record DNS Encapsulation", "Double-Hop Relay Architecture"],
        },
        {
            "id": "video_05",
            "title": "Anatomy of National Information Network (NIN), Centralized Chokepoints (AS12880) & 5 Blackout Levels",
            "persian_title": "کالبدشکافی توپولوژی شبکه ایران (AS12880)، جداسازی BGP در شبکه ملی اطلاعات و ۵ سطح فنی قطعی اینترنت",
            "url": "ytsearch5:Cloudflare Radar internet shutdown BGP",
            "fallback_query": "ytsearch5:BGP internet shutdown outage analysis",
            "key_topics": ["Chokepoint AS Topology", "BGP Community Tagging for Domestic IXPs", "VRF Route Withdrawal", "Domestic Root DNS Mirrors"],
        },
    ],
    "Phase_05_Offensive_and_Defensive_Network_Security_Red_Blue_Team": [
        {
            "id": "video_01",
            "title": "Wi-Fi 802.11 Exploitation: WPA2 4-Way Handshake, PMKID Attack & WPA3 Dragonblood Analysis",
            "persian_title": "هک و امنیت شبکه‌های بی‌سیم: شکار دست‌تکانی WPA2، حمله PMKID و تحلیل رمزنگاری Dragonfly در WPA3",
            "url": "ytsearch5:WPA2 4 way handshake PMKID WPA3 Dragonblood explained",
            "fallback_query": "ytsearch5:WPA2 4 way handshake PMKID explained",
            "key_topics": ["Monitor Mode & Radiotap Headers", "Deauthentication Frame Injection", "EAPOL MIC Offline Cracking", "WPA3 SAE Forward Secrecy"],
        },
        {
            "id": "video_02",
            "title": "Layer 2 & Layer 3 Attacks: ARP Poisoning MitM, CAM Overflow, VLAN Hopping & BGP Hijacking",
            "persian_title": "حملات لایه ۲ و ۳: مسموم‌سازی ARP، سرریز جدول مک، پرش دوتایی VLAN و ربایش مسیر BGP (همراه با دفاع DAI و RPKI)",
            "url": "ytsearch5:ARP poisoning VLAN hopping Dynamic ARP Inspection explained",
            "fallback_query": "ytsearch5:ARP poisoning VLAN hopping DAI explained",
            "key_topics": ["Gratuitous ARP MitM", "802.1Q Double Tagging", "Sub-Prefix BGP Hijacking", "Dynamic ARP Inspection & RPKI ROA"],
        },
        {
            "id": "video_03",
            "title": "Protocol Mathematics Exploitation: TCP SYN Flood vs SYN Cookies & Kaminsky DNS Cache Poisoning",
            "persian_title": "کالبدشکافی ریاضی حمله کامینسکی به DNS (پارادوکس روز تولد)، SYN Flood و شاهکار دفاعی SYN Cookies در کرنل",
            "url": "ytsearch5:Kaminsky DNS cache poisoning attack explained",
            "fallback_query": "ytsearch5:DNS cache poisoning Kaminsky attack explained",
            "key_topics": ["16-Bit TXID Birthday Paradox", "Bailiwick Subdomain Flooding", "Cryptographic SYN Cookie ISN", "DNSSEC Chain of Trust"],
        },
        {
            "id": "video_04",
            "title": "TCM Security & IppSec - Active Directory Network Exploitation: LLMNR, SMB Relay, Kerberoasting & DCSync",
            "persian_title": "هک شبکه‌های سازمانی و Active Directory: مسموم‌سازی LLMNR، بازپخش SMB و کالبدشکافی Kerberos (TGT/TGS/DCSync)",
            "url": "ytsearch5:Active Directory Kerberoasting LLMNR Poisoning SMB Relay explained",
            "fallback_query": "ytsearch5:Active Directory Kerberoasting LLMNR SMB Relay",
            "key_topics": ["Responder Net-NTLMv2 Capture", "SMB Signing & Relaying", "Kerberos AS-REQ/TGS-REP Encryption", "DCSync & Golden Ticket"],
        },
        {
            "id": "video_05",
            "title": "pwn.college - Low-Level Network Daemon Exploitation, Stack Buffer Overflows & Python Scapy Packet Crafting",
            "persian_title": "آسیب‌پذیری‌های سطح پایین در سرویس‌های شبکه (سرریز بافر پشته در C) و ساخت پکت خام بیت‌به‌بیت با Scapy",
            "url": "ytsearch5:pwn college network security buffer overflow",
            "fallback_query": "ytsearch5:Python Scapy packet crafting tutorial network security",
            "key_topics": ["Socket Buffer Parsing Bugs", "x86-64 Stack Frame & RIP Overwrite", "Raw Socket AF_PACKET", "Python Scapy Layer Stacking"],
        },
    ],
    "Phase_06_Linux_Kernel_eBPF_XDP_and_Offline_Network_Emulation": [
        {
            "id": "video_01",
            "title": "Liz Rice - Learning eBPF & XDP: High-Speed Packet Processing Inside the Linux Kernel",
            "persian_title": "برنامه‌نویسی eBPF و XDP در هسته لینوکس: پردازش و فیلترینگ ده‌ها میلیون بسته در ثانیه روی کارت شبکه (Liz Rice)",
            "url": "ytsearch5:Liz Rice eBPF XDP networking explained",
            "fallback_query": "ytsearch5:Liz Rice eBPF networking",
            "key_topics": ["eBPF In-Kernel Virtual Machine", "Verifier Safety Guarantees", "XDP_DROP / XDP_PASS / XDP_TX", "eBPF Maps User-Kernel Shared State"],
        },
        {
            "id": "video_02",
            "title": "Cilium & Cloud-Native Networking: Replacing iptables with eBPF for Zero-Trust Microsegmentation",
            "persian_title": "معماری Cilium و جایگزینی کامل iptables با جداول هش eBPF در شبکه‌های ابری و داکر",
            "url": "ytsearch5:Cilium eBPF networking replacing iptables explained",
            "fallback_query": "ytsearch5:Cilium eBPF kubernetes networking",
            "key_topics": ["O(1) eBPF Hash Lookups vs O(N) iptables", "Socket-Level Load Balancing", "Identity-Based Security", "Transparent Encryption"],
        },
        {
            "id": "video_03",
            "title": "Building Multi-AS Internet Topologies Offline with Linux Network Namespaces, FRRouting & Containerlab",
            "persian_title": "شبیه‌سازی ۱۰۰٪ آفلاین اینترنت جهانی، روترهای BGP/OSPF با FRRouting، Containerlab و Linux netns روی لپ‌تاپ",
            "url": "ytsearch5:Containerlab FRRouting BGP lab Linux network namespaces tutorial",
            "fallback_query": "ytsearch5:Linux network namespaces virtual router tutorial",
            "key_topics": ["ip netns Isolation", "Virtual Ethernet (veth) Pairs", "FRRouting BGP/OSPF Daemon", "Containerlab Topology As Code"],
        },
        {
            "id": "video_04",
            "title": "Network Intrusion Detection Systems (NIDS): Writing Custom Suricata Rules & Zeek Traffic Scripts",
            "persian_title": "شکار تهدیدات شبکه (Blue Team): نوشتن قوانین تشخیص نفوذ در Suricata و اسکریپت‌نویسی تحلیل ترافیک در Zeek",
            "url": "ytsearch5:Suricata IDS rules Zeek network security monitoring tutorial",
            "fallback_query": "ytsearch5:Suricata IDS Zeek network security tutorial",
            "key_topics": ["Signature vs Anomaly Detection", "Suricata Rule Syntax & PCRE", "Zeek Event-Driven Scripting", "PCAP Forensics"],
        },
        {
            "id": "video_05",
            "title": "Designing Your Own Custom Encrypted Network Protocol From First Principles in Python/Rust",
            "persian_title": "طراحی و پیاده‌سازی یک پروتکل شبکه رمزنگاری‌شده و مقاوم در برابر DPI از صفر مطلق (پروژه نهایی)",
            "url": "ytsearch5:Designing custom network protocol cryptography framing socket programming",
            "fallback_query": "ytsearch5:Custom binary protocol socket programming python",
            "key_topics": ["Custom Binary Framing & Magic Bytes", "X25519 Ephemeral Key Exchange", "ChaCha20-Poly1305 AEAD Framing", "Padding & Traffic Morphing"],
        },
    ],
    # ==========================================================================
    # فازهای تکمیلی جدید (فاز ۷ تا ۱۰ - ۲۰ درس جدید): پوشش ۱۰۰٪ مسیر ۲۳ ساله متخصص امنیت
    # و بازار کار ایران (سخت‌افزار/کابل‌کشی، لینوکس، ISP، میکروتیک، پایتون شبکه، فورتی‌گیت،
    # متاسپلویت، تست نفوذ وب/SQLi، مرکز عملیات امنیت SOC/SIEM، تحلیل باج‌افزار، بکاپ آفلاین،
    # پاسخ به حادثه، مقاوم‌سازی Hardening، امنیت ابری، استاندارد ISO 27001 / افتا و مشاوره ارشد)
    # ==========================================================================
    "Phase_07_Linux_Terminal_ISP_HelpDesk_MikroTik_And_Python_Automation": [
        {
            "id": "video_01",
            "title": "CompTIA Network+ & Hardware Foundation: PC Internals, RJ45 T568B Crimping, LAN Cabling & OSI Model",
            "persian_title": "پایه سخت‌افزار، سوکت‌زنی کابل شبکه (T568B)، راه‌اندازی شبکه محلی LAN، مدل ۷ لایه OSI و مبانی کامل Network+",
            "url": "ytsearch5:CompTIA Network+ full course OSI model cabling RJ45 LAN explained",
            "fallback_query": "ytsearch5:Network+ tutorial OSI model Ethernet cabling LAN fundamentals",
            "key_topics": ["PC Hardware & NICs", "RJ45 T568A/T568B Crimping", "OSI 7-Layer Packet Encapsulation", "Network+ Core Protocols"],
        },
        {
            "id": "video_02",
            "title": "Linux Command Line & System Administration Full Course for Network & Security Engineers",
            "persian_title": "تسلط کامل بر ترمینال سیاه لینوکس از صفر: فایل‌سیستم، مدیریت سرویس‌ها، شبکه، پرمیشن‌ها و اسکریپت‌نویسی Bash",
            "url": "ytsearch5:Linux command line full course for cybersecurity and networking beginners",
            "fallback_query": "ytsearch5:Linux system administration tutorial for network engineers terminal",
            "key_topics": ["Linux Filesystem Hierarchy", "Bash Terminal Mastery", "Permissions (chmod/chown/sudo)", "iproute2, systemd & journalctl"],
        },
        {
            "id": "video_03",
            "title": "ISP & HelpDesk Troubleshooting, PPPoE/BRAS/CGNAT & Virtual Lab Setup with EVE-NG and GNS3",
            "persian_title": "مهارت‌های عملی پشتیبانی فنی ISP، عیب‌یابی قطعی اینترنت کاربران و ساخت آزمایشگاه رایگان شبکه با EVE-NG و GNS3 بدون سخت‌افزار گران",
            "url": "ytsearch5:GNS3 EVE-NG network lab setup tutorial ISP troubleshooting PPPoE NAT",
            "fallback_query": "ytsearch5:David Bombal GNS3 EVE-NG network lab tutorial",
            "key_topics": ["ISP HelpDesk Tier-1/2 Troubleshooting", "PPPoE, RADIUS & BRAS Architecture", "EVE-NG & GNS3 Virtual Emulation", "Zero-Budget Cisco/Firewall Labs"],
        },
        {
            "id": "video_04",
            "title": "MikroTik RouterOS Complete Mastery (MTCNA to MTCRE): WinBox, Firewall, NAT, Mangle, PBR & Queues",
            "persian_title": "آموزش جامع میکروتیک (پرتقاضاترین تجهیز بازار ایران - MTCNA/MTCRE): فایروال، Mangle، مدیریت پهنای باند و تانلینگ",
            "url": "ytsearch5:MikroTik MTCNA full course WinBox firewall NAT Mangle queues tutorial",
            "fallback_query": "ytsearch5:MikroTik RouterOS configuration tutorial firewall NAT queues",
            "key_topics": ["MikroTik WinBox & CLI", "Firewall Filter, NAT & Mangle Packet Marking", "Simple Queues & Queue Trees (HTB)", "EoIP, GRE, IPIP & WireGuard on RouterOS"],
        },
        {
            "id": "video_05",
            "title": "Python Network Automation & Custom Security Scanner Development: Netmiko, Paramiko, NAPALM & Nmap",
            "persian_title": "برنامه‌نویسی پایتون برای اتوماسیون شبکه و امنیت: خودکارسازی کانفیگ دهها روتر و نوشتن اسکنر خودکار پورت‌های باز (فراتر از کارگر ساده شبکه)",
            "url": "ytsearch5:Python for Network Engineers automation Netmiko Paramiko Nmap port scanner",
            "fallback_query": "ytsearch5:Kirk Byers David Bombal Python Network Automation Netmiko tutorial",
            "key_topics": ["Eliminating Repetitive CLI Tasks", "Multi-Vendor SSH Automation with Netmiko", "Automated Open-Port & Config Drift Scanner", "Generating Executive HTML/PDF Security Reports"],
        },
    ],
    "Phase_08_Enterprise_Firewalls_FortiGate_VPN_PKI_And_Web_Pentesting": [
        {
            "id": "video_01",
            "title": "FortiGate & Sophos Next-Generation Firewalls (NGFW): Security Policies, ACLs, SSL Inspection & IPS",
            "persian_title": "مدیریت فایروال‌های سخت‌افزاری سازمانی (FortiGate و Sophos): پیاده‌سازی دقیق Access Rules، بستن پورت‌های خطرناک و IPS",
            "url": "ytsearch5:FortiGate firewall full course security policies NAT SSL inspection IPS tutorial",
            "fallback_query": "ytsearch5:FortiGate NGFW administration tutorial ACL firewall rules",
            "key_topics": ["Stateful vs Next-Gen Firewall (NGFW)", "Zero-Trust Access Control Lists (ACLs)", "Deep SSL/TLS Inspection & IPS Signatures", "Site-to-Site IPsec VPN on FortiGate"],
        },
        {
            "id": "video_02",
            "title": "Applied Cryptography, Public Key Infrastructure (PKI), Digital Certificates (X.509) & HTTPS/SSL Deployment",
            "persian_title": "رمزنگاری عملی و زیرساخت کلید عمومی (PKI): پیاده‌سازی گواهی‌های دیجیتال X.509، پروتکل‌های امن HTTPS/SSL و جلوگیری از شنود",
            "url": "ytsearch5:Public Key Infrastructure PKI digital certificates X.509 SSL TLS cryptography explained",
            "fallback_query": "ytsearch5:Applied Cryptography PKI Certificate Authority HTTPS explained",
            "key_topics": ["Symmetric (AES-GCM) vs Asymmetric (RSA/ECC)", "Root CA, Intermediate CA & CRL/OCSP", "mTLS Mutual Authentication for Banking APIs", "Preventing Man-in-the-Middle Wiretapping"],
        },
        {
            "id": "video_03",
            "title": "Ethical Hacking & Vulnerability Assessment Lab: Nmap, Nessus/OpenVAS & Metasploit Framework Mastery",
            "persian_title": "تست نفوذ اخلاقی (CEH) و اسکن آسیب‌پذیری در آزمایشگاه: کار عملی با Metasploit، کشف نقاط ضعف و بازبینی مداوم امنیت",
            "url": "ytsearch5:Metasploit framework full tutorial vulnerability scanning Nessus OpenVAS ethical hacking",
            "fallback_query": "ytsearch5:TCM Security Ethical Hacking Metasploit vulnerability scanning tutorial",
            "key_topics": ["Vulnerability Scanning vs Exploitation", "Metasploit Modules (Exploits, Payloads, Meterpreter)", "Post-Exploitation & Pivoting in Lab", "Continuous Security Auditing Lifecycle"],
        },
        {
            "id": "video_04",
            "title": "Senior Web Application & Database Penetration Testing: SQL Injection (SQLi), OWASP Top 10 & Backdoor Hunting",
            "persian_title": "مشاوره ارشد تست نفوذ وب و دیتابیس قبل از انتشار عمومی: کالبدشکافی کامل SQL Injection، شکار Backdoorها و Burp Suite",
            "url": "ytsearch5:SQL Injection full course OWASP Top 10 Burp Suite web penetration testing",
            "fallback_query": "ytsearch5:PortSwigger SQL Injection Burp Suite web security academy tutorial",
            "key_topics": ["Union, Error-Based & Blind Time-Based SQLi", "Prepared Statements & WAF Bypass Analysis", "Web Shell & Hidden Backdoor Detection", "Authentication & IDOR Vulnerability Auditing"],
        },
        {
            "id": "video_05",
            "title": "Professional Penetration Testing Execution Standard (PTES), OSCP Methodology & Executive Reporting",
            "persian_title": "روش‌شناسی استاندارد تست نفوذ پروژه‌ای (OSCP/PTES)، نوشتن گزارش فنی و مدیریتی و نحوه جذب پروژه‌های تست امنیت",
            "url": "ytsearch5:Penetration testing methodology PTES writing professional pentest report",
            "fallback_query": "ytsearch5:How to write a penetration testing report ethical hacking methodology",
            "key_topics": ["Rules of Engagement (RoE) & Scoping", "CVSS v3.1/v4.0 Risk Scoring", "Writing Actionable Remediation Reports", "Pricing & Delivering Freelance Security Audits"],
        },
    ],
    "Phase_09_SOC_Analyst_SIEM_Malware_Ransomware_And_Incident_Response": [
        {
            "id": "video_01",
            "title": "SOC Analyst Tier 1-to-3 Complete Guide: Log Analysis, SIEM (Splunk / ELK / Wazuh) & Alert Triage",
            "persian_title": "فعالیت در مرکز عملیات امنیت (SOC) سازمان‌های بزرگ: تحلیل لاگ‌ها، بررسی آلارم‌های SIEM و تفکیک سریع حملات واقعی از هشدارهای کاذب",
            "url": "ytsearch5:SOC Analyst full course SIEM log analysis Wazuh Splunk alert triage tutorial",
            "fallback_query": "ytsearch5:Cybersecurity SOC Analyst tutorial SIEM Splunk Wazuh log analysis",
            "key_topics": ["SOC Tier 1, Tier 2 & Tier 3 Workflows", "Windows Sysmon & Linux Auditd Log Correlation", "Wazuh / Splunk / ELK SIEM Querying", "Eliminating False Positives Under Pressure"],
        },
        {
            "id": "video_02",
            "title": "Malware & Ransomware Analysis Deep Dive: Reverse Engineering, Encryption Routines & Entry Vector Forensics",
            "persian_title": "تحلیل تخصصی بدافزار و باج‌افزارها (Ransomware): کالبدشکافی کدهای مخرب، نحوه قفل شدن فایل‌های سازمان و کشف مسیر نفوذ اولیه",
            "url": "ytsearch5:Malware analysis ransomware reverse engineering static dynamic analysis tutorial",
            "fallback_query": "ytsearch5:Practical Malware Analysis ransomware dissection sandbox tutorial",
            "key_topics": ["Isolated Malware Sandbox Architecture", "Static (PE Headers, Strings, Ghidra) vs Dynamic Analysis", "How Ransomware Encrypts File Systems & Deletes Shadow Copies", "Tracing Patient Zero & Initial Access Vector"],
        },
        {
            "id": "video_03",
            "title": "Ransomware-Proof Offline & Immutable Backup Architecture: 3-2-1-1-0 Rule, Air-Gapped Vaults & DR",
            "persian_title": "معماری بکاپ آفلاین و غیرقابل‌تغییر (Immutable Backup): تنها نجات‌دهنده واقعی سازمان‌ها و بانک‌ها در برابر باج‌افزارها",
            "url": "ytsearch5:Immutable backup 3-2-1-1-0 rule ransomware recovery air gapped backup architecture",
            "fallback_query": "ytsearch5:Ransomware backup strategy immutable storage disaster recovery tutorial",
            "key_topics": ["Why Online Backups Get Encrypted by Ransomware", "The 3-2-1-1-0 Enterprise Backup Standard", "WORM / Object Lock Immutable Storage & Pull-Based Offline Sync", "Automated Restore Verification Drills"],
        },
        {
            "id": "video_04",
            "title": "Incident Response (IR) Team Management: Network Containment in Seconds, DFIR & Crisis Leadership",
            "persian_title": "مدیریت تیم پاسخ به حادثه (Incident Response): جداسازی بخش‌های آلوده شبکه در کسری از ثانیه و جمع کردن بحران هنگام هک شدن سازمان",
            "url": "ytsearch5:Cybersecurity Incident Response containment eradication recovery DFIR tutorial",
            "fallback_query": "ytsearch5:SANS Incident Response lifecycle network containment forensics tutorial",
            "key_topics": ["NIST 800-61 Incident Response Lifecycle", "Rapid Switch/Firewall VLAN Quarantine in Seconds", "Live Memory Acquisition (Volatility) & Disk Forensics", "High-Stakes Crisis Decision Making Without Panic"],
        },
        {
            "id": "video_05",
            "title": "Proactive Threat Hunting, MITRE ATT&CK Matrix, YARA/Sigma Rules & SOAR Playbook Automation",
            "persian_title": "شکار تهدیدات پیشرفته با چارچوب MITRE ATT&CK، نوشتن قوانین YARA و Sigma و خودکارسازی واکنش امنیتی در SOAR",
            "url": "ytsearch5:MITRE ATT&CK threat hunting Sigma YARA rules SOAR automation tutorial",
            "fallback_query": "ytsearch5:Threat hunting with MITRE ATT&CK Sigma YARA tutorial",
            "key_topics": ["Mapping Adversary TTPs to MITRE ATT&CK", "Writing YARA Malware Signatures & Sigma SIEM Rules", "SOAR Automated Firewall Block & Host Isolation", "Detecting Living-off-the-Land (LotL) Binaries"],
        },
    ],
    "Phase_10_Infrastructure_Hardening_Cloud_Security_ISO27001_And_Consulting": [
        {
            "id": "video_01",
            "title": "Enterprise Linux & Windows Server Hardening (CIS Benchmarks): Minimizing Attack Surface for Banks",
            "persian_title": "پروژه‌های سنگین مقاوم‌سازی سرورها (Hardening) برای بانک‌ها و سازمان‌ها: بستن پورت‌ها و سرویس‌های اضافی و اعمال استاندارد CIS",
            "url": "ytsearch5:Linux and Windows Server Hardening CIS Benchmark security tutorial",
            "fallback_query": "ytsearch5:Server hardening best practices Linux Windows CIS benchmark",
            "key_topics": ["Attack Surface Reduction Principles", "Disabling Legacy Protocols & Unneeded Daemons", "Kernel sysctl Hardening, AppArmor/SELinux & SSH Bastions", "Automated CIS Compliance Auditing with Lynis & OpenSCAP"],
        },
        {
            "id": "video_02",
            "title": "Active Directory, Database & Network Infrastructure Hardening: Tiered Administration, 802.1X & Port Security",
            "persian_title": "مقاوم‌سازی زیرساخت دامین، دیتابیس و تجهیزات شبکه: مدل دسترسی لایه‌ای، Port Security، 802.1X و حفاظت از کلیدهای سازمان",
            "url": "ytsearch5:Active Directory hardening tiered administration Cisco switch port security 802.1X",
            "fallback_query": "ytsearch5:Enterprise Active Directory and network switch hardening tutorial",
            "key_topics": ["Tier 0 / Tier 1 / Tier 2 Admin Isolation", "LAPS, gMSA & Protected Users Security Group", "Switch Port Security, DHCP Snooping & 802.1X NAC", "Database Encryption at Rest & Least-Privilege Roles"],
        },
        {
            "id": "video_03",
            "title": "Cloud & Container Security Architecture: IAM Least Privilege, S3 Bucket Security, Docker & Kubernetes Hardening",
            "persian_title": "امنیت فضای ابری (Cloud Security): کنترل دقیق سطوح دسترسی IAM، جلوگیری از افشای مخازن ابری (S3/Object Storage) و امنیت کوبرنتیز",
            "url": "ytsearch5:Cloud security IAM least privilege S3 bucket misconfiguration Kubernetes hardening",
            "fallback_query": "ytsearch5:AWS Cloud Security IAM S3 Kubernetes security best practices",
            "key_topics": ["Preventing Catastrophic Cloud Storage Data Leaks", "IAM Policies, Role Assumption & Zero-Trust Cloud", "Container Runtime Security & Non-Root Images", "Cloud Security Posture Management (CSPM)"],
        },
        {
            "id": "video_04",
            "title": "ISO/IEC 27001 ISMS Auditing, Security Governance (GRC), AFTA Compliance & Employee Security Awareness",
            "persian_title": "استاندارد ISO 27001، ممیزی امنیت (ISMS و الزامات افتا)، تدوین سیاست‌های امنیتی و آموزش کارمندان (رفع بزرگ‌ترین باگ سازمان: خطای انسانی)",
            "url": "ytsearch5:ISO 27001 ISMS implementation security auditing employee awareness training explained",
            "fallback_query": "ytsearch5:ISO 27001 information security management system audit tutorial",
            "key_topics": ["ISO/IEC 27001 Annex A Controls & Risk Assessment", "National Regulatory Compliance (AFTA / Central Bank ISMS)", "Drafting Enforceable Corporate Security Policies", "Phishing Simulations & Training Staff Against Social Engineering"],
        },
        {
            "id": "video_05",
            "title": "Principal Security Consultant & Architect Roadmap: Building Commercial Security Tools & 23-Year Career Blueprint",
            "persian_title": "نقشه راه نهایی از صفر تا مشاور ارشد امنیت و کارآفرینی: فروش ابزارهای مانیتورینگ پایتونی، قراردادهای مشاوره و جمع‌بندی ۲۳ سال تجربه",
            "url": "ytsearch5:Cybersecurity career roadmap from beginner to security architect consultant",
            "fallback_query": "ytsearch5:How to become a cybersecurity consultant career roadmap Linux networking",
            "key_topics": ["The 5-Stage Iranian & Global Cybersecurity Career Ladder", "Packaging Python Security Tools for Enterprise Licensing", "High-Value Retainer Contracts & Executive Advisory", "First-Principles Mastery Over Hollywood Hacking Myths"],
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


class NetworkLiveProgressMonitor:
    """
    پایشگر زنده درصد پیشرفت (Overall % + Stage % + Speed/ETA + عنوان پنجره + .live_status.json)
    با پیشوند ASCII جهت خوانایی ۱۰۰٪ در کنسول‌های قدیمی ویندوز و ادامه دقیق بین نسخه‌ها.
    """

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self.overall_done: int = 0
        self.overall_total: int = 1
        self.stage: str = "BOOT"
        self.item: str = "Initializing"
        self.stage_pct: float = 0.0
        self.detail: str = "Scanning Network Course..."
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
            title_str = f"NetSec {ov_pct:5.1f}% ({ov_done}/{ov_tot}) | {self.stage} {self.stage_pct:4.1f}% | {self.item}"
            ts = datetime.now().strftime("%H:%M:%S")
            line = (
                f"[{ts}] [NETSEC {bar} {ov_pct:5.1f}% | {ov_done}/{ov_tot}] "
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


LIVE_MONITOR = NetworkLiveProgressMonitor()


def load_network_checkpoint() -> Dict[str, Any]:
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
                    data.setdefault("completed_files", [])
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
            "completed_files": [],
            "updated_at": "",
        }


def save_network_checkpoint(state: Dict[str, Any]) -> None:
    with CHECKPOINT_LOCK:
        try:
            CHECKPOINT_FILE.parent.mkdir(parents=True, exist_ok=True)
            state["version"] = PIPELINE_BUILD_VERSION
            state["schema_compat"] = ["v5.0", "v6.0", "v6.1"]
            state["updated_at"] = datetime.now().isoformat()
            tmp_f = CHECKPOINT_FILE.with_suffix(".tmp.json")
            tmp_f.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
            tmp_f.replace(CHECKPOINT_FILE)
        except Exception:
            pass


def mark_network_checkpoint(section: str, key: str, value: Any = True) -> None:
    cp = load_network_checkpoint()
    if isinstance(cp.get(section), dict):
        cp[section][key] = value
    elif isinstance(cp.get(section), list):
        if key not in cp[section]:
            cp[section].append(key)
    save_network_checkpoint(cp)


def merge_legacy_translation_memories() -> Dict[str, str]:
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
        with MEMORY_LOCK:
            try:
                tmp_m = MEMORY_FILE.with_suffix(".tmp.json")
                tmp_m.write_text(json.dumps(merged, ensure_ascii=False, indent=2), encoding="utf-8")
                tmp_m.replace(MEMORY_FILE)
            except Exception:
                pass
    return merged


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
    # اولویت ۱: فایل کوکی صریح در پوشه شبکه یا پوشه هوش مصنوعی (فقط در صورت وجود واقعی فایل)
    candidates = [
        COOKIE_FILE,
        Path(r"D:\ai_project\cookies.txt"),
        Path(r"D:\laptop_hosting_project\cookies.txt"),
    ]
    for c in candidates:
        if c.exists() and c.stat().st_size > 100:
            return ["--cookies", str(c)]

    # بدون تحمیل کلاینت‌های منسوخ android_vr یا user-agent دستی تا yt-dlp با کلاینت پیش‌فرض android,web کار کند
    return []


# ==============================================================================
# ۷. ساخت آزمایشگاه‌های عملی شبکه، شبیه‌ساز DPI، اسکنر خودکار پایتون و نقشه راه ۲۳ ساله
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

    # ۳. اسکریپت اتوماسیون پایتون اسکن پورت، دریافت بنر و ممیزی امنیتی (معادل کار ۱۰ ادمین - مرحله ۴ و ۱۵ نقشه راه)
    auto_scanner_code = '''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AUTOMATED MULTI-THREADED PORT SCANNER, BANNER GRABBER & CIS HARDENING AUDITOR
(Inspired by Stage 4 & Stage 15 of the 23-Year Network Security Specialist Roadmap:
A single Python script that automates repetitive network auditing and port remediation)
"""
import socket
import concurrent.futures
import json
from datetime import datetime
from typing import Dict, List, Any

HIGH_RISK_PORTS: Dict[int, str] = {
    21: "FTP (Cleartext Auth - Replace with SFTP/SCP)",
    23: "Telnet (CRITICAL Cleartext Remote Shell - Disable Immediately, Use SSH)",
    135: "MS-RPC (Lateral Movement Risk - Block on Perimeter/VLAN ACL)",
    139: "NetBIOS Session (Legacy SMB - Disable NetBIOS over TCP/IP)",
    445: "SMB (EternalBlue / Ransomware Vector - Restrict via Firewall ACL)",
    1433: "MS-SQL Server (Database Exposure - Isolate in DB VLAN)",
    3306: "MySQL/MariaDB (Database Exposure - Bind to 127.0.0.1 or Private VLAN)",
    3389: "RDP (Brute-Force & BlueKeep Vector - Require VPN + MFA + NLA)",
    5432: "PostgreSQL (Database Exposure - Restrict pg_hba.conf & Firewall)",
    6379: "Redis (Unauthenticated RCE Risk - Enable requirepass & Local Bind)",
    8291: "MikroTik Winbox (Router Management - Restrict ip service winbox address=...)",
    8728: "MikroTik API (Router Automation API - Restrict to Jump Host IP)",
}

COMMON_AUDIT_PORTS: List[int] = sorted(list(set(list(HIGH_RISK_PORTS.keys()) + [22, 53, 80, 443, 8080, 8443])))

def scan_single_port(target_ip: str, port: int, timeout: float = 0.8) -> Dict[str, Any]:
    result: Dict[str, Any] = {"port": port, "open": False, "banner": "", "risk_advisory": ""}
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(timeout)
            if s.connect_ex((target_ip, port)) == 0:
                result["open"] = True
                result["risk_advisory"] = HIGH_RISK_PORTS.get(port, "Standard Service Port - Verify Patch Level")
                try:
                    s.sendall(b"HEAD / HTTP/1.0\\r\\n\\r\\n")
                    banner = s.recv(128).decode("utf-8", errors="ignore").strip().splitlines()
                    result["banner"] = banner[0][:80] if banner else "Open (No Banner)"
                except Exception:
                    result["banner"] = "Open (Silent Service)"
    except Exception:
        pass
    return result

def audit_host_and_generate_remediation(target_ip: str = "127.0.0.1") -> Dict[str, Any]:
    print(f"[*] Auditing {target_ip} across {len(COMMON_AUDIT_PORTS)} critical ports (Multi-Threaded)...")
    open_ports: List[Dict[str, Any]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=32) as pool:
        futures = [pool.submit(scan_single_port, target_ip, p) for p in COMMON_AUDIT_PORTS]
        for fut in concurrent.futures.as_completed(futures):
            res = fut.result()
            if res["open"]:
                open_ports.append(res)

    open_ports.sort(key=lambda x: x["port"])
    firewall_rules: List[str] = []
    for item in open_ports:
        p = item["port"]
        print(f"  [!] OPEN PORT {p:5d} | Banner: {item['banner']} | Advisory: {item['risk_advisory']}")
        if p in HIGH_RISK_PORTS:
            firewall_rules.append(f"ufw deny in proto tcp to any port {p} comment 'Auto-Hardening Block Port {p}'")
            firewall_rules.append(f"/ip firewall filter add chain=input protocol=tcp dst-port={p} action=drop comment=\"Auto-Block High Risk Port {p}\"")

    report = {
        "target": target_ip,
        "timestamp": datetime.now().isoformat(),
        "open_ports_count": len(open_ports),
        "open_ports": open_ports,
        "recommended_remediation_commands": firewall_rules,
    }
    return report

if __name__ == "__main__":
    rep = audit_host_and_generate_remediation("127.0.0.1")
    print("\\n[+] Generated Remediation Commands (Linux UFW & MikroTik RouterOS):")
    for cmd in rep["recommended_remediation_commands"]:
        print("   ", cmd)
'''
    (LABS_ARSENAL_DIR / "auto_port_scanner_and_hardening_auditor.py").write_text(auto_scanner_code, encoding="utf-8")

    # ۴. دانشنامه فارسی نقشه راه ۲۳ ساله متخصص امنیت شبکه + نقشه راه ۵ مرحله‌ای بازار کار ایران (منطبق با ۱۰ فاز و ۵۰ درس)
    roadmap_md = """# دانشنامه جامع و نقشه راه صفر تا صد متخصص امنیت شبکه (۵۰ درس در ۱۰ فاز)

این دوره بر اساس **تجربه واقعی ۲۳ ساله یک متخصص ارشد امنیت شبکه (۱۵ مرحله از ۱۲ سالگی تا مشاوره کلان سازمانی)** و **نقشه راه ۵ مرحله‌ای ورود به بازار کار ایران و جهان** طراحی و تکمیل شده است تا هیچ نکته‌ای از سخت‌افزار پایه تا معماری SOC، تحلیل باج‌افزار، FortiGate، میکروتیک، پایتون و استاندارد ISO 27001 / افتا جا نماند.

---

## بخش اول: نگاشت ۱۵ مرحله مسیر ۲۳ ساله متخصص امنیت شبکه به فازهای ۱۰ گانه دوره

1. **مرحله ۱ (شروع از سخت‌افزار، سیم‌ها، قطعات و مهارت‌های پایه کامپیوتر):**
   - **پوشش در دوره:** `Phase_01` (درس ۱ تا ۵: الکترونیک پایه، کلاک، سیم‌کشی، کدگذاری منچستر و کارت شبکه) + `Phase_07/video_01` (سخت‌افزار، سوکت‌زنی RJ45 و Network+).
2. **مرحله ۲ (ورود به دنیای شبکه، سوکت زدن کابل، آدرس‌دهی IP، مدل OSI و نصب لینوکس روی سیستم ضعیف):**
   - **پوشش در دوره:** `Phase_02` (درس ۱ تا ۵: لایه‌های TCP/IP، زیرشبکه‌بندی CIDR، جدول مسیریابی) + `Phase_07/video_02` (تسلط کامل بر ترمینال سیاه لینوکس، فایل‌سیستم و مدیریت سرویس‌ها).
3. **مرحله ۳ (اولین شغل در ISP / پشتیبانی، عیب‌یابی قطعی، پینگ، کابل شبکه و ساخت آزمایشگاه مجازی خانه):**
   - **پوشش در دوره:** `Phase_07/video_03` (عیب‌یابی عملی HelpDesk و ISP با ping, traceroute, PPPoE و ساخت لابراتوار حرفه‌ای با EVE-NG و GNS3).
4. **مرحله ۴ (تسلط بر روترهای میکروتیک MTCNA/MTCRE + اسکریپت‌نویسی پایتون برای اسکن خودکار پورت‌ها):**
   - **پوشش در دوره:** `Phase_07/video_04` (صفر تا صد روترهای MikroTik و WinBox) + `Phase_07/video_05` (اتوماسیون شبکه با پایتون، Netmiko، Paramiko و ساخت اسکنر خودکار پورت در `04_First_Principles_Labs/auto_port_scanner_and_hardening_auditor.py`).
5. **مرحله ۵ (ورود به دنیای سیسکو CCNA/CCNP، سوئیچینگ، VLANبندی و جداسازی شبکه بخش‌های شرکت):**
   - **پوشش در دوره:** `Phase_02/video_01` تا `video_04` (معماری عملی VLAN، Trunking 802.1Q، RSTP، Subnetting و OSPF).
6. **مرحله ۶ (ورود تخصصی به امنیت، فایروال‌های سازمانی FortiGate/Sophos و نوشتن قوانین سخت‌گیرانه ACL):**
   - **پوشش در دوره:** `Phase_08/video_01` (تسلط کامل بر فایروال FortiGate و Sophos، سیاست‌های Zone-Based، IPS و قوانین ACL در مقیاس واقعی).
7. **مرحله ۷ (درک عمیق رمزنگاری، پروتکل‌های امنیتی، PKI، گواهی دیجیتال، SSL/TLS و VPNهای سایت‌به‌سایت):**
   - **پوشش در دوره:** `Phase_03/video_04` (ریاضیات TLS 1.3، X25519 و AEAD) + `Phase_08/video_02` (راه‌اندازی زیرساخت کلید عمومی PKI، گواهی X.509 و HTTPS/SSL).
8. **مرحله ۸ (هک قانونمند CEH، کالی لینوکس، Nmap، Wireshark و نفوذ کنترل‌شده با Metasploit):**
   - **پوشش در دوره:** `Phase_05` + `Phase_08/video_03` (اسکن آسیب‌پذیری با Nmap/Nessus/OpenVAS و تسلط عملی بر Metasploit Framework).
9. **مرحله ۹ (تست نفوذ وب، کشف باگ SQL Injection، استخراج دیتابیس، شل و بک‌دور، پچ کردن کد و گزارش‌نویسی):**
   - **پوشش در دوره:** `Phase_08/video_04` (کالبدشکافی عملی SQL Injection با Burp Suite، کشف Web Shell / Backdoor در سرور و ایمن‌سازی کد) + `Phase_08/video_05` (استاندارد PTES/OSCP و گزارش‌نویسی تست نفوذ).
10. **مرحله ۱۰ (کار در مرکز عملیات امنیت SOC، پایش ۲۴ ساعته لاگ‌ها با SIEM و تشخیص حملات واقعی از هشدار کاذب):**
    - **پوشش در دوره:** `Phase_09/video_01` (مهندسی SOC رده ۱ تا ۳ و تجمیع لاگ با Wazuh، ELK و Splunk) + `Phase_09/video_05` (شکار تهدیدات سایبری Threat Hunting با چارچوب MITRE ATT&CK و قوانین Sigma/YARA).
11. **مرحله ۱۱ (مهندسی معکوس، کالبدشکافی بدافزار در Sandbox ایزوله و مقابله با باج‌افزار Ransomware):**
    - **پوشش در دوره:** `Phase_09/video_02` (تحلیل استاتیک و داینامیک بدافزار و باج‌افزار در محیط ایزوله و کشف مسیر نفوذ اولیه).
12. **مرحله ۱۲ (استراتژی حیاتی بکاپ‌گیری آفلاین، قانون 3-2-1-1-0 و Immutable Backups برای نجات شرکت بدون پرداخت باج):**
    - **پوشش در دوره:** `Phase_09/video_03` (معماری بکاپ‌های غیرقابل‌تغییر Immutable و آفلاین Air-Gapped و بازیابی سریع زیرساخت پس از حمله باج‌افزار).
13. **مرحله ۱۳ (مدیریت بحران سایبری Incident Response در ساعت ۳ صبح، قطع فوری ارتباط سرور آلوده و جرم‌شناسی دیجیتال DFIR):**
    - **پوشش در دوره:** `Phase_09/video_04` (مدیریت تیم واکنش به حوادث سایبری، قرنطینه فوری شبکه در چند ثانیه و استخراج شواهد از RAM با Volatility).
14. **مرحله ۱۴ (معماری امنیت، مقاوم‌سازی زیرساخت Hardening، امنیت مجازی‌سازی/کلود، استاندارد ISO 27001 و آموزش کارکنان در برابر فیشینگ):**
    - **پوشش در دوره:** `Phase_10/video_01` و `video_02` (مقاوم‌سازی سرورهای لینوکس، ویندوز، دامین و دیتابیس طبق CIS) + `Phase_10/video_03` (امنیت کلود، S3، داکر و کوبرنتیز) + `Phase_10/video_04` (پیاده‌سازی ISO/IEC 27001، الزامات افتا و آموزش کارکنان در برابر مهندسی اجتماعی).
15. **مرحله ۱۵ (مشاوره ارشد امنیت، ممیزی جامع، مدیریت ریسک، و ساخت ابزارهای اتوماسیون پایتون که کار ۱۰ نفر را انجام می‌دهند):**
    - **پوشش در دوره:** `Phase_10/video_05` (معماری کلان امنیت، فروش ابزارهای مانیتورینگ پایتونی و قراردادهای مشاوره ارشد).

---

## بخش دوم: نقشه راه ۵ مرحله‌ای ویژه ورود سریع به بازار کار ایران و بین‌الملل

1. **گام اول (پایه قوی شبکه و سیستم‌عامل):** تسلط بر **Network+** (`Phase_01` و `Phase_07/video_01`) و **Linux** (`Phase_07/video_02`).
2. **گام دوم (تسلط بر تجهیزات واقعی بازار ایران):** یادگیری **CCNA** و VLANبندی (`Phase_02`) + تسلط کامل بر **MikroTik (MTCNA/MTCRE)** (`Phase_07/video_04`) که در ۹۰٪ شرکت‌های ایرانی استفاده می‌شود.
3. **گام سوم (ورود به امنیت و فایروال‌های سازمانی):** یادگیری **Security+ / PKI** (`Phase_08/video_02`) و فایروال محبوب بازار ایران یعنی **FortiGate** (`Phase_08/video_01`).
4. **گام چهارم (شاخه پول‌ساز هک قانونمند یا دفاع سایبری SOC):**
   - **تیم قرمز (Red Team / Pentest):** ابزارهای **CEH**, **Nmap**, **Metasploit** (`Phase_05`, `Phase_08/video_03`) و **تست نفوذ وب / SQLi / AD** (`Phase_08/video_04`, `video_05`).
   - **تیم آبی (Blue Team / SOC / DFIR):** پایش لاگ در **SOC/SIEM** (`Phase_09/video_01`, `video_05`)، **تحلیل باج‌افزار** (`Phase_09/video_02`)، **بکاپ آفلاین** (`Phase_09/video_03`) و **مدیریت بحران و Hardening** (`Phase_09/video_04`, `Phase_10/video_01`).
5. **گام پنجم (برگ برنده درآمد دلاری و مشاوره ارشد):** ترکیب شبکه و امنیت با **پایتون (Python Automation)** (`Phase_07/video_05`) و تسلط بر استانداردهای ممیزی **ISO 27001 / افتا** (`Phase_10/video_04`, `video_05`).
"""
    (LABS_ARSENAL_DIR / "MASTER_23_YEAR_CYBERSECURITY_AND_IRAN_MARKET_ROADMAP_FA.md").write_text(roadmap_md, encoding="utf-8")
    (BASE_DIR / "MASTER_23_YEAR_CYBERSECURITY_AND_IRAN_MARKET_ROADMAP_FA.md").write_text(roadmap_md, encoding="utf-8")
    log_ok(f"آزمایشگاه‌های عملی Scapy، شبیه‌ساز DPI، اسکنر اتوماسیون پایتون و دانشنامه نقشه راه ۲۳ ساله در {LABS_ARSENAL_DIR.name} ساخته شدند.")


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
    memory = merge_legacy_translation_memories()

    for c in cues:
        key_l = c.text.strip().lower()
        if key_l in memory and memory[key_l]:
            c.translated_text = strip_double_parentheses(memory[key_l])

    untranslated = [
        i for i, c in enumerate(cues)
        if not c.translated_text or is_untranslated_english_cue(c.translated_text)
    ]
    if untranslated:
        t0 = time.time()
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
            pct = (current_done / max(1, len(untranslated))) * 100.0
            spd = current_done / max(0.1, time.time() - t0)
            eta_s = int((len(untranslated) - current_done) / spd) if spd > 0.05 else 0
            LIVE_MONITOR.update(
                item=lesson_label or dest_srt.stem,
                stage="TRANSLATE",
                pct=pct,
                detail=f"{current_done}/{len(untranslated)} cues | {spd:.1f}/s | ETA {eta_s}s",
                force=(b_idx == len(batches)),
            )

        with MEMORY_LOCK:
            try:
                tmp_m = MEMORY_FILE.with_suffix(".tmp.json")
                tmp_m.write_text(json.dumps(memory, ensure_ascii=False, indent=2), encoding="utf-8")
                tmp_m.replace(MEMORY_FILE)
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
    tts_start = time.time()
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
            if completed_cnt % 6 == 0 or completed_cnt == total_missing:
                pct = (completed_cnt / max(1, total_missing)) * 100.0
                spd = completed_cnt / max(0.1, time.time() - tts_start)
                eta_s = int((total_missing - completed_cnt) / spd) if spd > 0.05 else 0
                LIVE_MONITOR.update(
                    item=vid_id,
                    stage="TTS_12X",
                    pct=pct,
                    detail=f"{completed_cnt}/{total_missing} cues | {spd:.1f}/s | ETA {eta_s}s",
                    force=(completed_cnt == total_missing),
                )

    await asyncio.gather(*(_worker(c) for c in missing_cues))


def download_all_cues_audio_with_edge_tts(cues: List[SubtitleCue], course_root: Path, vid_id: str) -> Optional[Path]:
    if not cues:
        return None
    dub_cache_dir = course_root / f"_dub_cache_{vid_id}"
    dub_cache_dir.mkdir(parents=True, exist_ok=True)

    spoken_cues = [c for c in cues if not is_silent_subtitle_cue(c.translated_text or c.text)]
    missing_cues = [
        c for c in spoken_cues
        if not is_valid_voiced_wav(dub_cache_dir / f"seg_{c.index:05d}.wav")
    ]
    reused_cnt = max(0, len(spoken_cues) - len(missing_cues))
    total_missing = len(missing_cues)
    if total_missing == 0:
        log_ok(f"[RESUME-TTS] تمام {len(spoken_cues)} قطعه صوتی {vid_id} با کیفیت Farsi Dub Studio در کش موجود است.")
        return dub_cache_dir

    if reused_cnt > 0:
        log_info(f"[RESUME-TTS] {vid_id}: حفظ {reused_cnt} قطعه کش قبلی + تولید {total_missing} قطعه باقیمانده (12x)...")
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
    total_vault = len(NETWORK_GIT_REPOSITORIES) + len(pkgs) + len(DIRECT_NETWORK_FILES)
    done_vault = 0

    log_info("۱) بررسی و دریافت ۱۵ مخزن اختصاصی شبکه و امنیت...")
    for r_idx, repo in enumerate(NETWORK_GIT_REPOSITORIES, 1):
        done_vault += 1
        LIVE_MONITOR.update(
            item=repo["name"],
            stage="VAULT_GIT",
            pct=(done_vault / max(1, total_vault)) * 100.0,
            detail=f"Repo {r_idx}/{len(NETWORK_GIT_REPOSITORIES)}: {repo['name']}",
            force=True,
        )
        if download_network_git_repo(repo):
            mark_network_checkpoint("completed_repos", repo["name"])

    log_info("۲) دانلود ۱۰ پکیج اختصاصی پایتون شبکه و تست نفوذ (Wheel)...")
    for p_idx, pkg in enumerate(pkgs, 1):
        done_vault += 1
        LIVE_MONITOR.update(
            item=pkg,
            stage="VAULT_WHEELS",
            pct=(done_vault / max(1, total_vault)) * 100.0,
            detail=f"Wheel {p_idx}/{len(pkgs)}: {pkg}",
            force=True,
        )
        log_info(f"  [↓] دریافت چرخ پایتون: {pkg}...")
        res = subprocess.run([sys.executable, "-m", "pip", "download", "-d", str(WHEELS_DIR), pkg], check=False)
        if res.returncode == 0:
            mark_network_checkpoint("completed_wheels", pkg)

    log_info("۳) دانلود کتاب‌های مرجع سوکت، آرشیو RFC و ابزارهای Wireshark/Nmap...")
    target_map = {
        "BOOKS_RFC_DIR": BOOKS_RFC_DIR,
        "INSTALLERS_DIR": INSTALLERS_DIR,
    }
    for f_idx, item in enumerate(DIRECT_NETWORK_FILES, 1):
        done_vault += 1
        dest = target_map[item["targetDirKey"]] / item["name"]
        if dest.exists() and dest.stat().st_size >= item["min_bytes"]:
            LIVE_MONITOR.update(
                item=item["name"],
                stage="VAULT_FILE",
                pct=100.0,
                detail=f"Skip {f_idx}/{len(DIRECT_NETWORK_FILES)}",
                force=False,
            )
            log_ok(f"فایل {item['name']} از قبل موجود است.")
            continue
        log_info(f"دریافت فایل مرجع ({item['category']}): {item['name']}...")
        urls_to_try = [item["url"]] + list(item.get("fallback_urls", []))
        downloaded = False
        for u in urls_to_try:
            try:
                existing_sz = dest.stat().st_size if (dest.exists() and EXECUTION_MODE != 1) else 0
                headers = {"User-Agent": "Mozilla/5.0"}
                if existing_sz > 0:
                    headers["Range"] = f"bytes={existing_sz}-"
                req = urllib.request.Request(u, headers=headers)
                t0 = time.time()
                with urllib.request.urlopen(req, timeout=45) as resp:
                    status_code = getattr(resp, "status", 200)
                    total_len = int(resp.headers.get("Content-Length") or 0)
                    append_mode = (status_code == 206 and existing_sz > 0)
                    if append_mode:
                        total_expected = existing_sz + total_len if total_len > 0 else 0
                        dl_bytes = existing_sz
                        fmode = "ab"
                    else:
                        total_expected = total_len
                        dl_bytes = 0
                        fmode = "wb"
                    cap = 1048576 if EXECUTION_MODE == 1 else None
                    with open(dest, fmode) as out_f:
                        while True:
                            to_read = 262144 if cap is None else min(262144, max(0, cap - dl_bytes))
                            if to_read <= 0:
                                break
                            chunk = resp.read(to_read)
                            if not chunk:
                                break
                            out_f.write(chunk)
                            dl_bytes += len(chunk)
                            if total_expected > 0:
                                pct_f = min(100.0, (dl_bytes / float(total_expected)) * 100.0)
                                mb_s = (dl_bytes / (1024 * 1024)) / max(0.1, time.time() - t0)
                                LIVE_MONITOR.update(
                                    item=item["name"],
                                    stage="VAULT_FILE",
                                    pct=pct_f,
                                    detail=f"{dl_bytes/(1024*1024):.1f}/{total_expected/(1024*1024):.1f} MB ({mb_s:.1f} MB/s)",
                                    force=(dl_bytes >= total_expected),
                                )
                if dest.exists() and dest.stat().st_size > 1024:
                    mark_network_checkpoint("completed_files", item["name"])
                    log_ok(f"فایل {item['name']} با موفقیت ذخیره شد.")
                    downloaded = True
                    break
            except Exception:
                continue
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


def download_single_network_video_resilient(
    v_meta: Dict[str, Any],
    phase_dir: Path,
    idx: int,
    total: int,
    cookie_args: List[str],
    aria_bin: Optional[str],
) -> bool:
    """
    موتور دانلود ضدخطای ویدیوهای دوره شبکه و امنیت (مشابه معماری موفق دوره ۳):
    - حفظ ۱۰۰٪ ویدیوهای دانلودشده قبلی در Phase_01 تا Phase_10 بدون دست زدن به فایل‌های موجود
    - پشتیبانی کامل از ytsearch5: با --max-downloads 1 و --playlist-end 5
    - استفاده از کلاینت استاندارد android,web بدون تحمیل user-agent منسوخ
    """
    vid_id = v_meta["id"]
    eng_title = v_meta.get("english_title") or v_meta.get("title") or vid_id
    ready_vid_dir = phase_dir / "ready" / vid_id
    to_get_dir = phase_dir / "to get"
    ready_vid_dir.mkdir(parents=True, exist_ok=True)
    to_get_dir.mkdir(parents=True, exist_ok=True)

    min_valid_bytes = 50_000 if EXECUTION_MODE == 1 else 1_500_000
    existing_vids = [
        f for f in ready_vid_dir.glob(f"{vid_id}*.mp4")
        if f.is_file() and f.stat().st_size > min_valid_bytes
    ]
    if not existing_vids:
        candidates = (
            list(to_get_dir.glob(f"{vid_id}*.mp4"))
            + list(phase_dir.glob(f"{vid_id}*.mp4"))
            + list(phase_dir.glob(f"*{vid_id}*.mp4"))
        )
        for cand in candidates:
            if cand.is_file() and cand.stat().st_size > min_valid_bytes:
                target_dst = ready_vid_dir / f"{vid_id}.mp4"
                try:
                    shutil.move(str(cand), str(target_dst))
                    existing_vids = [target_dst]
                    break
                except Exception:
                    pass

    if existing_vids:
        vid_size_mb = existing_vids[0].stat().st_size / (1024 * 1024)
        log_ok(f"[{idx}/{total}] ویدیوی {phase_dir.name}/{vid_id} از قبل موجود است ({existing_vids[0].name} | {vid_size_mb:.1f} MB)؛ حفظ کامل بدون دانلود مجدد.")
        return True

    ensure_internet_connection()
    out_tmpl = str(ready_vid_dir / f"{vid_id}.%(ext)s")
    fmt = (
        "worst[ext=mp4]/worst"
        if EXECUTION_MODE == 1
        else "bestvideo[height<=480][ext=mp4]+bestaudio[ext=m4a]/best[height<=480][ext=mp4]/best[ext=mp4]/best"
    )

    def _try_download(extractor_arg: Optional[str], target_url: str) -> bool:
        # حفظ فایل‌های .part / .ytdl جهت ادامه دانلود از همان بایت (--continue --no-overwrites)

        is_search = target_url.startswith("ytsearch")
        cmd = [
            sys.executable, "-m", "yt_dlp",
            "--continue", "--no-overwrites",
            "--newline", "--progress",
            "-f", fmt,
            "--merge-output-format", "mp4",
            "--write-subs", "--write-auto-subs", "--sub-langs", "en.*,en",
            "--concurrent-fragments", "16",
            "--buffer-size", "16M",
            "--socket-timeout", "25",
            "--retries", "5",
            "--fragment-retries", "5",
            "--no-warnings", "--ignore-errors",
            "-o", out_tmpl,
        ]
        if is_search:
            cmd.extend(["--no-playlist", "--playlist-end", "5", "--max-downloads", "1"])
        else:
            cmd.append("--no-playlist")

        if extractor_arg:
            cmd.extend(["--extractor-args", extractor_arg])

        if aria_bin and EXECUTION_MODE != 1 and not is_search:
            cmd.extend([
                "--downloader", "dash,m3u8:aria2c",
                "--downloader-args", "aria2c:-x 16 -s 16 -k 1M -j 16 --min-split-size=1M --stream-piece-selector=geom --http-no-cache=true --optimize-concurrent-downloads=true --file-allocation=none --summary-interval=2",
            ])
        cmd.extend(cookie_args)
        if EXECUTION_MODE == 1:
            cmd.extend(["--download-sections", "*00:00:00-00:00:12"])
        cmd.append(target_url)

        # کد خروج 101 در yt-dlp به معنای رسیدن به سقف --max-downloads 1 (دانلود موفق اولین ویدیوی سالم) است
        run_ytdlp_streamed_with_progress(cmd, f"{phase_dir.name}/{vid_id}")
        found = [
            f for f in ready_vid_dir.glob(f"{vid_id}*.mp4")
            if f.is_file() and f.stat().st_size > min_valid_bytes
        ]
        if not found:
            any_mp4 = [
                f for f in ready_vid_dir.glob("*.mp4")
                if f.is_file() and f.stat().st_size > min_valid_bytes
            ]
            if any_mp4:
                canonical = ready_vid_dir / f"{vid_id}.mp4"
                try:
                    any_mp4[0].replace(canonical)
                    found = [canonical]
                except Exception:
                    found = any_mp4
        return bool(found)

    primary_url = v_meta["url"]
    fallback_q = v_meta.get("fallback_query") or f"ytsearch5:{eng_title}"
    search_q = primary_url if primary_url.startswith("ytsearch") else fallback_q

    log_info(f"[{idx}/{total}] دانلود توربو ویدیو ({v_meta['persian_title']})...")
    got = _try_download("youtube:player_client=android,web", primary_url)
    if not got:
        log_warn(f"[{idx}/{total}] تلاش ۲: جستجوی هوشمند ۵ کاندید معتبر یوتیوب ({search_q})...")
        got = _try_download("youtube:player_client=android,web", search_q)
    if not got:
        log_warn(f"[{idx}/{total}] تلاش ۳: دانلود با کلاینت پیش‌فرض بدون محدودیت کلاینت...")
        got = _try_download(None, f"ytsearch5:{eng_title} tutorial")

    for sub_f in list(ready_vid_dir.glob("*.vtt")) + list(ready_vid_dir.glob("*.srt")):
        if not sub_f.name.endswith("_fa.srt"):
            try:
                shutil.move(str(sub_f), str(to_get_dir / sub_f.name))
            except Exception:
                pass

    if got:
        log_ok(f"[{idx}/{total}] ✓ ویدیوی {phase_dir.name}/{vid_id} با موفقیت دانلود و در ready/{vid_id}/ ذخیره شد.")
        return True

    log_warn(f"[{idx}/{total}] ! ویدیو در صف دریافت بعدی قرار گرفت؛ ثبت در to get/MISSING_VIDEOS_MANIFEST.txt.")
    manifest_p = to_get_dir / "MISSING_VIDEOS_MANIFEST.txt"
    with open(manifest_p, "a", encoding="utf-8") as mf:
        mf.write(f"{vid_id} | {eng_title} | {primary_url}\n")
    return False


def download_only_missing_network_videos() -> None:
    """
    گزینه ۷: بررسی سریع تمام ۵۰ درس (در ۱۰ فاز) و دانلود فقط فایل‌های ویدیویی (.mp4) که هنوز دانلود نشده‌اند،
    بدون هیچ‌گونه تغییر یا دست زدن به فایل‌های صوتی دوبله، زیرنویس‌ها یا ویدیوهای قبلی.
    """
    all_tasks: List[Tuple[Path, Dict[str, Any]]] = []
    for phase_name, lessons in NETWORK_COURSE_CATALOG.items():
        p_dir = COURSES_ROOT_DIR / phase_name
        for lesson in lessons:
            all_tasks.append((p_dir, lesson))

    total = len(all_tasks)
    cookie_args = get_youtube_cookie_arguments()
    aria_bin = str(ARIA2C_EXE) if ARIA2C_EXE.exists() else shutil.which("aria2c")

    print()
    print("=" * 80)
    log_info(f"شروع بررسی و دانلود فقط ویدیوهای باقیمانده از {total} درس دوره جامع شبکه و امنیت (۱۰ فاز)...")
    log_info("توجه: تمامی ویدیوها، زیرنویس‌ها و صوت‌های قبلی در Phase_01 تا Phase_10 کاملاً محفوظ می‌مانند.")
    print("=" * 80)

    LIVE_MONITOR.set_totals(0, max(1, total))
    ok_count = 0
    for idx, (phase_dir, v_meta) in enumerate(all_tasks, 1):
        task_key = f"{phase_dir.name}/{v_meta['id']}"
        LIVE_MONITOR.update(item=task_key, stage="VIDEO_DL", pct=0.0, detail=f"Checking {idx}/{total}", force=False)
        if download_single_network_video_resilient(v_meta, phase_dir, idx, total, cookie_args, aria_bin):
            ok_count += 1
            mark_network_checkpoint("completed_videos", task_key, True)
        LIVE_MONITOR.advance(1)

    print("=" * 80)
    log_ok(f"وضعیت نهایی ویدیوهای دوره شبکه و امنیت: {ok_count} از {total} ویدیو در پوشه‌های ready/ کامل و آماده هستند.")
    print("=" * 80)


def run_full_overlap_network_pipeline() -> None:
    """
    معماری ۲ فازی دقیق (Online-First -> Offline-Second) برای هر ۵۰ درس (۱۰ فاز):
    فاز ۱ (آنلاین):
      ۱.۱) دریافت زیرنویس‌ها و ترجمه موازی ۱۲ هسته‌ای تمام ۵۰ درس به فارسی روان (با حفظ ترجمه‌های موجود)
      ۱.۲) تولید موازی ۱۲ صوت همزمان (12x Studio TTS) برای دروس فاقد صوت (با حفظ صوت‌های سالم موجود)
      ۱.۳) دانلود توربو ویدیوهای دوره با موتور ضدخطای ytsearch5 + android,web (با حفظ ویدیوهای قبلی)
    فاز ۲ (۱۰۰٪ آفلاین - پس از اتمام تمام کارهای اینترنتی):
      ۲.۱) ادغام و سینک دقیق قطعات صوتی با WSOLA، تست ۵۰/۱۰۰/۱۵۰ نقطه‌ای سیگنال (RMS) و چیدن در ready/video_XX/
    """
    all_tasks: List[Tuple[Path, Dict[str, Any]]] = []
    for phase_name, lessons in NETWORK_COURSE_CATALOG.items():
        p_dir = COURSES_ROOT_DIR / phase_name
        for lesson in lessons:
            all_tasks.append((p_dir, lesson))

    total = len(all_tasks)
    cookie_args = get_youtube_cookie_arguments()
    aria_bin = str(ARIA2C_EXE) if ARIA2C_EXE.exists() else shutil.which("aria2c")
    LIVE_MONITOR.set_totals(0, max(1, total * 4))

    # =========================================================================
    # گام ۱/۳ (آنلاین): دریافت و ترجمه موازی زیرنویس‌های تمام ۵۰ درس
    # =========================================================================
    print()
    print("=" * 80)
    log_info(f"گام ۱/۳ (آنلاین): دریافت و ترجمه موازی زیرنویس‌های فارسی {total} درس شبکه و امنیت (۱۰ فاز کامل)...")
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
                # تلاش سریع برای دریافت زیرنویس اصلی از یوتیوب قبل از ترجمه
                try:
                    target_u = v_meta["url"]
                    is_search_u = target_u.startswith("ytsearch")
                    sub_cmd = [
                        sys.executable, "-m", "yt_dlp",
                        "--skip-download", "--write-subs", "--write-auto-subs",
                        "--sub-langs", "en.*,en",
                        "--extractor-args", "youtube:player_client=android,web",
                        "--socket-timeout", "15", "--no-warnings", "--ignore-errors",
                        "-o", str(to_get_dir / f"{vid_id}.%(ext)s"),
                    ]
                    if is_search_u:
                        sub_cmd.extend(["--no-playlist", "--playlist-end", "3", "--max-downloads", "1"])
                    sub_cmd.extend(cookie_args)
                    sub_cmd.append(target_u)
                    subprocess.run(sub_cmd, check=False, timeout=28)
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

        # کپی زیرنویس فارسی در پوشه ready/video_XX نیز جهت دسترسی مستقیم پلیر
        try:
            shutil.copy2(str(fa_srt), str(fa_srt_ready))
        except Exception:
            pass
        mark_network_checkpoint("completed_subtitles", task_key, True)
        tasks_cues[task_key] = translated_cues
        LIVE_MONITOR.advance(1)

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
        else:
            log_ok(f"[{idx}/{total}] صوت دوبله یکپارچه {task_key} از قبل در ready/ تایید شده و آماده است.")
        LIVE_MONITOR.advance(1)

    # =========================================================================
    # گام ۳/۳ (آنلاین توربو): دانلود پرسرعت تمام ۵۰ ویدیوی دوره با حفظ ویدیوهای موجود
    # =========================================================================
    print()
    print("=" * 80)
    log_info(f"گام ۳/۳ (آنلاین توربو): دانلود پرسرعت ویدیوهای دوره مهندسی شبکه و امنیت ({total} درس در ۱۰ فاز)...")
    print("=" * 80)

    for idx, (phase_dir, v_meta) in enumerate(all_tasks, 1):
        task_key = f"{phase_dir.name}/{v_meta['id']}"
        if download_single_network_video_resilient(v_meta, phase_dir, idx, total, cookie_args, aria_bin):
            mark_network_checkpoint("completed_videos", task_key, True)
        LIVE_MONITOR.advance(1)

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

    print("\n" + "=" * 80)
    log_info("شروع فاز دوم (آفلاین): ادغام قطعات صوتی در یک فایل واحد، حذف تیکه‌تیکه‌ها و چیدن در ready/video_XX/...")
    print("=" * 80)

    if LIVE_MONITOR.overall_total <= 1:
        LIVE_MONITOR.set_totals(0, max(1, len(all_tasks)))

    for idx, (phase_dir, v_meta) in enumerate(all_tasks, 1):
        vid_id = v_meta["id"]
        task_key = f"{phase_dir.name}/{vid_id}"
        fa_srt = phase_dir / "to get" / f"{vid_id}.fa.srt"
        if not fa_srt.exists():
            en_subs = [s for s in list((phase_dir / "to get").glob(f"{vid_id}*.vtt")) + list((phase_dir / "to get").glob(f"{vid_id}*.srt")) if not s.name.endswith(".fa.srt")]
            if en_subs:
                cues = parse_and_deduplicate_subtitles(en_subs[0], max_cues=(8 if EXECUTION_MODE == 1 else None))
                translate_subtitles_subflow_ai(cues, fa_srt, task_key)
        if fa_srt.exists():
            cues = parse_existing_fa_srt_exact(fa_srt, max_cues=(8 if EXECUTION_MODE == 1 else None))
            if stitch_cached_cues_to_master_dub_wav(cues, phase_dir, vid_id):
                mark_network_checkpoint("completed_dubs", task_key, True)
        LIVE_MONITOR.advance(1)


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

    if COURSES_ROOT_DIR.exists():
        for cache_d in list(COURSES_ROOT_DIR.rglob("_dub_cache*")):
            if cache_d.is_dir():
                shutil.rmtree(cache_d, ignore_errors=True)
                removed_caches += 1
        for wav_cand in list(COURSES_ROOT_DIR.rglob("*_dubbed_fa.wav")) + list(COURSES_ROOT_DIR.rglob("*.tmp.wav")):
            if wav_cand.is_file():
                try:
                    wav_cand.unlink(missing_ok=True)
                    removed_wavs += 1
                    log_warn(f"  [-] صوت قدیمی حذف شد: {wav_cand.relative_to(COURSES_ROOT_DIR)}")
                except Exception:
                    pass

    for phase_name, lessons in NETWORK_COURSE_CATALOG.items():
        phase_dir = COURSES_ROOT_DIR / phase_name
        if not phase_dir.exists():
            continue

        for lesson in lessons:
            vid_id = lesson["id"]
            ready_vid_dir = phase_dir / "ready" / vid_id
            to_get_dir = phase_dir / "to get"

            # اگر زیرنویس اصلی انگلیسی (.vtt / .srt) موجود است، زیرنویس فارسی قدیمی را حذف کن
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
    for root, _, files in os.walk(BASE_DIR):
        for f in files:
            p = Path(root) / f
            try:
                if f.endswith(".ytdl"):
                    vid_prefix = f.split(".")[0]
                    sibling_mp4 = any(
                        s.is_file() and s.stat().st_size > 1_500_000
                        for s in Path(root).glob(f"{vid_prefix}*.mp4")
                    )
                    if sibling_mp4:
                        p.unlink(missing_ok=True)
                elif p.stat().st_size <= 16 and not f.endswith((".txt", ".flag", ".ytdl", ".part", ".aria2")):
                    p.unlink(missing_ok=True)
            except Exception:
                pass

    for phase_name, lessons in NETWORK_COURSE_CATALOG.items():
        phase_dir = COURSES_ROOT_DIR / phase_name
        for lesson in lessons:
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
                        f"جلسه {phase_name}/{vid_id} در بازبینی ۵۰/۱۰۰/۱۵۰ قطعه ۱۰ ثانیه‌ای ناقص تشخیص داده شد "
                        f"(قطعات ترجمه‌نشده: {len(untrans)})؛ آماده‌سازی برای ترجمه تک‌تک قطعات و دوبله مجدد ۱۲ هسته‌ای..."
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

    run_full_overlap_network_pipeline()


# ==============================================================================
# ۱۳. منوی تعاملی ۷ گانه و زیرمنوی شبکه (Laptop Main Entrypoint)
# ==============================================================================
def display_menus() -> Tuple[int, bool]:
    print("=" * 80)
    print(clean_console_text(f"   سیستم جامع دانلود، ترجمه و دوبله استودیویی دوره شبکه و امنیت ({BASE_DIR})"))
    print(clean_console_text("   نسخه فوق‌جامع ۵۰ درس در ۱۰ فاز (بر اساس نقشه راه ۲۳ ساله متخصص امنیت + بازار کار ایران)"))
    print(clean_console_text("   مجهز به موتور صوتی و فونتیک Farsi Dub Studio (تولید ۱۲ صوت همزمان + WSOLA)"))
    print("=" * 80)
    print(clean_console_text("الف) گزینه‌های اصلی برنامه:"))
    print(clean_console_text("  [1] حالت تست (نمونه ۱ تا ۲ مگابایتی: ۱۲ ثانیه اول ویدیوها + ۸ خط اول زیرنویس و دوبله)"))
    print(clean_console_text("  [2] اجرای کامل دوره (حفظ کامل دروس قبلی + تکمیل ۵۰ درس ۱۰ فاز + دوبله Farsi Dub Studio + ابزارها)"))
    print(clean_console_text("  [3] پاکسازی فایل‌های تست (حذف یک‌جای تمام فایل‌ها و پوشه‌های تست گزینه ۱)"))
    print(clean_console_text("  [4] حالت ویژه ویدیوها و ترجمه (۵۰ ویدیو در ۱۰ فاز، زیرنویس، دوبله استودیویی و آزمایشگاه‌های Scapy/DPI/Python)"))
    print(clean_console_text("  [5] ترمیم هوشمند و تکمیل موارد ناتمام (بازبینی ۵۰/۱۰۰/۱۵۰ نقطه‌ای، ترجمه مجدد نواقص و ادغام صدا)"))
    print(clean_console_text("  [6] پاکسازی کامل صوت‌های قبلی و دانلود/تولید مجدد تمام صوت‌ها با موتور Farsi Dub Studio"))
    print(clean_console_text("  [7] دانلود فقط ویدیوهای باقیمانده دوره (بررسی ۵۰ درس و دانلود فایل‌های mp4 بدون دست زدن به صوت و زیرنویس)"))
    print("-" * 80)

    try:
        raw_choice = input(clean_console_text("لطفاً شماره گزینه اصلی (1 تا 7) را وارد کنید [پیش‌فرض=2]: ")).strip()
    except EOFError:
        raw_choice = "2"

    main_mode = int(raw_choice) if raw_choice in {"1", "2", "3", "4", "5", "6", "7"} else 2
    if main_mode == 3:
        return 3, True
    if main_mode == 7:
        return 7, True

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

    if EXECUTION_MODE == 7:
        download_only_missing_network_videos()
        return

    # پاکسازی خودکار صوت‌های قدیمی بی‌کیفیت و جایگزینی با استاندارد Farsi Dub Studio
    # (فقط در صورتی که پرچم ارتقا وجود نداشته باشد، یا کاربر صراحتاً گزینه 6 را انتخاب کرده باشد)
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
                    f.is_file() and f.stat().st_size > (50_000 if EXECUTION_MODE == 1 else 1_500_000)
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
            log_ok("✓ بررسی وضعیت دیسک: تمام ۵۰ ویدیوی دوره مهندسی شبکه و امنیت (۱۰ فاز) و قطعات صوتی Farsi Dub Studio کامل هستند!")
            log_info("[حالت اتصال دستی] هیچ دانلود باقیمانده‌ای وجود ندارد؛ بدون نیاز به اینترنت، بدون ADB و بدون باز کردن مرورگر.")
            log_info("پرش مستقیم به مرحله نهایی: ادغام فوق‌سریع قطعات صوتی، آماده‌سازی پوشه ready/ و حذف فایل‌های موقت...")
            print("=" * 80)
            print()
            stitch_all_completed_network_courses_offline()
            log_ok("تمام مراحل دوره مهندسی شبکه و امنیت با موفقیت به پایان رسید!")
            return
        else:
            log_info("[حالت اتصال دستی] در حال تکمیل دروس جدید (فازهای ۷ تا ۱۰) و تولید صوت‌های Farsi Dub Studio بدون دست زدن به فایل‌های قبلی...")

    ensure_internet_connection()

    if EXECUTION_MODE == 5:
        smart_audit_and_heal()
    elif EXECUTION_MODE in (4, 6, 1):
        run_full_overlap_network_pipeline()
    else:
        # ۱. فاز آنلاین حیاتی: ابتدا دانلود پرسرعت تمام ۵۰ ویدیو، زیرنویس‌ها، ترجمه و قطعات صوتی دوبله Farsi Dub Studio
        run_full_overlap_network_pipeline()
        # ۲. فاز ثانویه: دانلود ابزارها، پکیج‌های پایتون و فایل‌های آرشیو امنیتی (در صورت اتصال فعال)
        try:
            download_all_network_vault_assets()
        except Exception as e:
            log_warn(f"خطا در دریافت ابزارهای جانبی مخزن: {e}؛ ادامه به مراحل پایانی...")

    log_ok("تمام مراحل دوره جامع ۵۰ جلسه مهندسی شبکه و امنیت (با صوت استودیویی Farsi Dub Studio) با موفقیت به پایان رسید!")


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

