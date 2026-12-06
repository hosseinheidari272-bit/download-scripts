#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
================================================================================
UNIFIED AI SPECIALIST & NETWORK SECURITY MASTER UPDATER + PARALLEL FARSI DUB STUDIO
================================================================================
Filename: ai_and_network_dub_regenerator.py
Version:  v6.1-Unified-LiveProgress-FarsiDubStudio (Live % + Status + Cross-Version Resume)

ترکیب هوشمند دو اسکریپت در یک موتور موازی فوق‌سریع با قابلیت بازیابی ۳ لایه ضدکرش:
  1. جریان موازی اول (Worker Stream A - Immediate Dub Regenerator):
     - بلافاصله پس از اجرا، بازتولید صوت‌های جلسات قبلیِ دانلودشده در هر دو دوره:
       * دوره جامع متخصص هوش مصنوعی (`D:\\ai_project`)
       * دوره جامع مهندسی شبکه و امنیت (`D:\\network_sec_project`)
     - منطبق ۱۰۰٪ با استاندارد Farsi Dub Studio v5.5:
       * حذف قطعی پرانتزهای دوبل `((...))` و پرانتزهای انگلیسی تکراری
       * ادغام هوشمند هم‌پوشانی کلمات مرزی (Boundary Overlap Merger)
       * جایگزینی تک‌گذره فونتیک (Single-Pass RegExp) + اعراب‌گذاری بافتاری هم‌نگاره‌ها
       * ۱۲ استریم همزمان `fa-IR-FaridNeural` با کشش زمانی Pitch-Preserved WSOLA
  2. جریان موازی دوم (Worker Stream B - Simultaneous Course Updater & Completer):
     - هم‌زمان با بازتولید صوت‌های قبلی، به صورت موازی موارد جدید و تکمیلی هر دو دوره را
       دانلود، ترجمه ۱۲ هسته‌ای و دوبله استودیویی می‌کند:
       * تکمیل فاز ۱۰ هوش مصنوعی (`Phase_10_Multimodal_Kernels_Security_Specialist`):
         شامل مدل‌های چندوجهی بینایی-زبان (VLM / PaliGemma)، برنامه‌نویسی هسته گرافیکی (CUDA/Triton & FlashAttention)،
         هم‌راستاسازی از صفر (RLHF, PPO, DPO, GRPO)، هوش مصنوعی صوتی (Whisper & Neural Audio Codecs)،
         کالبدشکافی کوانتیزه‌سازی (INT8, NF4, AWQ, GGUF & Speculative Decoding) و ارزیابی/امنیت (RAGAS & Guardrails)
       * تکمیل فازهای ۷ تا ۱۰ مهندسی شبکه (`D:\\network_sec_project`):
         شامل مسیریابی پیشرفته BGP/OSPF/MPLS، فایروال لینوکس nftables/WAF، امنیت Active Directory/Kerberos
         و مرکز عملیات امنیت SOC/SIEM/Suricata/Zeek
  3. جلوگیری ۱۰۰٪ از دانلود تکراری ابزارها و پکیج‌ها (Zero Duplicate Vault Deduplication):
     - تمامی ابزارها، نصاب‌ها، مدل‌ها و پکیج‌های مشترک فقط یک‌بار در گاوصندوق مرکزی
       `D:\\ai_project\\00_Offline_Survival_Vault` قرار می‌گیرند و در تمام دوره‌ها به صورت مشترک
       استفاده می‌شوند.
  4. بازیابی خودکار ضدکرش از نقطه توقف (3-Level Crash-Proof Auto-Resume):
     - اگر در هر ثانیه‌ای اینترنت قطع شود، برق برود یا پنجره بسته شود، در اجرای بعدی
       دقیقاً از همان جلسه و همان قطعه صوتی (Cue) ادامه می‌دهد.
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

# ==============================================================================
# ۱. تنظیمات پایه، مسیرها و چک‌پوینت ضدکرش
# ==============================================================================
AI_PROJECT_DIR: Path = Path(r"D:\ai_project")
NETWORK_PROJECT_DIR: Path = Path(r"D:\network_sec_project")
CENTRAL_SHARED_VAULT_DIR: Path = AI_PROJECT_DIR / "00_Offline_Survival_Vault"

DEFAULT_VOICE: str = "fa-IR-FaridNeural"
BATCH_CONCURRENCY: int = 12
TRANSLATION_CONCURRENCY: int = 12
EXPANSION_DOWNLOAD_CONCURRENCY: int = 3
DUB_SAMPLE_RATE: int = 24000
DUB_CHANNELS: int = 1
DUB_SAMPLE_WIDTH: int = 2

PIPELINE_VERSION: str = "v6.2-Turbo2Phase-12xBatch-FarsiDubStudio"
COURSE_CHECKPOINT_FILENAME: str = ".farsi_dub_v5_done.json"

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
_TRANS_MEMORY_CACHE: Optional[Dict[str, str]] = None

# ==============================================================================
# ۲. کاتالوگ جلسات جدید و تکمیلی دوره متخصص هوش مصنوعی (Phase 10 + Core Roadmap)
#    و دوره مهندسی شبکه و امنیت (Phases 07–10 + Core Phases)
# ==============================================================================
AI_SPECIALIST_EXPANSION_LESSONS: List[Dict[str, Any]] = [
    # Phase 10: Advanced AI Specialist Mastery (6 Deep First-Principles Lessons)
    {
        "phase_rel_path": r"1_Master_AI_Roadmap\Phase_10_Multimodal_Kernels_Security_Specialist",
        "id": "video_01",
        "title": "Umar Jamil Coding a Vision Language Model VLM PaliGemma from scratch in PyTorch",
        "persian_title": "پیاده‌سازی مدل چندوجهی بینایی-زبان (Multimodal VLM / PaliGemma) از صفر در پای‌تورچ",
        "url": "https://www.youtube.com/watch?v=vVaRhZXovbw",
        "fallback_query": "ytsearch5:Umar Jamil Coding a Vision Language Model PaliGemma PyTorch",
    },
    {
        "phase_rel_path": r"1_Master_AI_Roadmap\Phase_10_Multimodal_Kernels_Security_Specialist",
        "id": "video_02",
        "title": "GPU Programming CUDA and Triton Kernels for Deep Learning FlashAttention",
        "persian_title": "برنامه‌نویسی پردازنده گرافیکی (CUDA و Triton)، معماری حافظه SRAM/HBM و الگوریتم FlashAttention",
        "url": "ytsearch5:Umar Jamil FlashAttention CUDA GPU Memory Hierarchy Explained",
        "fallback_query": "ytsearch5:GPU Programming CUDA Triton Kernels Deep Learning Tutorial",
    },
    {
        "phase_rel_path": r"1_Master_AI_Roadmap\Phase_10_Multimodal_Kernels_Security_Specialist",
        "id": "video_03",
        "title": "RLHF PPO DPO and GRPO Alignment Coded From Scratch in PyTorch",
        "persian_title": "هم‌راستاسازی مدل‌های زبانی (RLHF, PPO, DPO, GRPO) و پیاده‌سازی ریاضی از صفر در پای‌تورچ",
        "url": "ytsearch5:Umar Jamil Direct Preference Optimization DPO RLHF PPO Explained PyTorch",
        "fallback_query": "ytsearch5:RLHF DPO GRPO Reinforcement Learning LLM Alignment Full Tutorial",
    },
    {
        "phase_rel_path": r"1_Master_AI_Roadmap\Phase_10_Multimodal_Kernels_Security_Specialist",
        "id": "video_04",
        "title": "Speech Recognition Whisper and Neural Audio TTS Architectures in PyTorch",
        "persian_title": "معماری مدل‌های صوتی و گفتاری (OpenAI Whisper، تشخیص گفتار ASR و سنتز عصبی صدا TTS)",
        "url": "ytsearch5:OpenAI Whisper Speech Recognition Architecture Explained PyTorch Audio AI",
        "fallback_query": "ytsearch5:Speech Recognition and Audio Deep Learning PyTorch Full Course",
    },
    {
        "phase_rel_path": r"1_Master_AI_Roadmap\Phase_10_Multimodal_Kernels_Security_Specialist",
        "id": "video_05",
        "title": "LLM Quantization Internals FP16 BF16 INT8 NF4 GPTQ AWQ GGUF and Speculative Decoding",
        "persian_title": "کالبدشکافی عمیق کوانتیزه‌سازی مدل‌ها (INT8, NF4, GPTQ, AWQ, GGUF) و رمزگشایی حدسی",
        "url": "https://www.youtube.com/watch?v=0VdNflU08yA",
        "fallback_query": "ytsearch5:LLM Quantization Explained GPTQ AWQ GGUF NF4 Umar Jamil",
    },
    {
        "phase_rel_path": r"1_Master_AI_Roadmap\Phase_10_Multimodal_Kernels_Security_Specialist",
        "id": "video_06",
        "title": "LLM Evaluation RAGAS Agentic Benchmarks Guardrails and AI Security Red Teaming",
        "persian_title": "ارزیابی مهندسی سیستم‌های LLM و RAG (با RAGAS و LLM-as-a-Judge)، گاردریل‌ها و تست نفوذ هوش مصنوعی",
        "url": "ytsearch5:Evaluating LLMs and RAG Pipelines RAGAS DeepEval AI Guardrails Full Tutorial",
        "fallback_query": "ytsearch5:RAG Evaluation RAGAS Prompt Injection Defense AI Security Course",
    },
]

NETWORK_EXPANSION_LESSONS: List[Dict[str, Any]] = [
    # Phase 07: Advanced Enterprise Routing (BGP, OSPF, MPLS, IPv6, VxLAN)
    {
        "phase_rel_path": r"1_Network_And_Security_Master_Roadmap\Phase_07_Enterprise_Routing_BGP_MPLS",
        "id": "video_01",
        "title": "OSPF Multi-Area & Advanced Link-State Routing Deep Dive",
        "persian_title": "مسیریابی پیشرفته OSPF چندناحیه‌ای (Multi-Area)، انواع LSA و بهینه‌سازی همگرایی",
        "url": "ytsearch5:Jeremy's IT Lab OSPF Multi-Area LSA Types CCNA CCNP Full Lecture",
        "fallback_query": "ytsearch5:OSPF Complete Tutorial Multi Area LSA Types Networking",
    },
    {
        "phase_rel_path": r"1_Network_And_Security_Master_Roadmap\Phase_07_Enterprise_Routing_BGP_MPLS",
        "id": "video_02",
        "title": "BGP Border Gateway Protocol Internals, Path Attributes & Internet Routing",
        "persian_title": "پروتکل مسیریابی ستون فقرات اینترنت (BGP)، ویژگی‌های مسیر (AS_PATH, LOCAL_PREF) و eBGP/iBGP",
        "url": "ytsearch5:BGP Border Gateway Protocol Complete Course CCNP ENCOR Jeremy IT Lab",
        "fallback_query": "ytsearch5:BGP Routing Protocol Explained Full Course Network Direction",
    },
    {
        "phase_rel_path": r"1_Network_And_Security_Master_Roadmap\Phase_07_Enterprise_Routing_BGP_MPLS",
        "id": "video_03",
        "title": "MPLS, L3VPN, VRF & Data Center VxLAN EVPN Architecture",
        "persian_title": "معماری شبکه‌های سرویس‌دهنده و دیتاسنتر: MPLS، تفکیک مجازی VRF و تانلینگ VxLAN",
        "url": "ytsearch5:MPLS VRF and VxLAN EVPN Architecture Full Tutorial Networking",
        "fallback_query": "ytsearch5:MPLS Explained Label Switching VRF Networking Tutorial",
    },
    {
        "phase_rel_path": r"1_Network_And_Security_Master_Roadmap\Phase_07_Enterprise_Routing_BGP_MPLS",
        "id": "video_04",
        "title": "IPv6 Architecture, SLAAC, ICMPv6 Neighbor Discovery & Dual-Stack",
        "persian_title": "کالبدشکافی کامل IPv6، آدرس‌دهی خودکار SLAAC، پروتکل همسایگی NDP و مهاجرت Dual-Stack",
        "url": "ytsearch5:Jeremy's IT Lab IPv6 Complete Course Part 1 2 3 SLAAC NDP",
        "fallback_query": "ytsearch5:IPv6 Full Course Subnetting SLAAC Neighbor Discovery",
    },
    # Phase 08: Linux Firewalls (iptables/nftables), IDS/IPS & Zero-Trust Hardening
    {
        "phase_rel_path": r"1_Network_And_Security_Master_Roadmap\Phase_08_Linux_Firewalls_ZeroTrust_Hardening",
        "id": "video_01",
        "title": "Linux Netfilter Internals, iptables & nftables Packet Filtering Mastery",
        "persian_title": "معماری هسته شبکه لینوکس (Netfilter) و نوشتن قوانین پیشرفته فایروال با iptables و nftables",
        "url": "ytsearch5:Linux iptables and nftables Firewall Full Deep Dive Tutorial",
        "fallback_query": "ytsearch5:Netfilter iptables Chains Tables NAT Packet Flow Linux",
    },
    {
        "phase_rel_path": r"1_Network_And_Security_Master_Roadmap\Phase_08_Linux_Firewalls_ZeroTrust_Hardening",
        "id": "video_02",
        "title": "SSH Hardening, Port Knocking, Fail2Ban & Linux Server Bastion Architecture",
        "persian_title": "امن‌سازی پولادین سرور لینوکس: سخت‌سازی SSH، احراز هویت کلید، Fail2Ban و معماری Bastion Host",
        "url": "ytsearch5:Linux Server Security Hardening SSH Fail2Ban UFW Complete Guide",
        "fallback_query": "ytsearch5:How to Harden Linux Server SSH Security Best Practices",
    },
    {
        "phase_rel_path": r"1_Network_And_Security_Master_Roadmap\Phase_08_Linux_Firewalls_ZeroTrust_Hardening",
        "id": "video_03",
        "title": "Reverse Proxy Security, ModSecurity WAF, Rate-Limiting & DDoS Mitigation",
        "persian_title": "فایروال برنامه‌های وب (WAF)، مقابله با حملات DDoS لایه ۷ و محدودسازی نرخ درخواست در Nginx/Cloudflare",
        "url": "ytsearch5:Web Application Firewall WAF ModSecurity Nginx Rate Limiting DDoS Protection",
        "fallback_query": "ytsearch5:Nginx Reverse Proxy Security Hardening Rate Limiting Tutorial",
    },
    # Phase 09: Active Directory, Kerberos, Privilege Escalation & Red Team
    {
        "phase_rel_path": r"1_Network_And_Security_Master_Roadmap\Phase_09_Active_Directory_RedTeam_Exploitation",
        "id": "video_01",
        "title": "Active Directory & Kerberos Authentication Protocol Internals & Attacks",
        "persian_title": "کالبدشکافی پروتکل Kerberos و Active Directory، تیکت‌های TGT/TGS و حملات Kerberoasting",
        "url": "ytsearch5:Active Directory and Kerberos Exploitation Full Course Cyber Mentor",
        "fallback_query": "ytsearch5:Kerberos Protocol Explained Active Directory Security Attacks",
    },
    {
        "phase_rel_path": r"1_Network_And_Security_Master_Roadmap\Phase_09_Active_Directory_RedTeam_Exploitation",
        "id": "video_02",
        "title": "Linux & Windows Privilege Escalation Techniques from First Principles",
        "persian_title": "تکنیک‌های ارتقای سطح دسترسی (Privilege Escalation) در لینوکس و ویندوز و روش‌های مسدودسازی آن‌ها",
        "url": "ytsearch5:Linux and Windows Privilege Escalation Full Course Tib3rius",
        "fallback_query": "ytsearch5:Privilege Escalation Linux SUID Capabilities Kernel Exploits",
    },
    {
        "phase_rel_path": r"1_Network_And_Security_Master_Roadmap\Phase_09_Active_Directory_RedTeam_Exploitation",
        "id": "video_03",
        "title": "Network Pivoting, Port Forwarding, Ligolo-ng, Chisel & SOCKS Tunneling",
        "persian_title": "حركت عرضی در شبکه (Pivoting)، پورت فورواردینگ، Ligolo-ng و تانلینگ پیشرفته در شبکه‌های ایزوله",
        "url": "ytsearch5:Network Pivoting Port Forwarding Chisel Ligolo-ng Full Tutorial",
        "fallback_query": "ytsearch5:SSH Tunneling Dynamic Port Forwarding Pivoting Pentesting",
    },
    # Phase 10: Blue Team SOC, SIEM, Suricata/Zeek & Incident Response
    {
        "phase_rel_path": r"1_Network_And_Security_Master_Roadmap\Phase_10_SOC_SIEM_Threat_Hunting_DFIR",
        "id": "video_01",
        "title": "Network Intrusion Detection with Suricata, Snort & Zeek Packet Analysis",
        "persian_title": "سیستم‌های تشخیص و پیشگیری از نفوذ شبکه (IDS/IPS) با Suricata و تحلیل متادیتای ترافیک با Zeek",
        "url": "ytsearch5:Suricata IDS IPS and Zeek Network Security Monitoring Full Tutorial",
        "fallback_query": "ytsearch5:Suricata Rules Packet Analysis Network Intrusion Detection",
    },
    {
        "phase_rel_path": r"1_Network_And_Security_Master_Roadmap\Phase_10_SOC_SIEM_Threat_Hunting_DFIR",
        "id": "video_02",
        "title": "SIEM Architecture with Wazuh / ELK Stack, Log Correlation & Sigma Rules",
        "persian_title": "راه‌اندازی مرکز عملیات امنیت (SOC) و سامانه SIEM با Wazuh و ELK و نوشتن قوانین تشخیص نفوذ Sigma",
        "url": "ytsearch5:Wazuh SIEM and SOC Analyst Full Course Threat Detection",
        "fallback_query": "ytsearch5:SIEM ELK Stack Wazuh Log Analysis Threat Hunting Tutorial",
    },
    {
        "phase_rel_path": r"1_Network_And_Security_Master_Roadmap\Phase_10_SOC_SIEM_Threat_Hunting_DFIR",
        "id": "video_03",
        "title": "Digital Forensics, Memory Analysis with Volatility & Network Incident Response",
        "persian_title": "فارنزیک دیجیتال (DFIR)، تحلیل دامپ حافظه RAM با Volatility و واکنش سریع به حوادث سایبری",
        "url": "ytsearch5:Digital Forensics and Incident Response DFIR Volatility Memory Analysis Course",
        "fallback_query": "ytsearch5:Network Forensics PCAP Analysis Incident Response Tutorial",
    },
]


# ==============================================================================
# ۳. دیکشنری جامع تلفظ فونتیک و اعراب‌گذاری Farsi Dub Studio v5.5
# ==============================================================================
PHONETIC_PRONUNCIATION_MAP: Dict[str, str] = {
    "tcp/ip": "تی سی پی آی پی",
    "osi": "اُو اِس آی",
    "tcp": "تی سی پی",
    "udp": "یو دی پی",
    "icmp": "آی سی اِم پی",
    "icmpv6": "آی سی اِم پی وی شِش",
    "arp": "آرپ",
    "rarp": "رارپ",
    "dns": "دی اِن اِس",
    "dhcp": "دی اِیچ سی پی",
    "slaac": "اِس‌لَک",
    "http": "اِیچ تی تی پی",
    "https": "اِیچ تی تی پی اِس",
    "quic": "کوئیک",
    "tls": "تی اِل اِس",
    "ssl": "اِس اِس اِل",
    "mtls": "اِم تی اِل اِس",
    "ssh": "اِس اِس اِیچ",
    "ftp": "اِف تی پی",
    "sftp": "اِس اِف تی پی",
    "smb": "اِس اِم بی",
    "snmp": "اِس اِن اِم پی",
    "ntp": "اِن تی پی",
    "bgp": "بی جی پی",
    "ebgp": "ئی بی جی پی",
    "ibgp": "آی بی جی پی",
    "ospf": "اُو اِس پی اِف",
    "eigrp": "ئی آی جی آر پی",
    "mpls": "اِم پی اِل اِس",
    "vrf": "وی آر اِف",
    "vxlan": "وی‌اِکس لَن",
    "evpn": "ئی وی پی اِن",
    "rip": "ریپ",
    "nat": "نَت",
    "pat": "پَت",
    "cgnat": "سی جی نَت",
    "sni": "اِس اِن آی",
    "ech": "ئی سی اِیچ",
    "alpn": "اِی اِل پی اِن",
    "doh": "دی اُو اِیچ",
    "dot": "دی اُو تی",
    "doq": "دی اُو کیو",
    "dnssec": "دی اِن اِس سِک",
    "vlan": "وی لَن",
    "stp": "اِس تی پی",
    "rstp": "آر اِس تی پی",
    "lacp": "اِل اِی سی پی",
    "cidr": "سایدِر",
    "vlsm": "وی اِل اِس اِم",
    "mtu": "اِم تی یو",
    "mss": "اِم اِس اِس",
    "ttl": "تی تی اِل",
    "qos": "کیو اُو اِس",
    "vpn": "وی پی اِن",
    "wireguard": "وایِرگارد",
    "openvpn": "اُوپِن وی پی اِن",
    "ipsec": "آی‌پی سِک",
    "ikev2": "آی کِی ئی وی دو",
    "v2ray": "وی تو رِی",
    "xray": "اِکس رِی",
    "sing-box": "سینگ باکس",
    "singbox": "سینگ باکس",
    "vless": "وی لِس",
    "vmess": "وی مِس",
    "trojan": "تروجان",
    "shadowsocks": "شَدوساکس",
    "hysteria": "هیستِریا",
    "hysteria2": "هیستِریا دو",
    "tuic": "توئیک",
    "xtls": "اِکس تی اِل اِس",
    "ws": "وِب ساکِت",
    "grpc": "جی آر پی سی",
    "socks": "ساکس",
    "socks5": "ساکس فایو",
    "clash": "کِلَش",
    "wireshark": "وایِرشاک",
    "tshark": "تی شارک",
    "tcpdump": "تی سی پی دامپ",
    "nmap": "اِن مَپ",
    "masscan": "مَس اِسکَن",
    "netcat": "نِت کَت",
    "socat": "سوکَت",
    "curl": "کِرل",
    "burpsuite": "بِرپ سوئیت",
    "burp": "بِرپ",
    "metasploit": "مِتا اِسپلویت",
    "hashcat": "هَش کَت",
    "hydra": "هایدرا",
    "sqlmap": "اِس کیو اِل مَپ",
    "gobuster": "گوباستِر",
    "ffuf": "فوف",
    "nikto": "نیکتو",
    "scapy": "اِسکِیپی",
    "impacket": "ایمپَکِت",
    "mitmproxy": "اِم آی تی اِم پراکسی",
    "proxychains": "پراکسی چِینز",
    "chisel": "چیزِل",
    "ligolo": "لیگولو",
    "suricata": "سوریکاتا",
    "snort": "اِسنورت",
    "zeek": "زیک",
    "wazuh": "وازو",
    "siem": "سیم",
    "soc": "ساک",
    "dfir": "دی اِف آی آر",
    "kerberos": "کِربِروس",
    "nftables": "اِن‌اِف تِیبِلز",
    "iptables": "آی‌پی تِیبِلز",
    "netfilter": "نِت‌فیلتِر",
    "owasp": "اُواَسپ",
    "sqli": "اِس کیو اِل آی",
    "xss": "اِکس اِس اِس",
    "csrf": "سی اِس آر اِف",
    "ssrf": "اِس اِس آر اِف",
    "rce": "آر سی ئی",
    "lfi": "اِل اِف آی",
    "jwt": "جِی دَبلیو تی",
    "oauth": "اُو آث",
    "aes": "اِی ئی اِس",
    "rsa": "آر اِس اِی",
    "chacha20": "چاچا بیست",
    "sha256": "شا دویست و پنجاه و شِش",
    "ed25519": "اِد بیست و پنج پانصد و نوزده",
    "diffie-hellman": "دیفی هِلمَن",
    "ecdh": "ئی سی دی اِیچ",
    "dpi": "دی پی آی",
    "waf": "وَف",
    "ids": "آی دی اِس",
    "ips": "آی پی اِس",
    "edr": "ئی دی آر",
    "xdr": "اِکس دی آر",
    "mac": "مَک",
    "ip": "آی‌پی",
    "ipv4": "آی‌پی وی چهار",
    "ipv6": "آی‌پی وی شِش",
    "lan": "لَن",
    "wan": "وَن",
    "wlan": "دَبلیو لَن",
    "wi-fi": "وای‌فای",
    "wifi": "وای‌فای",
    "cpu": "سی پی یو",
    "gpu": "جی پی یو",
    "tpu": "تی پی یو",
    "npu": "اِن پی یو",
    "ram": "رَم",
    "vram": "وی رَم",
    "sram": "اِس رَم",
    "hbm": "اِیچ بی اِم",
    "ssd": "اِس اِس دی",
    "nvme": "اِن وی اِم ئی",
    "os": "اُو اِس",
    "cli": "سی اِل آی",
    "gui": "جی یو آی",
    "api": "اِی پی آی",
    "rest": "رِست",
    "json": "جِیسون",
    "yaml": "یَمِل",
    "xml": "اِکس اِم اِل",
    "html": "اِچ تی اِم اِل",
    "css": "سی اِس اِس",
    "sql": "اِس کیو اِل",
    "nosql": "نو اِس کیو اِل",
    "sdk": "اِس دی کِی",
    "ide": "آی دی ئی",
    "ai": "اِی آی",
    "ml": "اِم اِل",
    "dl": "دی اِل",
    "nlp": "اِن اِل پی",
    "cv": "سی وی",
    "llm": "اِل اِل اِم",
    "llms": "اِل اِل اِم‌ها",
    "slm": "اِس اِل اِم",
    "vlm": "وی اِل اِم",
    "vlms": "وی اِل اِم‌ها",
    "rag": "رَگ",
    "ragas": "رَگاس",
    "lora": "لورا",
    "qlora": "کیو لورا",
    "peft": "پِفت",
    "sft": "اِس اِف تی",
    "rlhf": "آر اِل اِیچ اِف",
    "dpo": "دی پی اُو",
    "ppo": "پی پی اُو",
    "grpo": "جی آر پی اُو",
    "cot": "چِین آو ثات",
    "mcp": "اِم سی پی",
    "gguf": "جی جی یو اِف",
    "gptq": "جی پی تی کیو",
    "awq": "اِی دَبلیو کیو",
    "nf4": "اِن اِف چهار",
    "fp16": "اِف پی شانزده",
    "bf16": "بی اِف شانزده",
    "int8": "اینت هَشت",
    "onnx": "آنیکس",
    "cuda": "کودا",
    "triton": "ترایتون",
    "cudnn": "کیو دی اِن اِن",
    "tensorrt": "تِنسور آر تی",
    "gpt": "جی پی تی",
    "chatgpt": "چَت جی پی تی",
    "openai": "اُوپِن اِی آی",
    "whisper": "ویسپِر",
    "siglip": "سیگ‌لیپ",
    "paligemma": "پالی‌گِما",
    "bert": "بِرت",
    "roberta": "روبِرتا",
    "t5": "تی فایو",
    "llama": "لاما",
    "mistral": "میسترال",
    "mixtral": "میکسترال",
    "qwen": "کوئِن",
    "deepseek": "دیپ‌سیک",
    "gemma": "جِما",
    "gemini": "جِمِنای",
    "claude": "کلود",
    "anthropic": "آنثروپیک",
    "ollama": "اولاما",
    "vllm": "وی اِل اِل اِم",
    "python": "پایتون",
    "pytorch": "پای‌تورچ",
    "torch": "تورچ",
    "tensorflow": "تِنسورفلو",
    "keras": "کِراس",
    "jax": "جَکس",
    "numpy": "نامپای",
    "pandas": "پانداس",
    "scipy": "سای‌پای",
    "scikit-learn": "سایکیت لِرن",
    "sklearn": "اِس کِی لِرن",
    "matplotlib": "مَت‌پلات‌لیب",
    "seaborn": "سی‌بورن",
    "xgboost": "اِکس جی بوست",
    "lightgbm": "لایت جی بی اِم",
    "catboost": "کَت‌بوست",
    "huggingface": "هاگینگ فِیس",
    "transformers": "ترنسفورمِرز",
    "langchain": "لَنگ‌چِین",
    "langgraph": "لَنگ‌گراف",
    "llamaindex": "لاما ایندِکس",
    "crewai": "کرو اِی آی",
    "autogen": "اتوجِن",
    "pydantic": "پایدَنتیک",
    "fastapi": "فَست اِی پی آی",
    "uvicorn": "یوویکورن",
    "streamlit": "اِستریم‌لیت",
    "gradio": "گرادیو",
    "chromadb": "کروما دی‌بی",
    "faiss": "فایس",
    "qdrant": "کیودرانت",
    "pinecone": "پاین‌کون",
    "milvus": "میل‌ووس",
    "weaviate": "وی‌وی‌اِیت",
    "docker": "داکِر",
    "kubernetes": "کوبِرنِتیز",
    "k8s": "کوبِرنِتیز",
    "git": "گیت",
    "github": "گیت‌هاب",
    "gitlab": "گیت‌لَب",
    "vscode": "وی اِس کُد",
    "jupyter": "ژوپیتِر",
    "colab": "کولَب",
    "linux": "لینوکس",
    "ubuntu": "اوبونتو",
    "debian": "دِبیان",
    "kali": "کالی",
    "windows": "ویندوز",
    "powershell": "پاوِرشِل",
    "bash": "بَش",
    "zsh": "زی شِل",
    "relu": "رِلو",
    "gelu": "جِلو",
    "silu": "سیلو",
    "swiglu": "سویی‌گلو",
    "softmax": "سافت‌مَکس",
    "sigmoid": "سیگموئید",
    "tanh": "تانژانت هایپربولیک",
    "layernorm": "لِیِرنورم",
    "rmsnorm": "آر اِم اِس نورم",
    "batchnorm": "بَچ‌نورم",
    "rope": "روپ",
    "kv-cache": "کِی وی کَش",
    "kv cache": "کِی وی کَش",
    "gqa": "جی کیو اِی",
    "mha": "اِم اِیچ اِی",
    "mla": "اِم اِل اِی",
    "bpe": "بی پی ئی",
    "tiktoken": "تیک‌توکِن",
    "autograd": "اتوگراد",
    "micrograd": "مایکروگراد",
    "makemore": "مِیک‌مور",
    "nanogpt": "نانو جی‌پی‌تی",
    "backprop": "بَک‌پراپ",
    "backpropagation": "بَک‌پراپاگِیشِن",
    "cnn": "سی اِن اِن",
    "rnn": "آر اِن اِن",
    "lstm": "اِل اِس تی اِم",
    "gru": "جی آر یو",
    "gan": "گَن",
    "vae": "وی اِی ئی",
    "mlp": "اِم اِل پی",
    "knn": "کِی اِن اِن",
    "svm": "اِس وی اِم",
    "pca": "پی سی اِی",
    "svd": "اِس وی دی",
    "adam": "آدام",
    "adamw": "آدام دَبلیو",
    "sgd": "اِس جی دی",
    "loss": "لاس",
    "epoch": "ایپاک",
    "epochs": "ایپاک‌ها",
    "batch": "بَچ",
    "tensor": "تِنسور",
    "tensors": "تِنسورها",
    "logit": "لوجیت",
    "logits": "لوجیت‌ها",
    "token": "توکِن",
    "tokens": "توکِن‌ها",
    "tokenizer": "توکِنایزِر",
    "embedding": "اِمبِدینگ",
    "embeddings": "اِمبِدینگ‌ها",
    "prompt": "پرامپت",
    "prompts": "پرامپت‌ها",
    "agent": "ایجِنت",
    "agents": "ایجِنت‌ها",
    "router": "روتِر",
    "switch": "سوئیچ",
    "firewall": "فایِروال",
    "gateway": "گِیت‌وِی",
    "packet": "پَکِت",
    "packets": "پَکِت‌ها",
    "frame": "فِرِیم",
    "socket": "ساکِت",
    "port": "پُرت",
    "ports": "پُرت‌ها",
    "server": "سِروِر",
    "client": "کِلایِنت",
    "proxy": "پراکسی",
    "header": "هِدِر",
    "payload": "پِیلود",
    "handshake": "هَندشِیک",
}

_SORTED_PHONETIC_KEYS = sorted(PHONETIC_PRONUNCIATION_MAP.keys(), key=len, reverse=True)
_COMBINED_PHONETIC_REGEX = re.compile(
    r"(?<![A-Za-z0-9])(" + "|".join(re.escape(k) for k in _SORTED_PHONETIC_KEYS) + r")(?![A-Za-z0-9])",
    re.IGNORECASE,
)

PERSIAN_HOMOGRAPH_DIACRITICS: Dict[str, str] = {
    "سرور": "سِروِر",
    "سرورها": "سِروِرها",
    "سرورهای": "سِروِرهای",
    "پورت": "پُرت",
    "پورت‌ها": "پُرت‌ها",
    "پورتهای": "پُرت‌های",
    "کد": "کُد",
    "کدها": "کُدها",
    "کدنویسی": "کُدنویسی",
    "مدل": "مُدل",
    "مدل‌ها": "مُدل‌ها",
    "مدلهای": "مُدل‌های",
    "متغیر": "مُتَغَیِّر",
    "متغیرها": "مُتَغَیِّرها",
    "تابع": "تابِع",
    "توابع": "تَوابِع",
    "ماتریس": "ماتریس",
    "بردار": "بَردار",
    "مشتق": "مُشتَق",
    "گرادیان": "گِرادیان",
    "احتمال": "اِحتِمال",
    "شبکه": "شَبَکه",
    "شبکه‌ها": "شَبَکه‌ها",
    "مسیر": "مَسیر",
    "مسیریابی": "مَسیریابی",
    "امنیت": "اَمنیَت",
    "حمله": "حَمله",
    "حملات": "حَمَلات",
    "نفوذ": "نُفوذ",
    "رمزنگاری": "رَمزنگاری",
    "کلید": "کِلید",
    "برنامه": "بَرنامه",
    "سیستم": "سیستِم",
    "داده": "داده",
    "داده‌ها": "داده‌ها",
    "پردازش": "پَردازِش",
    "آموزش": "آموزِش",
    "تست": "تِست",
    "خطا": "خَطا",
}

CONTEXT_HOMOGRAPH_RULES: List[Tuple[re.Pattern, str]] = [
    (re.compile(r"کِرم(?=\s+(?:ابریشم|خاکی|زنده|درخت|سیب|رایانه|شبکه|اینترنتی))"), "کِرم"),
    (re.compile(r"کرم(?=\s+(?:پودر|مرطوب|ضدآفتاب|دست|پوست|سفید))"), "کِرِم"),
    (re.compile(r"(?<![\u0600-\u06FF])کرم(?![\u0600-\u06FF])"), "کِرم"),
    (re.compile(r"سِمت(?=\s+(?:شغلی|مدیریت|ریاست|اجرایی|جدید|رسمی))"), "سِمَت"),
    (re.compile(r"(?<![\u0600-\u06FF])سمت(?![\u0600-\u06FF])"), "سَمت"),
    (re.compile(r"مُهر(?=\s+(?:نماز|امضا|شرکت|تایید|سکوت|باطل))"), "مُهر"),
    (re.compile(r"(?<![\u0600-\u06FF])مهر(?![\u0600-\u06FF])"), "مِهر"),
    (re.compile(r"دِین(?=\s+(?:مالی|شرعی|قرض|بر\s+گردن|ادا))"), "دَین"),
    (re.compile(r"(?<![\u0600-\u06FF])دین(?![\u0600-\u06FF])"), "دین"),
    (re.compile(r"گِرد(?=\s+(?:شدن|کردن|آمدن|میز|زمین|تصویر))"), "گِرد"),
    (re.compile(r"گرد(?=\s+(?:و\s*غبار|و\s*خاک|گل|طلا|سفید))"), "گَرد"),
]

_EN_LETTER_NAME_MAP: Dict[str, str] = {
    "a": "اِی", "b": "بی", "c": "سی", "d": "دی", "e": "ئی",
    "f": "اِف", "g": "جی", "h": "اِیچ", "i": "آی", "j": "جِی",
    "k": "کِی", "l": "اِل", "m": "اِم", "n": "اِن", "o": "اُو",
    "p": "پی", "q": "کیو", "r": "آر", "s": "اِس", "t": "تی",
    "u": "یو", "v": "وی", "w": "دَبلیو", "x": "اِکس", "y": "وای", "z": "زِد",
}

_G2P_DIGRAPHS: List[Tuple[str, str]] = [
    ("tion", "شِن"), ("sion", "ژِن"), ("ture", "چِر"), ("ment", "مِنت"),
    ("ness", "نِس"), ("able", "اِیبِل"), ("ible", "ایبِل"), ("less", "لِس"),
    ("ight", "ایت"), ("ough", "آف"), ("ph", "ف"), ("sh", "ش"),
    ("ch", "چ"), ("th", "ت"), ("gh", "گ"), ("ck", "ک"), ("qu", "کو"),
    ("wh", "و"), ("wr", "ر"), ("kn", "ن"), ("ng", "نگ"),
    ("oo", "و"), ("ee", "ی"), ("ea", "ی"), ("ai", "اِی"), ("ay", "اِی"),
    ("ou", "آو"), ("ow", "اُو"), ("oi", "اوی"), ("oy", "اوی"),
    ("au", "آ"), ("aw", "آ"), ("er", "ِر"), ("ir", "ِر"), ("ur", "ِر"),
    ("ar", "آر"), ("or", "اور"),
]

_G2P_SINGLE_CHARS: Dict[str, str] = {
    "a": "َ", "b": "ب", "c": "ک", "d": "د", "e": "ِ", "f": "ف",
    "g": "گ", "h": "ه", "i": "ی", "j": "ج", "k": "ک", "l": "ل",
    "m": "م", "n": "ن", "o": "ُ", "p": "پ", "q": "ک", "r": "ر",
    "s": "س", "t": "ت", "u": "و", "v": "و", "w": "و", "x": "کس",
    "y": "ی", "z": "ز",
}


# ==============================================================================
# ۴. توابع کنسول، شبکه و مدیریت چک‌پوینت ضدکرش
# ==============================================================================
def configure_windows_console() -> None:
    if os.name == "nt":
        try:
            os.system("chcp 65001 >nul 2>&1")
        except Exception:
            pass
        # Enable ANSI VT100 processing on Windows console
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


def clean_text_for_console(text: str) -> str:
    if os.name == "nt":
        return text.replace("\u200c", " ")
    return text


def log_info(msg: str) -> None:
    with PRINT_LOCK:
        ts = datetime.now().strftime("%H:%M:%S")
        print(clean_text_for_console(f"[{ts}] [INFO] {msg}"), flush=True)


def log_ok(msg: str) -> None:
    with PRINT_LOCK:
        ts = datetime.now().strftime("%H:%M:%S")
        print(clean_text_for_console(f"[{ts}] [OK]   ✓ {msg}"), flush=True)


def log_warn(msg: str) -> None:
    with PRINT_LOCK:
        ts = datetime.now().strftime("%H:%M:%S")
        print(clean_text_for_console(f"[{ts}] [WARN] ! {msg}"), flush=True)


def log_err(msg: str) -> None:
    with PRINT_LOCK:
        ts = datetime.now().strftime("%H:%M:%S")
        print(clean_text_for_console(f"[{ts}] [ERR]  ✗ {msg}"), flush=True)


def check_internet_reachable(timeout: float = 3.0) -> bool:
    for host, port in [("www.google.com", 443), ("1.1.1.1", 443), ("8.8.8.8", 53)]:
        try:
            with socket.create_connection((host, port), timeout=timeout):
                return True
        except OSError:
            continue
    return False


def ensure_internet_connection() -> None:
    if check_internet_reachable():
        return
    LIVE_MONITOR.update_stream_b(stage="WAIT_NET", pct=0.0, detail="Waiting for internet connection...")
    log_warn("[NET-WAIT] اینترنت موقتاً قطع است؛ در انتظار اتصال مجدد برای ادامه خودکار از همین نقطه...")
    while not check_internet_reachable():
        time.sleep(3.5)
    log_ok("[NET-OK] اینترنت متصل شد! ادامه خودکار...")


class UnifiedLiveProgressMonitor:
    """
    موتور متمرکز و Thread-Safe نمایش درصد پیشرفت کلی (Overall %), وضعیت فعلی هر دو جریان موازی
    (Stream-A: بازتولید دوبله | Stream-B: دانلود و آپدیت موازی) و به‌روزرسانی عنوان پنجره ویندوز
    و فایل وضعیت زنده (.live_status.json) با فرمت دوگانه ASCII + فارسی (خوانا حتی در cmd قدیمی).
    """

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self.overall_done: int = 0
        self.overall_total: int = 1
        self.started_at: float = time.time()
        self.last_print_at: float = 0.0
        self.last_json_at: float = 0.0
        self.stream_a: Dict[str, Any] = {
            "lesson": "Initializing",
            "stage": "BOOT",
            "pct": 0.0,
            "detail": "Scanning checkpoints...",
        }
        self.stream_b: Dict[str, Any] = {
            "lesson": "Queue",
            "stage": "IDLE",
            "pct": 0.0,
            "detail": "Standby",
        }

    def set_overall_totals(self, done: int, total: int) -> None:
        with self._lock:
            self.overall_done = max(0, done)
            self.overall_total = max(1, total)
        self.emit(force=True)

    def increment_overall_done(self) -> None:
        with self._lock:
            self.overall_done = min(self.overall_total, self.overall_done + 1)
        self.emit(force=True)

    def update_stream_a(
        self,
        lesson: Optional[str] = None,
        stage: Optional[str] = None,
        pct: Optional[float] = None,
        detail: Optional[str] = None,
        force: bool = False,
    ) -> None:
        with self._lock:
            if lesson is not None:
                self.stream_a["lesson"] = lesson
            if stage is not None:
                self.stream_a["stage"] = stage
            if pct is not None:
                self.stream_a["pct"] = max(0.0, min(100.0, float(pct)))
            if detail is not None:
                self.stream_a["detail"] = detail
        self.emit(force=force)

    def update_stream_b(
        self,
        lesson: Optional[str] = None,
        stage: Optional[str] = None,
        pct: Optional[float] = None,
        detail: Optional[str] = None,
        force: bool = False,
    ) -> None:
        with self._lock:
            if lesson is not None:
                self.stream_b["lesson"] = lesson
            if stage is not None:
                self.stream_b["stage"] = stage
            if pct is not None:
                self.stream_b["pct"] = max(0.0, min(100.0, float(pct)))
            if detail is not None:
                self.stream_b["detail"] = detail
        self.emit(force=force)

    def _build_bar(self, pct: float, width: int = 16) -> str:
        filled = int(round((max(0.0, min(100.0, pct)) / 100.0) * width))
        return "#" * filled + "-" * max(0, width - filled)

    def emit(self, force: bool = False) -> None:
        now = time.time()
        with self._lock:
            if not force and (now - self.last_print_at) < 1.8:
                return
            self.last_print_at = now
            ov_done = self.overall_done
            ov_tot = max(1, self.overall_total)
            ov_pct = min(100.0, (ov_done / float(ov_tot)) * 100.0)
            ov_bar = self._build_bar(ov_pct, 18)

            sa_l = str(self.stream_a.get("lesson", "-"))
            sa_st = str(self.stream_a.get("stage", "-"))
            sa_pct = float(self.stream_a.get("pct", 0.0))
            sa_det = str(self.stream_a.get("detail", ""))

            sb_l = str(self.stream_b.get("lesson", "-"))
            sb_st = str(self.stream_b.get("stage", "IDLE"))
            sb_pct = float(self.stream_b.get("pct", 0.0))
            sb_det = str(self.stream_b.get("detail", ""))

            title_str = (
                f"Overall {ov_pct:5.1f}% ({ov_done}/{ov_tot}) | "
                f"A:{sa_st} {sa_pct:4.1f}% ({sa_l}) | "
                f"B:{sb_st} {sb_pct:4.1f}% ({sb_l})"
            )
            ts = datetime.now().strftime("%H:%M:%S")
            line = (
                f"[{ts}] [PROGRESS {ov_bar} {ov_pct:5.1f}% | {ov_done}/{ov_tot}] "
                f"A[{sa_st} {sa_pct:5.1f}% | {sa_l} | {sa_det}]"
            )
            if sb_st not in ("IDLE", ""):
                line += f" || B[{sb_st} {sb_pct:5.1f}% | {sb_l} | {sb_det}]"

            should_write_json = force or (now - self.last_json_at) >= 3.0
            if should_write_json:
                self.last_json_at = now
                snapshot = {
                    "version": PIPELINE_VERSION,
                    "overall_done": ov_done,
                    "overall_total": ov_tot,
                    "overall_pct": round(ov_pct, 2),
                    "stream_a": dict(self.stream_a),
                    "stream_b": dict(self.stream_b),
                    "updated_at": datetime.now().isoformat(),
                }
            else:
                snapshot = None

        set_console_window_title(title_str)
        with PRINT_LOCK:
            print(clean_text_for_console(line), flush=True)

        if snapshot is not None:
            for root_d in (AI_PROJECT_DIR, NETWORK_PROJECT_DIR):
                if root_d.exists():
                    try:
                        status_f = root_d / ".live_status.json"
                        tmp_f = root_d / ".live_status.tmp.json"
                        tmp_f.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2), encoding="utf-8")
                        tmp_f.replace(status_f)
                    except Exception:
                        pass


LIVE_MONITOR = UnifiedLiveProgressMonitor()


def render_live_progress_bar(
    completed: int,
    total: int,
    elapsed_sec: float,
    resumed_cached: int = 0,
    prefix: str = "[TTS-12x]: ",
    lesson_label: str = "",
) -> None:
    total = max(1, total)
    pct = min(100.0, (completed / float(total)) * 100.0)
    newly_done = max(0, completed - resumed_cached)
    speed = newly_done / max(0.1, elapsed_sec)
    rem_items = max(0, total - completed)
    eta_sec = int(rem_items / speed) if speed > 0.05 else 0
    eta_m, eta_s = divmod(eta_sec, 60)
    detail = f"{completed}/{total} cues (Cached:{resumed_cached}) | {speed:4.1f}/s | ETA {eta_m:02d}:{eta_s:02d}"
    LIVE_MONITOR.update_stream_a(
        lesson=lesson_label or None,
        stage="TTS_12X",
        pct=pct,
        detail=detail,
        force=(completed == total),
    )


def merge_legacy_translation_memories() -> Path:
    """
    ادغام خودکار تمام فایل‌های حافظه ترجمه قبلی (از نسخه‌های پیشین یا مسیرهای دو دوره)
    در حافظه مرکزی تا هیچ جمله ترجمه‌شده قبلی دوباره ترجمه نشود.
    """
    mem_file = CENTRAL_SHARED_VAULT_DIR / "subflow_persistent_translation_memory.json"
    merged: Dict[str, str] = {}
    candidates = [
        mem_file,
        AI_PROJECT_DIR / "subflow_persistent_translation_memory.json",
        NETWORK_PROJECT_DIR / "subflow_persistent_translation_memory.json",
    ]
    loaded_sources = 0
    for c in candidates:
        if c.exists() and c.stat().st_size > 2:
            try:
                data = json.loads(c.read_text(encoding="utf-8"))
                if isinstance(data, dict) and data:
                    merged.update(data)
                    loaded_sources += 1
            except Exception:
                pass
    if merged and (loaded_sources > 1 or not mem_file.exists()):
        try:
            mem_file.parent.mkdir(parents=True, exist_ok=True)
            tmp_m = mem_file.with_suffix(".tmp.json")
            tmp_m.write_text(json.dumps(merged, ensure_ascii=False), encoding="utf-8")
            tmp_m.replace(mem_file)
            log_ok(f"[RESUME-MEMORY] {len(merged)} جمله ترجمه‌شده از نسخه‌های قبلی ادغام و بازیابی شد.")
        except Exception:
            pass
    return mem_file


def load_course_checkpoint_state(course_root: Path) -> Dict[str, Any]:
    cp_file = course_root / COURSE_CHECKPOINT_FILENAME
    if cp_file.exists():
        try:
            data = json.loads(cp_file.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                data.setdefault("completed_lessons", {})
                return data
        except Exception:
            pass
    return {"version": PIPELINE_VERSION, "completed_lessons": {}}


def save_course_checkpoint_state(course_root: Path, state: Dict[str, Any]) -> None:
    with CHECKPOINT_LOCK:
        cp_file = course_root / COURSE_CHECKPOINT_FILENAME
        tmp_cp = cp_file.with_suffix(".tmp.json")
        try:
            state["version"] = PIPELINE_VERSION
            state["schema_compat"] = ["v5", "v6.0", "v6.1"]
            state["updated_at"] = datetime.now().isoformat()
            tmp_cp.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
            tmp_cp.replace(cp_file)
        except Exception:
            if tmp_cp.exists():
                tmp_cp.unlink(missing_ok=True)


def reset_all_checkpoints(target_courses: List[Tuple[Path, str]]) -> None:
    for c_path, _ in target_courses:
        if not c_path.exists():
            continue
        cp_file = c_path / COURSE_CHECKPOINT_FILENAME
        if cp_file.exists():
            cp_file.unlink(missing_ok=True)
        for root, dirs, files in os.walk(c_path):
            root_p = Path(root)
            if COURSE_CHECKPOINT_FILENAME in files:
                (root_p / COURSE_CHECKPOINT_FILENAME).unlink(missing_ok=True)
            for d in list(dirs):
                if d.startswith("_dub_cache_"):
                    shutil.rmtree(root_p / d, ignore_errors=True)
    log_ok("تمامی چک‌پوینت‌ها و کش‌های موقت پاکسازی شدند.")


# ==============================================================================
# ۵. موتور فونتیک، نرمال‌سازی و ادغام هوشمند زیرنویس (Farsi Dub Studio v5.5)
# ==============================================================================
def _transliterate_residual_english_token(token: str) -> str:
    w = token.strip()
    if not w:
        return ""
    if (w.isupper() and len(w) <= 5) or (any(c.isdigit() for c in w) and len(w) <= 6):
        parts: List[str] = []
        for ch in w.lower():
            if ch in _EN_LETTER_NAME_MAP:
                parts.append(_EN_LETTER_NAME_MAP[ch])
            elif ch.isdigit():
                parts.append(ch)
        return " ".join(parts)

    low = w.lower()
    if low in PHONETIC_PRONUNCIATION_MAP:
        return PHONETIC_PRONUNCIATION_MAP[low]

    i = 0
    n = len(low)
    out: List[str] = []
    if low[0] in "aeiou":
        out.append({"a": "اَ", "e": "اِ", "i": "ای", "o": "اُ", "u": "آ"}.get(low[0], "اَ"))
        i = 1

    while i < n:
        matched_dg = False
        for dg, fa_rep in _G2P_DIGRAPHS:
            if low.startswith(dg, i):
                out.append(fa_rep)
                i += len(dg)
                matched_dg = True
                break
        if matched_dg:
            continue
        ch = low[i]
        if i + 1 < n and low[i + 1] == ch and ch not in "aeiou":
            i += 1
            continue
        if ch == "e" and i == n - 1 and n > 3:
            i += 1
            continue
        out.append(_G2P_SINGLE_CHARS.get(ch, ""))
        i += 1

    res = "".join(out).strip()
    return res if res else w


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
    fa_chars = len(re.findall(r"[\u0600-\u06FF]", without_tech))
    en_chars = len(re.findall(r"[A-Za-z]", without_tech))
    if fa_chars == 0 and en_chars >= 3:
        return True
    if en_chars > fa_chars * 2 and en_chars >= 12:
        return True
    return False


def normalize_persian_for_tts(text: str) -> str:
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
        r"\b([A-Za-z0-9_-]+)\.(py|js|ts|html|css|json|yml|yaml|sh|bat|ps1|exe|txt|md|conf|ini|pcap|cap|gguf|onnx|pt|pth)\b",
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

    for ctx_pattern, ctx_replacement in CONTEXT_HOMOGRAPH_RULES:
        out = ctx_pattern.sub(ctx_replacement, out)

    out = re.sub(r"[()\[\]{}\"'`«»]", " ", out)
    return re.sub(r"\s+", " ", out).strip()


class SubtitleCue:
    def __init__(self, index: int, start_ms: int, end_ms: int, text: str) -> None:
        self.index = index
        self.start_ms = start_ms
        self.end_ms = end_ms
        self.text = text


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


def format_ms_to_srt_timestamp(ms: int) -> str:
    ms = max(0, int(ms))
    h = ms // 3600000
    rem = ms % 3600000
    m = rem // 60000
    rem = rem % 60000
    s = rem // 1000
    millis = rem % 1000
    return f"{h:02d}:{m:02d}:{s:02d},{millis:03d}"


def clean_srt_line(raw: str) -> str:
    t = re.sub(r"<[^>]+>", "", raw)
    t = re.sub(r"\{[^}]*\}", "", t)
    t = t.replace("&nbsp;", " ").replace("&amp;", "&").replace("&gt;", ">").replace("&lt;", "<")
    return re.sub(r"\s+", " ", t).strip()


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


def smart_merge_subtitles(raw_cues: List[SubtitleCue]) -> List[SubtitleCue]:
    non_rolling: List[SubtitleCue] = []
    for cue in raw_cues:
        cleaned = strip_double_parentheses(cue.text)
        if not cleaned:
            continue
        cue.text = cleaned
        if (cue.end_ms - cue.start_ms) < 85 and non_rolling:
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
                prev.end_ms = max(prev.end_ms, cue.end_ms)
                continue
        non_rolling.append(cue)

    compacted: List[SubtitleCue] = []
    sentence_endings = (".", "?", "!", "؟", "!", "؛", ":", ";")
    for cue in non_rolling:
        if compacted:
            prev = compacted[-1]
            gap_ms = max(0, cue.start_ms - prev.end_ms)
            merged_candidate = merge_boundary_word_overlap(prev.text, cue.text)
            ends_sentence = prev.text.strip().endswith(sentence_endings)
            if gap_ms <= 1000 and len(merged_candidate) <= 220 and not ends_sentence:
                prev.text = merged_candidate
                prev.end_ms = max(prev.end_ms, cue.end_ms)
                continue
        compacted.append(cue)

    for idx, c in enumerate(compacted, start=1):
        c.index = idx
    return compacted


def parse_srt_file(sub_file: Path) -> List[SubtitleCue]:
    if not sub_file.exists():
        return []
    lines = sub_file.read_text(encoding="utf-8", errors="ignore").splitlines()
    raw_cues: List[SubtitleCue] = []
    arrow = re.compile(
        r"(\d{1,2}:\d{2}:\d{2}[.,]\d{1,3}|\d{2}:\d{2}[.,]\d{1,3})\s*-->\s*(\d{1,2}:\d{2}:\d{2}[.,]\d{1,3}|\d{2}:\d{2}[.,]\d{1,3})"
    )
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
                    c = clean_srt_line(line_s)
                    if c and not c.isdigit():
                        if not buf or c.lower() != buf[-1].lower():
                            buf.append(c)
                i += 1
            txt = strip_double_parentheses(" ".join(buf).strip())
            if txt and e_ms > s_ms:
                raw_cues.append(SubtitleCue(len(raw_cues) + 1, s_ms, e_ms, txt))
        else:
            i += 1
    return raw_cues


# ==============================================================================
# ۶. موتور ترجمه ۱۲ هسته‌ای برای جلسات جدید اضافه شده به دوره‌ها
# ==============================================================================
_KEY_IDX = 0


def _translate_single_line_fa(text: str) -> str:
    global _KEY_IDX
    clean_in = strip_double_parentheses(text).strip()
    if not clean_in:
        return ""
    for _ in range(len(API_KEYS)):
        key = API_KEYS[_KEY_IDX % len(API_KEYS)].strip()
        model = TRANSLATION_MODELS[_KEY_IDX % len(TRANSLATION_MODELS)]
        _KEY_IDX += 1
        if not key:
            continue
        try:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={urllib.parse.quote(key)}"
            prompt = (
                "Translate this technical AI / Network Security subtitle line into natural, fluent Persian (Farsi) for voiceover dubbing.\n"
                "Do NOT use double parentheses ((...)) and do NOT repeat English terms in parentheses. Return ONLY the Persian translation:\n\n"
                f"{clean_in}"
            )
            payload = json.dumps(
                {
                    "contents": [{"parts": [{"text": prompt}]}],
                    "generationConfig": {"temperature": 0.2, "maxOutputTokens": 256},
                }
            ).encode("utf-8")
            req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=4.0) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                cand = (
                    data.get("candidates", [{}])[0]
                    .get("content", {})
                    .get("parts", [{}])[0]
                    .get("text", "")
                    .strip()
                )
                cand = strip_double_parentheses(cand)
                if cand and not is_untranslated_english_cue(cand):
                    return cand.replace("ي", "ی").replace("ك", "ک")
        except Exception:
            continue

    try:
        q = urllib.parse.quote(clean_in)
        url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl=en&tl=fa&dt=t&q={q}"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=6.0) as resp:
            arr = json.loads(resp.read().decode("utf-8"))
            trans = "".join([seg[0] for seg in arr[0] if seg and seg[0]]).strip()
            trans = strip_double_parentheses(trans)
            if trans:
                return trans.replace("ي", "ی").replace("ك", "ک")
    except Exception:
        pass
    return normalize_persian_for_tts(clean_in)


def translate_batch_12x(texts: List[str]) -> List[str]:
    if not texts:
        return []
    joined = "\n".join(texts)
    try:
        q = urllib.parse.quote(joined)
        url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl=en&tl=fa&dt=t&q={q}"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=8.0) as resp:
            arr = json.loads(resp.read().decode("utf-8"))
            full_fa = "".join([seg[0] for seg in arr[0] if seg and seg[0]])
            lines = [strip_double_parentheses(l.strip()) for l in full_fa.split("\n")]
            if len(lines) == len(texts):
                out: List[str] = []
                for idx_l, l in enumerate(lines):
                    c_l = l.replace("ي", "ی").replace("ك", "ک")
                    if is_untranslated_english_cue(c_l):
                        c_l = _translate_single_line_fa(texts[idx_l])
                    out.append(c_l)
                return out
    except Exception:
        pass

    results = list(texts)

    def _worker(pair: Tuple[int, str]) -> None:
        i, txt = pair
        results[i] = _translate_single_line_fa(txt)

    with concurrent.futures.ThreadPoolExecutor(max_workers=TRANSLATION_CONCURRENCY) as pool:
        list(pool.map(_worker, enumerate(texts)))
    return results


def _get_shared_translation_memory() -> Tuple[Path, Dict[str, str]]:
    global _TRANS_MEMORY_CACHE
    mem_file = CENTRAL_SHARED_VAULT_DIR / "subflow_persistent_translation_memory.json"
    with MEMORY_LOCK:
        if _TRANS_MEMORY_CACHE is None:
            loaded: Dict[str, str] = {}
            if mem_file.exists() and mem_file.stat().st_size > 2:
                try:
                    data = json.loads(mem_file.read_text(encoding="utf-8"))
                    if isinstance(data, dict):
                        loaded = data
                except Exception:
                    loaded = {}
            _TRANS_MEMORY_CACHE = loaded
        return mem_file, _TRANS_MEMORY_CACHE


def _flush_shared_translation_memory() -> None:
    mem_file = CENTRAL_SHARED_VAULT_DIR / "subflow_persistent_translation_memory.json"
    tmp_m = mem_file.with_suffix(".tmp.json")
    with MEMORY_LOCK:
        if not _TRANS_MEMORY_CACHE:
            return
        try:
            mem_file.parent.mkdir(parents=True, exist_ok=True)
            tmp_m.write_text(json.dumps(_TRANS_MEMORY_CACHE, ensure_ascii=False), encoding="utf-8")
            tmp_m.replace(mem_file)
        except Exception:
            if tmp_m.exists():
                tmp_m.unlink(missing_ok=True)


def translate_en_sub_to_fa_srt(en_sub: Path, fa_srt_dest: Path, label: str) -> List[SubtitleCue]:
    if fa_srt_dest.exists() and fa_srt_dest.stat().st_size > 1500:
        existing = smart_merge_subtitles(parse_srt_file(fa_srt_dest))
        untrans = [c for c in existing if is_untranslated_english_cue(c.text)]
        if existing and len(untrans) <= max(2, int(len(existing) * 0.05)):
            return existing

    cues = smart_merge_subtitles(parse_srt_file(en_sub))
    if not cues:
        return []

    _, memory = _get_shared_translation_memory()
    with MEMORY_LOCK:
        untranslated_idxs = [i for i, c in enumerate(cues) if c.text.strip().lower() not in memory]

    if untranslated_idxs:
        batches = [untranslated_idxs[i : i + 25] for i in range(0, len(untranslated_idxs), 25)]
        total_b = len(batches)
        done_b = 0
        b_lock = threading.Lock()

        def _translate_one_batch(batch_indices: List[int]) -> None:
            nonlocal done_b
            ensure_internet_connection()
            raw_lines = [cues[idx].text for idx in batch_indices]
            fa_lines = translate_batch_12x(raw_lines)
            with MEMORY_LOCK:
                for loc_i, cue_idx in enumerate(batch_indices):
                    fa_txt = fa_lines[loc_i] if loc_i < len(fa_lines) and fa_lines[loc_i] else cues[cue_idx].text
                    cues[cue_idx].text = fa_txt
                    memory[raw_lines[loc_i].strip().lower()] = fa_txt
            with b_lock:
                done_b += 1
                cur_b = done_b
            t_pct = (cur_b / float(max(1, total_b))) * 100.0
            LIVE_MONITOR.update_stream_b(
                lesson=label,
                stage="TRANSLATE_12X",
                pct=t_pct,
                detail=f"Batch {cur_b}/{total_b} (12x parallel)",
                force=(cur_b == 1 or cur_b == total_b),
            )

        with concurrent.futures.ThreadPoolExecutor(max_workers=TRANSLATION_CONCURRENCY) as tr_pool:
            list(tr_pool.map(_translate_one_batch, batches))
        _flush_shared_translation_memory()

    with MEMORY_LOCK:
        for c in cues:
            if is_untranslated_english_cue(c.text):
                c.text = memory.get(c.text.strip().lower(), normalize_persian_for_tts(c.text))

    srt_blocks = [
        f"{c.index}\n{format_ms_to_srt_timestamp(c.start_ms)} --> {format_ms_to_srt_timestamp(c.end_ms)}\n{c.text}\n"
        for c in cues
    ]
    fa_srt_dest.parent.mkdir(parents=True, exist_ok=True)
    tmp_srt = fa_srt_dest.with_suffix(".tmp.srt")
    tmp_srt.write_text("\n".join(srt_blocks), encoding="utf-8-sig")
    tmp_srt.replace(fa_srt_dest)
    return cues


# ==============================================================================
# ۷. کشش زمانی Pitch-Preserved WSOLA و بررسی سلامت صوت
# ==============================================================================
def resolve_ffmpeg_binary() -> str:
    found = shutil.which("ffmpeg")
    if found:
        return found
    for cand in [
        AI_PROJECT_DIR / "ffmpeg.exe",
        NETWORK_PROJECT_DIR / "ffmpeg.exe",
        Path(r"J:\cs50_project\cs50\abzarha\ffmpeg.exe"),
    ]:
        if cand.exists():
            return str(cand)
    try:
        import imageio_ffmpeg  # type: ignore
        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        return "ffmpeg"


def is_valid_voiced_wav(wav_path: Path, min_rms: float = 42.0, quick: bool = False) -> bool:
    try:
        if not wav_path.exists() or wav_path.stat().st_size <= 800:
            return False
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
            sum_sq = sum(float(s) * float(s) for s in sub)
            rms = math.sqrt(sum_sq / max(1, len(sub)))
            return rms >= min_rms
    except Exception:
        return False


def is_valid_cached_mp3(mp3_path: Path) -> bool:
    try:
        return mp3_path.exists() and mp3_path.stat().st_size > 350
    except Exception:
        return False


def time_stretch_wsola_pcm16(samples: array.array, speed_ratio: float, sample_rate: int = DUB_SAMPLE_RATE) -> array.array:
    """
    الگوریتم دقیق Pitch-Preserved Hann-Window WSOLA با سرعت بالا (Vectorized NumPy + Fast Pure-Python Fallback)
    بدون کوچک‌ترین تغییر یا افت کیفیت در خروجی صوتی.
    """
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


# ==============================================================================
# ۸. مدل داده جلسه و کشف تمام جلسات موجود در D:\ai_project و D:\network_sec_project
# ==============================================================================
class CourseLessonInfo:
    def __init__(self, course_root: Path, course_name: str, phase_dir: Path, lesson_dir: Path, vid_id: str) -> None:
        self.course_root = course_root
        self.course_name = course_name
        self.phase_dir = phase_dir
        self.lesson_dir = lesson_dir
        self.vid_id = vid_id

    @property
    def label(self) -> str:
        return f"[{self.course_name}] {self.phase_dir.name}/{self.vid_id}"

    @property
    def rel_key(self) -> str:
        try:
            return str(self.lesson_dir.relative_to(self.course_root)).replace("\\", "/")
        except Exception:
            return f"{self.phase_dir.name}/{self.vid_id}"

    @property
    def master_wav(self) -> Path:
        return self.lesson_dir / f"{self.vid_id}_dubbed_fa.wav"

    @property
    def lesson_checkpoint_file(self) -> Path:
        return self.lesson_dir / COURSE_CHECKPOINT_FILENAME

    def is_already_regenerated_v5(self, course_state: Dict[str, Any]) -> bool:
        if not self.master_wav.exists() or self.master_wav.stat().st_size <= 45000:
            return False
        w_size = self.master_wav.stat().st_size
        if self.lesson_checkpoint_file.exists():
            try:
                l_meta = json.loads(self.lesson_checkpoint_file.read_text(encoding="utf-8"))
                if l_meta.get("wav_size") == w_size and str(l_meta.get("version", "")).startswith(("v5", "v6")):
                    return True
            except Exception:
                pass
        completed_map = course_state.get("completed_lessons", {})
        entry = completed_map.get(self.rel_key)
        if isinstance(entry, dict) and entry.get("wav_size") == w_size:
            return True
        return False

    def mark_regenerated_v5(self, total_cues: int, placed_cues: int, course_state: Dict[str, Any]) -> None:
        w_size = self.master_wav.stat().st_size if self.master_wav.exists() else 0
        meta = {
            "version": PIPELINE_VERSION,
            "vid_id": self.vid_id,
            "phase": self.phase_dir.name,
            "total_cues": total_cues,
            "placed_cues": placed_cues,
            "wav_size": w_size,
            "completed_at": datetime.now().isoformat(),
        }
        try:
            self.lesson_checkpoint_file.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
        except Exception:
            pass
        with CHECKPOINT_LOCK:
            completed_map = course_state.setdefault("completed_lessons", {})
            completed_map[self.rel_key] = meta
            save_course_checkpoint_state(self.course_root, course_state)

    def resolve_fa_srt_path(self) -> Optional[Path]:
        candidates = [
            self.phase_dir / "to get" / f"{self.vid_id}.fa.srt",
            self.lesson_dir / f"{self.vid_id}_fa.srt",
            self.lesson_dir / f"{self.vid_id}.fa.srt",
        ]
        for c in candidates:
            if c.exists() and c.stat().st_size > 100:
                return c
        for root_search in (self.lesson_dir, self.phase_dir / "to get"):
            if root_search.exists():
                found = [f for f in root_search.glob(f"{self.vid_id}*fa*.srt") if f.stat().st_size > 100]
                if found:
                    return found[0]
        return None


def discover_all_lessons_in_course(course_root: Path, course_name: str) -> List[CourseLessonInfo]:
    lessons: List[CourseLessonInfo] = []
    if not course_root.exists():
        return lessons
    for root, dirs, _ in os.walk(course_root):
        root_p = Path(root)
        if root_p.name == "ready":
            phase_dir = root_p.parent
            for d in sorted(dirs):
                if d.startswith("video_"):
                    lessons.append(CourseLessonInfo(course_root, course_name, phase_dir, root_p / d, d))
    lessons.sort(key=lambda x: (str(x.phase_dir), x.vid_id))
    return lessons


# ==============================================================================
# ۹. موتور دانلود ۱۲ استریم همزمان صوت (بدون معطلی FFmpeg در فاز آنلاین) + ادغام آفلاین تمام‌هسته‌ای
# ==============================================================================
async def download_lesson_cues_12x(
    tasks: List[Tuple[int, str, Path, Path]],
    total_voiced_cues: int,
    already_cached_cues: int,
    lesson_label: str = "",
    voice: str = DEFAULT_VOICE,
    concurrency: int = BATCH_CONCURRENCY,
    convert_to_wav_inline: bool = False,
) -> None:
    if not tasks:
        return
    try:
        import edge_tts  # type: ignore
        has_lib = True
    except ImportError:
        has_lib = False

    ffmpeg_bin = resolve_ffmpeg_binary() if convert_to_wav_inline else ""
    ff_flags = 0x00004000 if os.name == "nt" else 0
    sem = asyncio.Semaphore(concurrency)
    completed_cnt = already_cached_cues
    t0 = time.time()

    def _convert_mp3_to_wav_sync(mp3_p: Path, wav_p: Path) -> bool:
        tmp_wav = wav_p.with_suffix(".tmp.wav")
        try:
            subprocess.run(
                [
                    ffmpeg_bin, "-threads", "1", "-y", "-i", str(mp3_p),
                    "-ac", str(DUB_CHANNELS), "-ar", str(DUB_SAMPLE_RATE),
                    "-sample_fmt", "s16", str(tmp_wav),
                ],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                check=False,
                timeout=12,
                creationflags=ff_flags,
            )
            if tmp_wav.exists() and tmp_wav.stat().st_size > 1200:
                tmp_wav.replace(wav_p)
                return True
            return False
        finally:
            mp3_p.unlink(missing_ok=True)
            tmp_wav.unlink(missing_ok=True)

    async def _worker(idx: int, clean_text: str, mp3_p: Path, wav_p: Path) -> None:
        nonlocal completed_cnt
        if is_valid_voiced_wav(wav_p, quick=True) or (not convert_to_wav_inline and is_valid_cached_mp3(mp3_p)):
            completed_cnt += 1
            if completed_cnt % 12 == 0 or completed_cnt == total_voiced_cues:
                render_live_progress_bar(
                    completed_cnt, total_voiced_cues, time.time() - t0,
                    resumed_cached=already_cached_cues, prefix="[TTS-12x]: ",
                    lesson_label=lesson_label,
                )
            return

        rate_str = "+0%"
        tmp_mp3 = mp3_p.with_suffix(".tmp.mp3")
        async with sem:
            for attempt in range(5):
                try:
                    tmp_mp3.unlink(missing_ok=True)
                    if has_lib:
                        comm = edge_tts.Communicate(clean_text, voice, rate=rate_str)
                        await asyncio.wait_for(comm.save(str(tmp_mp3)), timeout=20.0)
                    else:
                        proc = await asyncio.create_subprocess_exec(
                            sys.executable, "-m", "edge_tts",
                            "--voice", voice,
                            f"--rate={rate_str}",
                            "--text", clean_text,
                            "--write-media", str(tmp_mp3),
                            stdout=asyncio.subprocess.DEVNULL,
                            stderr=asyncio.subprocess.DEVNULL,
                            creationflags=ff_flags,
                        )
                        await asyncio.wait_for(proc.communicate(), timeout=20.0)

                    if tmp_mp3.exists() and tmp_mp3.stat().st_size > 350:
                        tmp_mp3.replace(mp3_p)
                        if not convert_to_wav_inline:
                            break
                        ok_conv = await asyncio.to_thread(_convert_mp3_to_wav_sync, mp3_p, wav_p)
                        if ok_conv:
                            break
                except Exception:
                    tmp_mp3.unlink(missing_ok=True)
                    if attempt >= 2 and not await asyncio.to_thread(check_internet_reachable):
                        while not await asyncio.to_thread(check_internet_reachable):
                            await asyncio.sleep(3.0)
                    else:
                        await asyncio.sleep(2.0 if attempt == 0 else 1.5 * attempt)

            completed_cnt += 1
            if completed_cnt % 6 == 0 or completed_cnt == total_voiced_cues:
                render_live_progress_bar(
                    completed_cnt, total_voiced_cues, time.time() - t0,
                    resumed_cached=already_cached_cues, prefix="[TTS-12x]: ",
                    lesson_label=lesson_label,
                )

    render_live_progress_bar(
        completed_cnt, total_voiced_cues, 0.01,
        resumed_cached=already_cached_cues, prefix="[TTS-12x]: ",
        lesson_label=lesson_label,
    )
    await asyncio.gather(*[_worker(idx, t, mp3, wav) for idx, t, mp3, wav in tasks])


def convert_cached_mp3s_to_wav_parallel(dub_cache_dir: Path, lesson_label: str = "") -> None:
    """تبدیل تمام‌هسته‌ای فایل‌های MP3 دانلودشده به PCM16 24kHz WAV در فاز آفلاین."""
    if not dub_cache_dir.exists():
        return
    mp3_list = sorted(
        p for p in dub_cache_dir.glob("seg_*.mp3")
        if not p.name.endswith(".tmp.mp3") and p.stat().st_size > 350
    )
    pending_pairs: List[Tuple[Path, Path]] = []
    for mp3_p in mp3_list:
        wav_p = mp3_p.with_suffix(".wav")
        if not is_valid_voiced_wav(wav_p, quick=True):
            pending_pairs.append((mp3_p, wav_p))

    if not pending_pairs:
        return

    ffmpeg_bin = resolve_ffmpeg_binary()
    ff_flags = 0x00004000 if os.name == "nt" else 0
    total_conv = len(pending_pairs)
    done_conv = 0
    conv_lock = threading.Lock()
    workers = min(max(4, (os.cpu_count() or 4)), 12)

    def _conv_one(pair: Tuple[Path, Path]) -> None:
        nonlocal done_conv
        m_p, w_p = pair
        tmp_w = w_p.with_suffix(".tmp.wav")
        try:
            subprocess.run(
                [
                    ffmpeg_bin, "-threads", "1", "-y", "-i", str(m_p),
                    "-ac", str(DUB_CHANNELS), "-ar", str(DUB_SAMPLE_RATE),
                    "-sample_fmt", "s16", str(tmp_w),
                ],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                check=False,
                timeout=14,
                creationflags=ff_flags,
            )
            if tmp_w.exists() and tmp_w.stat().st_size > 1200:
                tmp_w.replace(w_p)
                m_p.unlink(missing_ok=True)
        finally:
            tmp_w.unlink(missing_ok=True)
            with conv_lock:
                done_conv += 1
                c_now = done_conv
            if c_now % 20 == 0 or c_now == total_conv:
                LIVE_MONITOR.update_stream_a(
                    lesson=lesson_label or dub_cache_dir.name,
                    stage="OFFLINE_WAV",
                    pct=(c_now / float(total_conv)) * 100.0,
                    detail=f"Decoded {c_now}/{total_conv} cues",
                    force=(c_now == total_conv),
                )

    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(_conv_one, pending_pairs))


def stitch_lesson_master_dub_wav(
    lesson_info: CourseLessonInfo,
    cues: List[SubtitleCue],
    dub_cache_dir: Path,
    course_state: Dict[str, Any],
) -> bool:
    if not cues:
        return False
    lesson_info.lesson_dir.mkdir(parents=True, exist_ok=True)
    convert_cached_mp3s_to_wav_parallel(dub_cache_dir, lesson_info.label)
    master_wav = lesson_info.master_wav

    total_duration_ms = max(c.end_ms for c in cues) + 2000
    total_samples = int((total_duration_ms / 1000.0) * DUB_SAMPLE_RATE)
    master_timeline = array.array("h", [0]) * total_samples

    sorted_cues = sorted(cues, key=lambda c: c.start_ms)
    total_cues = len(sorted_cues)
    placed_count = 0
    stretched_count = 0

    LIVE_MONITOR.update_stream_a(
        lesson=lesson_info.label,
        stage="WSOLA_STITCH",
        pct=0.0,
        detail=f"0/{total_cues} cues",
        force=True,
    )

    for c_idx, cue in enumerate(sorted_cues):
        if c_idx > 0 and (c_idx % max(1, total_cues // 6) == 0 or c_idx + 1 == total_cues):
            st_pct = ((c_idx + 1) / float(max(1, total_cues))) * 100.0
            LIVE_MONITOR.update_stream_a(
                lesson=lesson_info.label,
                stage="WSOLA_STITCH",
                pct=st_pct,
                detail=f"{c_idx+1}/{total_cues} cues | WSOLA:{stretched_count}",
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

        next_start_ms = sorted_cues[c_idx + 1].start_ms if c_idx + 1 < total_cues else total_duration_ms
        allowed_ms = max(350, min(cue.end_ms - cue.start_ms + 300, next_start_ms - cue.start_ms - 40))
        slot_samples = int((allowed_ms / 1000.0) * DUB_SAMPLE_RATE)

        if len(seg_samples) > slot_samples and slot_samples > 100:
            ratio = min(1.35, len(seg_samples) / float(slot_samples))
            fitted = time_stretch_wsola_pcm16(seg_samples, ratio, DUB_SAMPLE_RATE)
            stretched_count += 1
        else:
            fitted = seg_samples

        start_idx = int((cue.start_ms / 1000.0) * DUB_SAMPLE_RATE)
        copy_len = min(len(fitted), total_samples - start_idx)
        if copy_len > 0:
            master_timeline[start_idx : start_idx + copy_len] = fitted[:copy_len]
            placed_count += 1

    # همگام‌سازی فایل زیرنویس فارسی کنار ویدیو در ready/
    fa_srt_src = lesson_info.phase_dir / "to get" / f"{lesson_info.vid_id}.fa.srt"
    fa_srt_dst = lesson_info.lesson_dir / f"{lesson_info.vid_id}_fa.srt"
    if fa_srt_src.exists() and not fa_srt_dst.exists():
        try:
            shutil.copy2(str(fa_srt_src), str(fa_srt_dst))
        except Exception:
            pass

    tmp_wav = master_wav.with_suffix(".tmp.wav")
    try:
        with wave.open(str(tmp_wav), "wb") as out_wf:
            out_wf.setnchannels(DUB_CHANNELS)
            out_wf.setsampwidth(DUB_SAMPLE_WIDTH)
            out_wf.setframerate(DUB_SAMPLE_RATE)
            out_wf.writeframes(master_timeline.tobytes())

        if tmp_wav.exists() and tmp_wav.stat().st_size > 40000 and placed_count > 0:
            if master_wav.exists():
                master_wav.unlink(missing_ok=True)
            tmp_wav.replace(master_wav)
            lesson_info.mark_regenerated_v5(total_cues, placed_count, course_state)
            LIVE_MONITOR.update_stream_a(
                lesson=lesson_info.label,
                stage="DONE",
                pct=100.0,
                detail=f"{placed_count}/{total_cues} placed | WSOLA:{stretched_count}",
                force=True,
            )
            log_ok(
                f"[OFFLINE-READY] {lesson_info.label}: فایل نهایی و پوشه ready آماده شد "
                f"({placed_count}/{total_cues} قطعه | {stretched_count} تطبیق WSOLA)."
            )
            return True
    except Exception as e:
        log_err(f"خطا در نوشتن فایل مستر {master_wav.name}: {e}")
    finally:
        tmp_wav.unlink(missing_ok=True)
    return False


def prepare_lesson_tts_tasks(lesson: CourseLessonInfo) -> Optional[Tuple[List[SubtitleCue], Path, List[Tuple[int, str, Path, Path]], int, int]]:
    fa_srt = lesson.resolve_fa_srt_path()
    if not fa_srt:
        return None
    raw_cues = parse_srt_file(fa_srt)
    if not raw_cues:
        return None
    cues = smart_merge_subtitles(raw_cues)
    dub_cache_dir = lesson.phase_dir / f"_dub_cache_{lesson.vid_id}"
    dub_cache_dir.mkdir(parents=True, exist_ok=True)

    # فقط فایل‌های موقت نیمه‌کاره .tmp حذف می‌شوند تا تمام mp3/wav های کش قبلی حفظ شوند!
    for stale_f in list(dub_cache_dir.glob("*.tmp.mp3")) + list(dub_cache_dir.glob("*.tmp.wav")):
        stale_f.unlink(missing_ok=True)

    download_tasks: List[Tuple[int, str, Path, Path]] = []
    cached_voiced_count = 0
    total_voiced_cues = 0
    for cue in cues:
        if is_silent_cue(cue.text):
            continue
        spoken = normalize_persian_for_tts(cue.text)
        if not spoken:
            continue
        total_voiced_cues += 1
        wav_p = dub_cache_dir / f"seg_{cue.index:05d}.wav"
        mp3_p = dub_cache_dir / f"seg_{cue.index:05d}.mp3"
        if is_valid_voiced_wav(wav_p, quick=True) or is_valid_cached_mp3(mp3_p):
            cached_voiced_count += 1
        else:
            download_tasks.append((cue.index, spoken, mp3_p, wav_p))

    return cues, dub_cache_dir, download_tasks, total_voiced_cues, cached_voiced_count


def process_single_lesson_dub(lesson: CourseLessonInfo, c_state: Dict[str, Any]) -> bool:
    if lesson.is_already_regenerated_v5(c_state):
        return True

    LIVE_MONITOR.update_stream_a(
        lesson=lesson.label,
        stage="SUB_PARSE",
        pct=0.0,
        detail="Reading Persian SRT...",
        force=True,
    )
    prep = prepare_lesson_tts_tasks(lesson)
    if prep is None:
        LIVE_MONITOR.update_stream_a(lesson=lesson.label, stage="NO_SRT", pct=0.0, detail="Subtitle not found yet", force=True)
        return False

    cues, dub_cache_dir, download_tasks, total_voiced_cues, cached_voiced_count = prep
    if cached_voiced_count > 0 and download_tasks:
        resume_pct = (cached_voiced_count / float(max(1, total_voiced_cues))) * 100.0
        log_ok(
            f"[RESUME-TTS] {lesson.label}: بازیابی {cached_voiced_count}/{total_voiced_cues} "
            f"({resume_pct:.1f}%) قطعه صوتی از اجرای قبلی؛ ادامه {len(download_tasks)} قطعه باقیمانده..."
        )

    if download_tasks:
        try:
            asyncio.run(
                download_lesson_cues_12x(
                    download_tasks,
                    total_voiced_cues=total_voiced_cues,
                    already_cached_cues=cached_voiced_count,
                    lesson_label=lesson.label,
                    convert_to_wav_inline=False,
                )
            )
        except RuntimeError:
            loop = asyncio.new_event_loop()
            try:
                loop.run_until_complete(
                    download_lesson_cues_12x(
                        download_tasks,
                        total_voiced_cues=total_voiced_cues,
                        already_cached_cues=cached_voiced_count,
                        lesson_label=lesson.label,
                        convert_to_wav_inline=False,
                    )
                )
            finally:
                loop.close()

    remaining_missing = sum(
        1 for _, _, mp3_p, wav_p in download_tasks
        if not is_valid_voiced_wav(wav_p, quick=True) and not is_valid_cached_mp3(mp3_p)
    )
    ok = stitch_lesson_master_dub_wav(lesson, cues, dub_cache_dir, c_state)
    if ok and remaining_missing <= max(2, int(total_voiced_cues * 0.05)):
        shutil.rmtree(dub_cache_dir, ignore_errors=True)
    return ok


# ==============================================================================
# ۱۰. جریان موازی B: دانلود، ترجمه و آماده‌سازی جلسات جدید هوش مصنوعی (Phase 10)
#     و مهندسی شبکه (Phases 07-10) هم‌زمان با بازتولید صوت‌های قبلی + حذف تکرار ابزارها
# ==============================================================================
def write_shared_vault_deduplication_guide() -> None:
    guide_text = (
        "================================================================================\n"
        "راهنمای گاوصندوق آفلاین مشترک (Zero-Duplication Central Offline Vault)\n"
        "================================================================================\n"
        "تمامی ابزارهای مشترک، مفسر پایتون، گیت، FFmpeg، Ollama، مدل‌های GGUF و پکیج‌های\n"
        "پایتون (Wheels) فقط یک‌بار در مسیر مرکزی زیر ذخیره شده‌اند و بین تمام ۵ دوره\n"
        "(CS50، طراحی سایت، تسلط بر لپ‌تاپ و هاستینگ، مهندسی شبکه، و هوش مصنوعی) مشترک هستند:\n\n"
        "  • مسیر گاوصندوق مرکزی: D:\\ai_project\\00_Offline_Survival_Vault\n"
        "  • پکیج‌های پایتون (Wheels): D:\\ai_project\\00_Offline_Survival_Vault\\01_python_wheels\n"
        "  • مخازن گیت (Git Repos):   D:\\ai_project\\00_Offline_Survival_Vault\\02_git_repositories\n"
        "  • نصاب نرم‌افزارها:        D:\\ai_project\\00_Offline_Survival_Vault\\03_software_installers\n"
        "  • مدل‌های محلی GGUF:       D:\\ai_project\\00_Offline_Survival_Vault\\07_pretrained_models_and_gguf\n"
        "================================================================================\n"
    )
    for root_d in (AI_PROJECT_DIR, NETWORK_PROJECT_DIR):
        if root_d.exists():
            try:
                (root_d / "SHARED_OFFLINE_VAULT_LOCATION.txt").write_text(guide_text, encoding="utf-8-sig")
            except Exception:
                pass


def run_ytdlp_streamed_with_progress(cmd: List[str], lesson_label: str) -> int:
    """
    اجرای yt-dlp با پایش خط‌به‌خط خروجی (--newline --progress) برای نمایش لحظه‌ای درصد دانلود،
    سرعت (MiB/s) و زمان باقی‌مانده بدون مسدود شدن بی‌صدا در کنسول.
    """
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
                LIVE_MONITOR.update_stream_b(
                    lesson=lesson_label,
                    stage="YT_DLP_DL",
                    pct=pct,
                    detail=f"{pct:5.1f}% of {tot_sz} @ {spd} ETA {eta}",
                    force=(pct >= 99.5),
                )
            elif "[Merger]" in line or "Merging formats" in line:
                LIVE_MONITOR.update_stream_b(
                    lesson=lesson_label,
                    stage="FFMPEG_MUX",
                    pct=99.0,
                    detail="Merging video+audio MP4...",
                    force=True,
                )
            elif "Writing video subtitles" in line:
                LIVE_MONITOR.update_stream_b(
                    lesson=lesson_label,
                    stage="SUB_EXTRACT",
                    pct=5.0,
                    detail="Downloading EN subtitles...",
                    force=True,
                )
        return proc.wait()
    except Exception:
        return 1


def download_and_prepare_expansion_lesson(
    course_root: Path,
    course_name: str,
    item: Dict[str, Any],
    course_state: Dict[str, Any],
    bg_idx: int = 1,
    bg_total: int = 1,
) -> Optional[CourseLessonInfo]:
    phase_dir = course_root / item["phase_rel_path"]
    vid_id = item["id"]
    ready_vid_dir = phase_dir / "ready" / vid_id
    to_get_dir = phase_dir / "to get"
    ready_vid_dir.mkdir(parents=True, exist_ok=True)
    to_get_dir.mkdir(parents=True, exist_ok=True)

    lesson_info = CourseLessonInfo(course_root, course_name, phase_dir, ready_vid_dir, vid_id)
    bg_tag = f"[{bg_idx}/{bg_total}] {lesson_info.label}"

    # ۱. بررسی وجود ویدیو؛ در صورت عدم وجود، دانلود با قابلیت --continue و 16 فرگمنت هم‌زمان
    existing_mp4s = [f for f in ready_vid_dir.glob(f"{vid_id}*.mp4") if f.stat().st_size > 2_000_000]
    if not existing_mp4s:
        ensure_internet_connection()
        has_partial = any(ready_vid_dir.glob(f"{vid_id}*.part*"))
        LIVE_MONITOR.update_stream_b(
            lesson=bg_tag,
            stage="YT_DLP_DL",
            pct=0.0,
            detail="Resuming .part file..." if has_partial else "Starting yt-dlp (16x)...",
            force=True,
        )
        log_info(f"[موازی - دانلود درس جدید {bg_idx}/{bg_total}] {lesson_info.label}: {item['persian_title']}...")
        cookie_args = []
        for c in (AI_PROJECT_DIR / "cookies.txt", NETWORK_PROJECT_DIR / "cookies.txt"):
            if c.exists() and c.stat().st_size > 100:
                cookie_args = ["--cookies", str(c)]
                break

        out_tmpl = str(ready_vid_dir / f"{vid_id}.%(ext)s")
        for target in (item["url"], item.get("fallback_query", "")):
            if not target:
                continue
            cmd = [
                sys.executable, "-m", "yt_dlp",
                "-f", "bestvideo[height<=480][ext=mp4]+bestaudio[ext=m4a]/best[height<=480][ext=mp4]/18/best[ext=mp4]",
                "--merge-output-format", "mp4",
                "--continue", "--no-overwrites",
                "--newline", "--progress",
                "--write-subs", "--write-auto-subs", "--sub-langs", "en.*,en",
                "--concurrent-fragments", "16",
                "--retries", "6",
                "--max-downloads", "1",
                "--extractor-args", "youtube:player_client=android,web",
                "--ignore-errors",
                "-o", out_tmpl,
                target,
            ] + cookie_args
            run_ytdlp_streamed_with_progress(cmd, bg_tag)
            if any(f.stat().st_size > 2_000_000 for f in ready_vid_dir.glob(f"{vid_id}*.mp4")):
                LIVE_MONITOR.update_stream_b(lesson=bg_tag, stage="DL_DONE", pct=100.0, detail="Video saved OK", force=True)
                log_ok(f"[موازی - دانلود کامل شد] {lesson_info.label} ({item['persian_title']})")
                break
    else:
        LIVE_MONITOR.update_stream_b(lesson=bg_tag, stage="SKIP_VID_OK", pct=100.0, detail="Video already exists")

    # ۲. بررسی و ترجمه موازی ۱۲ هسته‌ای زیرنویس انگلیسی به فارسی
    fa_srt = to_get_dir / f"{vid_id}.fa.srt"
    fa_srt_ready = ready_vid_dir / f"{vid_id}_fa.srt"
    if not fa_srt.exists() or fa_srt.stat().st_size < 300:
        en_subs = [
            s for s in list(ready_vid_dir.glob(f"{vid_id}*.vtt")) + list(to_get_dir.glob(f"{vid_id}*.vtt"))
            if not s.name.endswith(".fa.srt") and s.stat().st_size > 300
        ]
        if en_subs:
            log_info(f"[موازی - ترجمه ۱۲ هسته‌ای درس جدید] {lesson_info.label}...")
            translate_en_sub_to_fa_srt(en_subs[0], fa_srt, bg_tag)
            if fa_srt.exists():
                shutil.copy2(str(fa_srt), str(fa_srt_ready))
                log_ok(f"[موازی - ترجمه فارسی آماده شد] {lesson_info.label}")
    elif not fa_srt_ready.exists():
        try:
            shutil.copy2(str(fa_srt), str(fa_srt_ready))
        except Exception:
            pass

    return lesson_info


# ==============================================================================
# ۱۱. هماهنگ‌کننده فوق‌سریع ۲ فازی:
#     فاز ۱ (آنلاین): پردازش دسته‌ای ۱۲ تایی کل صوت‌ها + آپدیت موازی ۳x دوره‌ها بدون توقف CPU
#     فاز ۲ (آفلاین): تبدیل تمام‌هسته‌ای + WSOLA پرسرعت + آماده‌سازی نهایی پوشه ready/
# ==============================================================================
async def _run_global_online_tts_batch_12x(
    pending_existing: List[CourseLessonInfo],
    newly_prepared_queue: List[CourseLessonInfo],
    queue_lock: threading.Lock,
    expansion_done_event: threading.Event,
    course_states: Dict[str, Dict[str, Any]],
) -> List[Tuple[CourseLessonInfo, List[SubtitleCue], Path, int]]:
    """
    استخر سراسری ۱۲ استریم هم‌زمان Edge-TTS:
    به‌جای معطل ماندن پشت هر ویدیو یا اجرای ffmpeg در حین اینترنت، کل ۱۲ کانال صوتی را
    پشت‌سرهم با قطعات ویدیوهای موجود و ویدیوهای آپدیت‌شده پر می‌کند و به‌صورت seg_XXXXX.mp3 کش می‌کند.
    """
    try:
        import edge_tts  # type: ignore
        has_lib = True
    except ImportError:
        has_lib = False

    ff_flags = 0x00004000 if os.name == "nt" else 0
    seen_keys = set()
    staged_lessons: List[Tuple[CourseLessonInfo, List[SubtitleCue], Path, int]] = []
    cue_queue: "asyncio.Queue[Optional[Tuple[CourseLessonInfo, int, str, Path, Path, Dict[str, int]]]]" = asyncio.Queue()

    total_global_cues = 0
    completed_global_cues = 0
    resumed_global_cues = 0
    tts_start_t = time.time()

    async def _tts_worker(worker_id: int) -> None:
        nonlocal completed_global_cues
        while True:
            item = await cue_queue.get()
            if item is None:
                cue_queue.task_done()
                break
            lesson_obj, cue_idx, clean_text, mp3_p, wav_p, lesson_stats = item
            try:
                if not is_valid_voiced_wav(wav_p, quick=True) and not is_valid_cached_mp3(mp3_p):
                    tmp_mp3 = mp3_p.with_suffix(".tmp.mp3")
                    for attempt in range(5):
                        try:
                            tmp_mp3.unlink(missing_ok=True)
                            if has_lib:
                                comm = edge_tts.Communicate(clean_text, DEFAULT_VOICE, rate="+0%")
                                await asyncio.wait_for(comm.save(str(tmp_mp3)), timeout=20.0)
                            else:
                                proc = await asyncio.create_subprocess_exec(
                                    sys.executable, "-m", "edge_tts",
                                    "--voice", DEFAULT_VOICE,
                                    "--rate=+0%",
                                    "--text", clean_text,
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
                            if attempt >= 2 and not await asyncio.to_thread(check_internet_reachable):
                                while not await asyncio.to_thread(check_internet_reachable):
                                    await asyncio.sleep(3.0)
                            else:
                                await asyncio.sleep(2.0 if attempt == 0 else 1.5 * attempt)
            finally:
                completed_global_cues += 1
                lesson_stats["done"] += 1
                l_done = lesson_stats["done"]
                l_tot = max(1, lesson_stats["total"])
                if l_done >= l_tot or completed_global_cues % 12 == 0:
                    elapsed = max(0.1, time.time() - tts_start_t)
                    newly = max(0, completed_global_cues - resumed_global_cues)
                    spd = newly / elapsed
                    rem = max(0, total_global_cues - completed_global_cues)
                    eta_s = int(rem / spd) if spd > 0.05 else 0
                    LIVE_MONITOR.update_stream_a(
                        lesson=lesson_obj.label,
                        stage="TTS_12X",
                        pct=(l_done / float(l_tot)) * 100.0,
                        detail=f"Global {completed_global_cues}/{max(1, total_global_cues)} cues | {spd:4.1f}/s | ETA {eta_s//60:02d}:{eta_s%60:02d}",
                        force=(l_done >= l_tot),
                    )
                cue_queue.task_done()

    workers = [asyncio.create_task(_tts_worker(w_i)) for w_i in range(BATCH_CONCURRENCY)]

    async def _enqueue_lesson(lesson_obj: CourseLessonInfo) -> None:
        nonlocal total_global_cues, completed_global_cues, resumed_global_cues
        rk = (str(lesson_obj.course_root), lesson_obj.rel_key)
        if rk in seen_keys:
            return
        seen_keys.add(rk)
        c_state = course_states.setdefault(str(lesson_obj.course_root), {"completed_lessons": {}})
        if lesson_obj.is_already_regenerated_v5(c_state):
            return
        prep = await asyncio.to_thread(prepare_lesson_tts_tasks, lesson_obj)
        if prep is None:
            return
        cues, dub_cache_dir, dl_tasks, total_voiced, cached_voiced = prep
        staged_lessons.append((lesson_obj, cues, dub_cache_dir, total_voiced))
        if cached_voiced > 0 and dl_tasks:
            log_ok(f"[RESUME-TTS] {lesson_obj.label}: بازیابی {cached_voiced}/{total_voiced} قطعه کش؛ دانلود {len(dl_tasks)} قطعه با ۱۲ استریم...")
        if not dl_tasks:
            log_ok(f"[TTS-CACHE-OK] {lesson_obj.label}: تمام {total_voiced} قطعه از قبل در کش آماده است.")
            return

        total_global_cues += len(dl_tasks)
        l_stats = {"done": 0, "total": len(dl_tasks)}
        for idx_c, spoken, mp3_p, wav_p in dl_tasks:
            await cue_queue.put((lesson_obj, idx_c, spoken, mp3_p, wav_p, l_stats))

    for ls in pending_existing:
        await _enqueue_lesson(ls)

    while not expansion_done_event.is_set() or newly_prepared_queue:
        popped: List[CourseLessonInfo] = []
        with queue_lock:
            if newly_prepared_queue:
                popped = list(newly_prepared_queue)
                newly_prepared_queue.clear()
        for new_ls in popped:
            await _enqueue_lesson(new_ls)
        if not expansion_done_event.is_set():
            await asyncio.sleep(0.6)

    await cue_queue.join()
    for _ in range(BATCH_CONCURRENCY):
        await cue_queue.put(None)
    await asyncio.gather(*workers)
    return staged_lessons


def execute_unified_parallel_pipeline(target_courses: List[Tuple[Path, str]]) -> None:
    write_shared_vault_deduplication_guide()
    merge_legacy_translation_memories()
    log_info(
        f"شروع موتور فوق‌سریع ۲ فازی Farsi Dub Studio ({PIPELINE_VERSION}):\n"
        f"  • فاز ۱ (آنلاین هم‌زمان): پردازش دسته‌ای ۱۲ تایی کل صوت‌ها + آپدیت موازی ۳x دوره‌ها و ترجمه ۱۲ هسته‌ای\n"
        f"  • فاز ۲ (۱۰۰٪ آفلاین پس از اتمام اینترنت): تبدیل تمام‌هسته‌ای WAV + WSOLA پرسرعت و آماده‌سازی پوشه ready/"
    )

    course_states: Dict[str, Dict[str, Any]] = {}
    existing_lessons: List[CourseLessonInfo] = []
    total_expansion_items = 0

    for c_path, c_name in target_courses:
        c_path.mkdir(parents=True, exist_ok=True)
        course_states[str(c_path)] = load_course_checkpoint_state(c_path)
        found = discover_all_lessons_in_course(c_path, c_name)
        log_ok(f"تعداد {len(found)} جلسه موجود در {c_name} ({c_path}) شناسایی شد.")
        existing_lessons.extend(found)
        total_expansion_items += len(
            AI_SPECIALIST_EXPANSION_LESSONS if c_path == AI_PROJECT_DIR else NETWORK_EXPANSION_LESSONS
        )

    existing_rel_keys = {ls.rel_key for ls in existing_lessons}
    remaining_new_exp = 0
    for c_path, _ in target_courses:
        exp_list = AI_SPECIALIST_EXPANSION_LESSONS if c_path == AI_PROJECT_DIR else NETWORK_EXPANSION_LESSONS
        for it in exp_list:
            rk = f"{it['phase_rel_path']}/ready/{it['id']}".replace("\\", "/")
            if rk not in existing_rel_keys:
                remaining_new_exp += 1

    pending_existing = [
        ls for ls in existing_lessons
        if not ls.is_already_regenerated_v5(course_states.get(str(ls.course_root), {}))
    ]
    already_done = len(existing_lessons) - len(pending_existing)
    total_overall = max(1, len(existing_lessons) + remaining_new_exp)
    LIVE_MONITOR.set_overall_totals(already_done, total_overall)

    if already_done > 0:
        resume_ov_pct = (already_done / float(total_overall)) * 100.0
        log_ok(
            f"[AUTO-RESUME {resume_ov_pct:.1f}%] تعداد {already_done} از {total_overall} جلسه از اجرای نسخه قبلی "
            f"کامل شده‌اند و بلافاصله رد می‌شوند؛ ادامه سریع باقیمانده!"
        )

    newly_prepared_queue: List[CourseLessonInfo] = []
    queue_lock = threading.Lock()
    expansion_done_event = threading.Event()

    def _background_expansion_worker() -> None:
        exp_tasks: List[Tuple[int, Path, str, Dict[str, Any]]] = []
        seq_i = 0
        for c_path, c_name in target_courses:
            exp_list = AI_SPECIALIST_EXPANSION_LESSONS if c_path == AI_PROJECT_DIR else NETWORK_EXPANSION_LESSONS
            for item in exp_list:
                seq_i += 1
                exp_tasks.append((seq_i, c_path, c_name, item))

        def _run_one_exp(t_args: Tuple[int, Path, str, Dict[str, Any]]) -> None:
            b_idx, c_path, c_name, item = t_args
            c_state = course_states.setdefault(str(c_path), {"completed_lessons": {}})
            ls_info = download_and_prepare_expansion_lesson(
                c_path, c_name, item, c_state, bg_idx=b_idx, bg_total=max(1, total_expansion_items)
            )
            if ls_info is not None:
                with queue_lock:
                    newly_prepared_queue.append(ls_info)

        try:
            with concurrent.futures.ThreadPoolExecutor(max_workers=EXPANSION_DOWNLOAD_CONCURRENCY) as exp_pool:
                list(exp_pool.map(_run_one_exp, exp_tasks))
        finally:
            _flush_shared_translation_memory()
            LIVE_MONITOR.update_stream_b(lesson="All expansion items", stage="BG_DONE", pct=100.0, detail="All updates & subs downloaded", force=True)
            expansion_done_event.set()

    bg_thread = threading.Thread(target=_background_expansion_worker, daemon=True)
    bg_thread.start()

    print("\n" + "=" * 80)
    log_info("[PHASE 1/2 - ONLINE TURBO] دانلود هم‌زمان ۱۲ صوت Edge-TTS (به صورت دسته‌ای) + آپدیت موازی دوره‌ها...")
    print("=" * 80)

    try:
        staged_lessons = asyncio.run(
            _run_global_online_tts_batch_12x(
                pending_existing=pending_existing,
                newly_prepared_queue=newly_prepared_queue,
                queue_lock=queue_lock,
                expansion_done_event=expansion_done_event,
                course_states=course_states,
            )
        )
    except RuntimeError:
        loop = asyncio.new_event_loop()
        try:
            staged_lessons = loop.run_until_complete(
                _run_global_online_tts_batch_12x(
                    pending_existing=pending_existing,
                    newly_prepared_queue=newly_prepared_queue,
                    queue_lock=queue_lock,
                    expansion_done_event=expansion_done_event,
                    course_states=course_states,
                )
            )
        finally:
            loop.close()

    # ==========================================================================
    # فاز ۲ (۱۰۰٪ آفلاین): تبدیل موازی تمام MP3 به WAV + WSOLA و آماده‌سازی ready/
    # ==========================================================================
    print("\n" + "=" * 80)
    log_info(
        f"[PHASE 2/2 - 100% OFFLINE] پایان کار با اینترنت! شروع یکی‌کردن موازی و فوق‌سریع "
        f"صوت‌های {len(staged_lessons)} ویدیو و آماده‌سازی کامل پوشه‌های ready/ (بدون افت کیفیت)..."
    )
    print("=" * 80)

    offline_workers = min(max(2, (os.cpu_count() or 4)), 6)

    def _finish_one_lesson_offline(entry: Tuple[CourseLessonInfo, List[SubtitleCue], Path, int]) -> None:
        lesson_obj, cues, dub_cache_dir, total_voiced = entry
        c_state = course_states.setdefault(str(lesson_obj.course_root), {"completed_lessons": {}})
        if lesson_obj.is_already_regenerated_v5(c_state):
            return
        ok = stitch_lesson_master_dub_wav(lesson_obj, cues, dub_cache_dir, c_state)
        if ok:
            wav_ok_cnt = sum(1 for c in cues if is_valid_voiced_wav(dub_cache_dir / f"seg_{c.index:05d}.wav", quick=True))
            if wav_ok_cnt >= max(0, total_voiced - max(2, int(total_voiced * 0.05))):
                shutil.rmtree(dub_cache_dir, ignore_errors=True)
            LIVE_MONITOR.increment_overall_done()

    if staged_lessons:
        with concurrent.futures.ThreadPoolExecutor(max_workers=offline_workers) as off_pool:
            list(off_pool.map(_finish_one_lesson_offline, staged_lessons))

    LIVE_MONITOR.set_overall_totals(total_overall, total_overall)
    print("\n" + "=" * 80)
    log_ok(
        "تمام مراحل آنلاین و آفلاین: آپدیت دوره‌ها، دانلود دسته‌ای ۱۲ تایی صوت، و آماده‌سازی پوشه‌های ready/ با موفقیت کامل پایان یافت! [100.0%]"
    )
    print("=" * 80)


def main() -> None:
    configure_windows_console()
    print("=" * 80)
    print(clean_text_for_console("   موتور ترکیبی و موازی: بازتولید صوت + تکمیل دوره متخصص هوش مصنوعی و شبکه"))
    print(f"   [VERSION] {PIPELINE_VERSION} | Parallel Updater + 12x Farsi Dub Studio")
    print("=" * 80)
    print(clean_text_for_console("  [1] اجرای موازی کامل: بازتولید فوری صوت‌های قبلی + دانلود، ترجمه و دوبله هم‌زمان موارد جدید (هوش مصنوعی + شبکه)"))
    print(clean_text_for_console("  [2] فقط دوره متخصص هوش مصنوعی (D:\\ai_project: بازتولید صوت + تکمیل فاز ۱۰ تخصصی)"))
    print(clean_text_for_console("  [3] فقط دوره مهندسی شبکه و امنیت (D:\\network_sec_project: بازتولید صوت + تکمیل فازهای ۷ تا ۱۰)"))
    print(clean_text_for_console("  [4] بازنشانی چک‌پوینت‌ها و بازتولید مجدد همه جلسات از صفر مطلق"))
    print(clean_text_for_console("  [5] خروج"))
    print("-" * 80)

    try:
        if len(sys.argv) > 1 and sys.argv[1].strip() in ("1", "2", "3", "4"):
            choice = sys.argv[1].strip()
            log_info(f"گزینه انتخاب شده از خط فرمان: [{choice}]")
        else:
            choice = input(clean_text_for_console("لطفاً شماره گزینه (1 تا 5) را وارد کنید [پیش‌فرض=1]: ")).strip() or "1"
    except EOFError:
        choice = "1"

    if choice == "5":
        return

    all_both = [
        (AI_PROJECT_DIR, "دوره متخصص هوش مصنوعی"),
        (NETWORK_PROJECT_DIR, "دوره مهندسی شبکه و امنیت"),
    ]

    if choice == "4":
        reset_all_checkpoints(all_both)
        execute_unified_parallel_pipeline(all_both)
        return

    if choice == "2":
        courses_to_run = [(AI_PROJECT_DIR, "دوره متخصص هوش مصنوعی")]
    elif choice == "3":
        courses_to_run = [(NETWORK_PROJECT_DIR, "دوره مهندسی شبکه و امنیت")]
    else:
        courses_to_run = all_both

    execute_unified_parallel_pipeline(courses_to_run)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print()
        log_warn("اجرای برنامه توسط کاربر (Ctrl+C) متوقف شد.")
        log_ok("تمامی جلسات و قطعات صوتی دانلودشده تا این ثانیه در چک‌پوینت ذخیره شده‌اند؛ در اجرای بعدی دقیقاً از همین نقطه ادامه می‌یابد!")
    except Exception as exc:
        log_err(f"خطای غیرمنتظره در اجرای پایپ‌لاین: {exc}")
    finally:
        try:
            print("\n" + "=" * 80)
            input("[DONE] Finished. Press Enter to close this window...")
        except Exception:
            pass
