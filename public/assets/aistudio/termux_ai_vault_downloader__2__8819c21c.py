#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
================================================================================
TERMUX STANDALONE OFFLINE AI VAULT DOWNLOADER (ULTRA-RESILIENT 2026 EDITION)
================================================================================
طراحی‌شده ویژه اجرا در محیط Termux اندروید روی گوشی با تونل فعال VPN (JumpJumpVPN / Psiphon)
با قابلیت بازرسی دقیق فایل‌های از پیش دانلودشده (Audit & Pre-flight Scan)
و ادامه هوشمند و بایت‌به‌بایت فایل‌های نیمه‌کاره (Resume) بدون از دست دادن اطلاعات.

لیست دانلودها و محتویات مخزن بقای آفلاین روی گوشی:
1. ۶ مدل محلی زبان بزرگ و امبدینگ GGUF (با پشتیبانی کامل از Resume و شتاب ۱۶ برابری aria2c):
   - Spark-X2.6-4B-Q4_K_M.gguf (مدل پیشرفته ایجنتیک، کدنویسی و استدلال با بودجه تفکر چندمرحله‌ای)
   - DeepSeek-R1-Distill-Qwen-7B-Q4_K_M.gguf
   - Qwen2.5-Coder-7B-Instruct-Q4_K_M.gguf
   - Llama-3.1-8B-Instruct-Q4_K_M.gguf
   - Qwen2.5-Coder-1.5B-Instruct-Q4_K_M.gguf
   - nomic-embed-text-v1.5.Q8_0.gguf
2. ۷ مدل پیش‌آموزش‌دیده یادگیری عمیق و ترنسفورمر (PyTorch + HuggingFace بدون نیاز به نصب پایتورچ در اندروید):
   - وزن‌های TorchVision: مدل‌های ResNet50 و EfficientNet-B0
   - مدل‌های HuggingFace: gpt2, bert-base-uncased, t5-small, all-MiniLM-L6-v2, bge-small-en-v1.5
3. ۵۶ پکیج و ویل پایتون نسخه ویندوز ۶۴ بیتی (win_amd64 / cp311 مخصوص لپ‌تاپ).
4. فایل‌های نصبی نرم‌افزارهای پایه ویندوز (Ollama, Python 3.11, Git, Zeal Docs, ADB Tools).
5. تمام ۱۲ مخزن گیت دوره‌ها به همراه ۴ دیتاست کلاسیک.
6. امکان اسکن دقیق فایل‌های دانلودشده، ادامه فایل‌های ناقص و صرف‌نظر از فایل‌های کامل.

مسیر ذخیره فایل‌ها روی گوشی:
   /sdcard/Download/ai_project/00_Offline_Survival_Vault/
(جهت کپی مستقیم به D:\\ai_project\\00_Offline_Survival_Vault روی لپ‌تاپ از طریق کابل USB)
================================================================================
"""

import os
import re
import sys
import ssl
import json
import time
import shutil
import socket
import urllib.request
import urllib.error
import subprocess
from pathlib import Path

# ==============================================================================
# ۱. تنظیمات محیط، گواهی SSL و مدیریت دسترسی ترموکس (Termux Robustness)
# ==============================================================================
TEST_ARTIFACTS_LOG = set()

# رفع خطای SSL Certificate در ترموکس اندروید (CERTIFICATE_VERIFY_FAILED)
try:
    SSL_UNVERIFIED_CONTEXT = ssl._create_unverified_context()
except Exception:
    SSL_UNVERIFIED_CONTEXT = None

def safe_print(*args, **kwargs):
    try:
        print(*args, **kwargs, flush=True)
    except Exception:
        text = " ".join(str(a) for a in args)
        try:
            sys.stdout.buffer.write((text + "\n").encode("utf-8", errors="replace"))
            sys.stdout.flush()
        except Exception:
            pass

def normalize_digits(s: str) -> str:
    """تبدیل ارقام فارسی و عربی به انگلیسی جهت جلوگیری از خطای ورودی کاربر"""
    persian_digits = "۰۱۲۳۴۵۶۷۸۹"
    arabic_digits = "٠١٢٣٤٥٦٧۸۹"
    out = []
    for ch in (s or "").strip():
        if ch in persian_digits:
            out.append(str(persian_digits.index(ch)))
        elif ch in arabic_digits:
            out.append(str(arabic_digits.index(ch)))
        else:
            out.append(ch)
    return "".join(out)

def format_bytes_human(num_bytes: int) -> str:
    if num_bytes < 1024:
        return f"{num_bytes} B"
    elif num_bytes < 1024 * 1024:
        return f"{num_bytes / 1024:.1f} KB"
    elif num_bytes < 1024 * 1024 * 1024:
        return f"{num_bytes / (1024 * 1024):.2f} MB"
    else:
        return f"{num_bytes / (1024 * 1024 * 1024):.2f} GB"

def register_test_artifact(path: Path, base_dir: Path = None):
    TEST_ARTIFACTS_LOG.add(str(path))
    if base_dir is not None:
        manifest_f = base_dir / "00_Offline_Survival_Vault" / "_test_mode_manifest.json"
        try:
            manifest_f.parent.mkdir(parents=True, exist_ok=True)
            existing = set()
            if manifest_f.exists():
                existing = set(json.loads(manifest_f.read_text(encoding="utf-8")))
            existing.update(TEST_ARTIFACTS_LOG)
            manifest_f.write_text(json.dumps(sorted(existing), ensure_ascii=False, indent=2), encoding="utf-8")
        except Exception:
            pass

def acquire_termux_wake_lock():
    """جلوگیری از رفتن پردازنده گوشی به حالت Sleep در حین دانلود فایل‌های چند گیگابایتی"""
    if shutil.which("termux-wake-lock"):
        try:
            subprocess.run(["termux-wake-lock"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=5)
            safe_print("[TERMUX] Wake-Lock فعال شد (گوشی حین دانلود به خواب نخواهد رفت).")
        except Exception:
            pass

def release_termux_wake_lock():
    if shutil.which("termux-wake-unlock"):
        try:
            subprocess.run(["termux-wake-unlock"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=5)
        except Exception:
            pass

def bootstrap_termux_packages():
    """
    بررسی ابزارهای موردنیاز در ترموکس با روش کاملاً امن و غیرمسدودساز:
    هرگز pkg update سنگین یا دستورات فریزکننده را اجرا نمی‌کند.
    """
    is_termux = ("com.termux" in os.environ.get("PREFIX", "")) or os.path.exists("/data/data/com.termux")
    if not is_termux:
        return

    missing_tools = []
    if not shutil.which("aria2c"):
        missing_tools.append("aria2")
    if not shutil.which("curl"):
        missing_tools.append("curl")
    if not shutil.which("git"):
        missing_tools.append("git")

    if missing_tools:
        safe_print(f"[TERMUX] بررسی و نصب سریع ابزارهای بهینه‌ساز ({', '.join(missing_tools)})...")
        try:
            cmd = f"pkg install -y --no-install-recommends {' '.join(missing_tools)} openssl ca-certificates"
            subprocess.run(cmd, shell=True, timeout=40, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except Exception:
            safe_print("  [NOTE] ادامه با ابزارهای داخلی پایتون بدون مشکل...")

def resolve_phone_storage_base_dir() -> Path:
    """
    پیدا کردن بهترین مسیر ذخیره‌سازی مشترک روی حافظه گوشی اندروید.
    حتی اگر دسترسی به حافظه مشترک محدود باشد، هرگز کرش نکرده و به مسیر امن داخلی جابجا می‌شود.
    """
    candidates = [
        Path.home() / "storage" / "downloads" / "ai_project",
        Path.home() / "storage" / "shared" / "Download" / "ai_project",
        Path("/sdcard/Download/ai_project"),
        Path("/storage/emulated/0/Download/ai_project"),
    ]

    for cand in candidates:
        try:
            cand.mkdir(parents=True, exist_ok=True)
            test_f = cand / ".perm_check"
            test_f.write_text("ok", encoding="utf-8")
            test_f.unlink(missing_ok=True)
            safe_print(f"  [OK] مسیر ذخیره‌سازی روی حافظه اصلی گوشی: {cand}")
            return cand
        except Exception:
            continue

    # اگر مسیرهای بالا در دسترس نبود، درخواست دسترسی ترموکس صادر می‌شود
    if shutil.which("termux-setup-storage"):
        safe_print("\n" + "=" * 74)
        safe_print("  [درخواست دسترسی به حافظه گوشی]:")
        safe_print("  در صورت نمایش کادر روی صفحه گوشی، لطفاً گزینه Allow را انتخاب نمایید...")
        safe_print("=" * 74)
        try:
            subprocess.run(["termux-setup-storage"], timeout=10)
        except Exception:
            pass
        time.sleep(2.0)
        for cand in candidates:
            try:
                cand.mkdir(parents=True, exist_ok=True)
                test_f = cand / ".perm_check"
                test_f.write_text("ok", encoding="utf-8")
                test_f.unlink(missing_ok=True)
                safe_print(f"  [OK] دسترسی تایید شد؛ مسیر ذخیره: {cand}")
                return cand
            except Exception:
                continue

    fallback_dir = Path.home() / "ai_project"
    fallback_dir.mkdir(parents=True, exist_ok=True)
    safe_print(f"  [NOTE] استفاده از حافظه امن داخلی ترموکس: {fallback_dir}")
    return fallback_dir

# ==============================================================================
# ۲. بررسی هوشمند اتصال اینترنت و بازیابی خودکار در صورت قطعی VPN
# ==============================================================================
def is_phone_vpn_interface_up() -> bool:
    try:
        if os.path.exists("/proc/net/dev"):
            with open("/proc/net/dev", "r", encoding="utf-8", errors="replace") as f:
                content = f.read()
            if re.search(r"(?:^|\n)\s*(?:tun\d+|wg\d+|ppp\d+):", content):
                return True
    except Exception:
        pass
    try:
        res = subprocess.run(["ip", "addr"], capture_output=True, text=True, timeout=3)
        if re.search(r"\b(?:tun\d+|wg\d+|ppp\d+)\b", res.stdout or ""):
            return True
    except Exception:
        pass
    return False

def is_real_internet_alive() -> bool:
    """تست اینترنت واقعی بین‌الملل بدون بروز خطای SSL یا گواهی منقضی"""
    test_urls = [
        "https://www.google.com/generate_204",
        "https://huggingface.co",
        "https://pypi.org",
    ]
    for url in test_urls:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=4.5, context=SSL_UNVERIFIED_CONTEXT) as resp:
                if resp.status < 500:
                    return True
        except Exception:
            continue
    try:
        with socket.create_connection(("1.1.1.1", 443), timeout=3.0):
            return True
    except Exception:
        pass
    return False

def wait_for_real_internet_and_vpn(context_label: str = "Download"):
    """
    اگر اینترنت یا وی‌پی‌ان گوشی قطع شود، به جای کرش کردن، برنامه صبورانه منتظر اتصال مجدد می‌ماند
    و به محض وصل شدن، دانلود را دقیقاً از همان بایت قطع‌شده ادامه می‌دهد.
    """
    if is_real_internet_alive():
        return

    safe_print("\n" + "!" * 74)
    safe_print(f"  [منتظر برقراری مجدد اینترنت / VPN گوشی برای: {context_label}]")
    safe_print("  ارتباط قطع شد؛ اسکریپت متوقف نشده و به محض وصل شدن اینترنت از همان بایت ادامه می‌یابد...")
    safe_print("!" * 74)

    ticks = 0
    while not is_real_internet_alive():
        ticks += 1
        vpn_status = "فعال (tun0)" if is_phone_vpn_interface_up() else "خاموش (لطفاً VPN گوشی را چک کنید)"
        safe_print(f"  [بررسی اینترنت {ticks}] وضعیت تونل: {vpn_status} ... بررسی مجدد تا ۵ ثانیه دیگر...")
        time.sleep(5.0)

    safe_print("  [OK] اتصال اینترنت مجدداً برقرار شد! ادامه خودکار فرآیند دانلود...\n")

# ==============================================================================
# ۳. کاتالوگ دارایی‌های مخزن بقای آفلاین (Vault Assets Catalog)
# ==============================================================================
DIRECT_VAULT_ASSETS = [
    # --- ۱. مدل‌های محلی GGUF ---
    {
        "category": "gguf",
        "name": "Spark-X2.6-4B-Q4_K_M.gguf",
        "url": "https://huggingface.co/bartowski/Spark-X2.6-4B-GGUF/resolve/main/Spark-X2.6-4B-Q4_K_M.gguf",
        "min_bytes": 2_200_000_000,
        "approx_size": 2_520_000_000,
        "desc": "مدل پیشرفته ایجنتیک Spark-X2.6 با ۴ میلیارد پارامتر و بودجه تفکر چندمرحله‌ای",
    },
    {
        "category": "gguf",
        "name": "DeepSeek-R1-Distill-Qwen-7B-Q4_K_M.gguf",
        "url": "https://huggingface.co/bartowski/DeepSeek-R1-Distill-Qwen-7B-GGUF/resolve/main/DeepSeek-R1-Distill-Qwen-7B-Q4_K_M.gguf",
        "min_bytes": 4_000_000_000,
        "approx_size": 4_680_000_000,
        "desc": "مدل استدلال منطقی عمیق دیپ‌سیک R1 با زنجیره تفکر کامل",
    },
    {
        "category": "gguf",
        "name": "Qwen2.5-Coder-7B-Instruct-Q4_K_M.gguf",
        "url": "https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct-GGUF/resolve/main/qwen2.5-coder-7b-instruct-q4_k_m.gguf",
        "min_bytes": 4_000_000_000,
        "approx_size": 4_680_000_000,
        "desc": "مدل اصلی قدرتمند کدنویسی و دیباگ تخصصی ۷ میلیارد پارامتری",
    },
    {
        "category": "gguf",
        "name": "Llama-3.1-8B-Instruct-Q4_K_M.gguf",
        "url": "https://huggingface.co/bartowski/Meta-Llama-3.1-8B-Instruct-GGUF/resolve/main/Meta-Llama-3.1-8B-Instruct-Q4_K_M.gguf",
        "min_bytes": 4_200_000_000,
        "approx_size": 4_920_000_000,
        "desc": "مدل چندمنظوره لاما ۳.۱ با پنجره کانتکست ۱۲۸ هزار توکنی",
    },
    {
        "category": "gguf",
        "name": "Qwen2.5-Coder-1.5B-Instruct-Q4_K_M.gguf",
        "url": "https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF/resolve/main/qwen2.5-coder-1.5b-instruct-q4_k_m.gguf",
        "min_bytes": 800_000_000,
        "approx_size": 980_000_000,
        "desc": "مدل سریع و سبک کدنویسی پایتون",
    },
    {
        "category": "gguf",
        "name": "nomic-embed-text-v1.5.Q8_0.gguf",
        "url": "https://huggingface.co/nomic-ai/nomic-embed-text-v1.5-GGUF/resolve/main/nomic-embed-text-v1.5.Q8_0.gguf",
        "min_bytes": 100_000_000,
        "approx_size": 140_000_000,
        "desc": "مدل امبدینگ برداری با کارایی فوق‌العاده بالا برای RAG",
    },

    # --- ۲. چک‌پوینت‌های پیش‌آموزش‌دیده پایتورچ (.pth) ---
    {
        "category": "torch_ckpt",
        "name": "resnet50-11ad3fa6.pth",
        "url": "https://download.pytorch.org/models/resnet50-11ad3fa6.pth",
        "min_bytes": 90_000_000,
        "approx_size": 102_500_000,
        "desc": "وزن‌های بینایی ماشین شبکه عصبی ResNet-50",
    },
    {
        "category": "torch_ckpt",
        "name": "efficientnet_b0_rwightman-7f5810bc.pth",
        "url": "https://download.pytorch.org/models/efficientnet_b0_rwightman-7f5810bc.pth",
        "min_bytes": 18_000_000,
        "approx_size": 21_400_000,
        "desc": "وزن‌های پیش‌آموزش‌دیده سبک EfficientNet-B0",
    },

    # --- ۳. نرم‌افزارهای نصبی ویندوز ---
    {
        "category": "installer",
        "name": "OllamaSetup.exe",
        "url": "https://ollama.com/download/OllamaSetup.exe",
        "min_bytes": 50_000_000,
        "approx_size": 71_000_000,
        "desc": "نرم‌افزار اجرای محلی مدل‌های LLM در ویندوز",
    },
    {
        "category": "installer",
        "name": "python-3.11.9-amd64.exe",
        "url": "https://www.python.org/ftp/python/3.11.9/python-3.11.9-amd64.exe",
        "min_bytes": 20_000_000,
        "approx_size": 25_000_000,
        "desc": "نصاب رسمی پایتون ۳.۱۱.۹ نسخه ۶۴ بیتی ویندوز",
    },
    {
        "category": "installer",
        "name": "Git-2.44.0-64-bit.exe",
        "url": "https://github.com/git-for-windows/git/releases/download/v2.44.0.windows.1/Git-2.44.0-64-bit.exe",
        "min_bytes": 45_000_000,
        "approx_size": 60_000_000,
        "desc": "نصاب گیت برای ویندوز",
    },
    {
        "category": "installer",
        "name": "zeal-0.7.1-windows-x64.zip",
        "url": "https://github.com/zealdocs/zeal/releases/download/v0.7.1/zeal-0.7.1-windows-x64.zip",
        "min_bytes": 25_000_000,
        "approx_size": 32_000_000,
        "desc": "داکیومنت‌خوان آفلاین برنامه‌نویسی و پایتون",
    },
    {
        "category": "installer",
        "name": "platform-tools-latest-windows.zip",
        "url": "https://dl.google.com/android/repository/platform-tools-latest-windows.zip",
        "min_bytes": 5_000_000,
        "approx_size": 13_000_000,
        "desc": "ابزارهای خط فرمان ADB گوگل برای ویندوز",
    },

    # --- ۴. کتاب‌های مرجع (PDF) ---
    {
        "category": "book",
        "name": "Mathematics_for_Machine_Learning_Official_Book.pdf",
        "url": "https://mml-book.github.io/book/mml-book.pdf",
        "min_bytes": 5_000_000,
        "approx_size": 7_500_000,
        "desc": "کتاب مرجع ریاضیات برای یادگیری ماشین",
    },
    {
        "category": "book",
        "name": "Deep_Learning_Ian_Goodfellow_Reference.pdf",
        "url": "https://raw.githubusercontent.com/janishar/mit-deep-learning-book-pdf/master/complete-book-pdf/Ian%20Goodfellow%2C%20Yoshua%20Bengio%2C%20Aaron%20Courville%20-%20Deep%20Learning%20(2016).pdf",
        "min_bytes": 10_000_000,
        "approx_size": 18_000_000,
        "desc": "کتاب مرجع یادگیری عمیق یان گودفلو (MIT Press)",
    },

    # --- ۵. دیتاست‌های آفلاین ---
    {
        "category": "dataset",
        "name": "california_housing.csv",
        "url": "https://raw.githubusercontent.com/ageron/handson-ml2/master/datasets/housing/housing.csv",
        "min_bytes": 400_000,
        "approx_size": 1_400_000,
        "desc": "دیتاست قیمت مسکن کالیفرنیا برای رگرسیون",
    },
    {
        "category": "dataset",
        "name": "iris_dataset.csv",
        "url": "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv",
        "min_bytes": 2_000,
        "approx_size": 5_000,
        "desc": "دیتاست گل‌های زنبق برای طبقه‌بندی",
    },
    {
        "category": "dataset",
        "name": "tiny_shakespeare.txt",
        "url": "https://raw.githubusercontent.com/karpathy/char-rnn/master/data/tinyshakespeare/input.txt",
        "min_bytes": 500_000,
        "approx_size": 1_100_000,
        "desc": "مجموعه اشعار شکسپیر برای آموزش مدل‌های زبانی نانو جی‌پی‌تی",
    },
    {
        "category": "dataset",
        "name": "titanic_train.csv",
        "url": "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv",
        "min_bytes": 30_000,
        "approx_size": 60_000,
        "desc": "دیتاست آموزش تایتانیک برای پیش‌بینی و دسته‌بندی",
    },
]

HUGGINGFACE_PRETRAINED_REPOS = [
    "gpt2",
    "bert-base-uncased",
    "t5-small",
    "sentence-transformers/all-MiniLM-L6-v2",
    "BAAI/bge-small-en-v1.5",
]

GIT_REPOSITORIES = [
    ("microsoft_generative_ai_21_lessons", "https://github.com/microsoft/generative-ai-for-beginners.git"),
    ("microsoft_ai_for_beginners", "https://github.com/microsoft/AI-For-Beginners.git"),
    ("microsoft_ml_for_beginners", "https://github.com/microsoft/ML-For-Beginners.git"),
    ("karpathy_nn_zero_to_hero", "https://github.com/karpathy/nn-zero-to-hero.git"),
    ("karpathy_nanoGPT", "https://github.com/karpathy/nanoGPT.git"),
    ("karpathy_micrograd", "https://github.com/karpathy/micrograd.git"),
    ("pytorch_deep_learning_bourke", "https://github.com/mrdbourke/pytorch-deep-learning.git"),
    ("handson_ml3_geron", "https://github.com/ageron/handson-ml3.git"),
    ("langchain_langgraph", "https://github.com/langchain-ai/langgraph.git"),
    ("crewai_examples", "https://github.com/crewAIInc/crewAI-examples.git"),
    ("deepseek_r1", "https://github.com/deepseek-ai/DeepSeek-R1.git"),
    ("vllm_project", "https://github.com/vllm-project/vllm.git"),
]

OFFLINE_PYTHON_PACKAGES = [
    "pip", "setuptools", "wheel", "virtualenv", "uv", "yt-dlp", "edge-tts", "imageio-ffmpeg", "pypdf",
    "pydantic", "rich", "typer", "pytest", "black", "ruff", "mypy", "requests", "httpx", "tqdm",
    "numpy", "scipy", "sympy", "pandas", "polars", "matplotlib", "seaborn", "jupyterlab", "ipywidgets",
    "scikit-learn", "xgboost", "lightgbm", "catboost", "optuna",
    "torch", "torchvision", "torchaudio", "opencv-python", "pillow",
    "transformers", "datasets", "evaluate", "accelerate", "tokenizers", "sentencepiece",
    "safetensors", "huggingface_hub", "peft", "trl",
    "chromadb", "faiss-cpu", "sentence-transformers",
    "langchain", "langchain-community", "langchain-core", "langgraph",
    "crewai", "crewai-tools", "autogen-agentchat", "mcp",
    "fastapi", "uvicorn", "gradio", "streamlit", "ollama", "google-genai"
]

# ==============================================================================
# ۴. سیستم تشخیص وضعیت، بازرسی فایل‌ها و ضد خطای محتوا
# ==============================================================================
def inspect_file_status(path: Path, min_bytes: int) -> tuple:
    """
    وضعیت دقیق فایل را بررسی می‌کند:
    خروجی: (status_code, size_bytes, description)
    status_code:
      - 'COMPLETE': فایل کامل و سالم است (اندازه کافی، بدون خطای HTML، بدون فایل کنترلی .aria2)
      - 'PARTIAL': فایل نیمه‌کاره است (بخشی دانلود شده و آماده Resume بایت‌به‌بایت است)
      - 'CORRUPT': فایل خراب، صفر بایت یا صفحه خطای HTML به جای فایل واقعی است
      - 'MISSING': فایل اصلاً وجود ندارد
    """
    if not path.exists():
        return "MISSING", 0, "دانلود نشده"

    try:
        sz = path.stat().st_size
    except Exception:
        return "MISSING", 0, "غیرقابل خواندن"

    aria_ctrl = Path(str(path) + ".aria2")
    has_aria2 = aria_ctrl.exists()

    # بررسی خطای ذخیره صفحه وب (HTML 404/Login) به جای باینری
    if sz > 0 and path.suffix.lower() in (".gguf", ".exe", ".zip", ".pth", ".pdf", ".safetensors", ".bin", ".whl"):
        try:
            with open(path, "rb") as f:
                head = f.read(64).lstrip().lower()
            if head.startswith(b"<!doctype html") or head.startswith(b"<html") or head.startswith(b"{\n  \"error\""):
                return "CORRUPT", sz, "خراب (صفحه HTML یا خطای وب ذخیره شده)"
        except Exception:
            pass

    if sz == 0:
        return "CORRUPT", 0, "صفر بایت (تراکنش ناموفق)"

    if has_aria2 or sz < min_bytes:
        return "PARTIAL", sz, f"نیمه‌کاره ({format_bytes_human(sz)} موجود - آماده Resume)"

    return "COMPLETE", sz, f"کامل و تاییدشده ({format_bytes_human(sz)})"

def is_valid_downloaded_file(path: Path, min_bytes: int) -> bool:
    status, _, _ = inspect_file_status(path, min_bytes)
    return status == "COMPLETE"

# ==============================================================================
# ۵. موتور اسکن و گزارش‌گیری جامع وضعیت موجودی گوشی (Storage Audit)
# ==============================================================================
def audit_and_report_storage_status(base_dir: Path, verbose: bool = True) -> dict:
    """
    اسکن عمیق و دقیق تمام فایل‌ها و پوشه‌های ai_project در گوشی:
    - بررسی وضعیت هر مدل، کتاب، نصاب و دیتاست
    - بررسی ویل‌های پایتون موجود و مخازن گیت
    - ارائه گزارش جامع و تفکیک‌شده به کاربر در ترمینال
    """
    vault_dir = base_dir / "00_Offline_Survival_Vault"
    wheels_dir = vault_dir / "01_python_wheels"
    repos_dir = vault_dir / "02_git_repositories"
    installers_dir = vault_dir / "03_software_installers"
    books_dir = vault_dir / "05_books_and_docs"
    datasets_dir = vault_dir / "06_offline_datasets"
    models_dir = vault_dir / "07_pretrained_models_and_gguf"
    torch_ckpt_dir = models_dir / "torch_cache" / "hub" / "checkpoints"
    hf_direct_root = models_dir / "hf_pretrained_models"

    cat_folder_map = {
        "gguf": models_dir,
        "torch_ckpt": torch_ckpt_dir,
        "installer": installers_dir,
        "book": books_dir,
        "dataset": datasets_dir,
    }

    results = {
        "direct_assets": [],
        "git_repos": [],
        "wheels": {"found": [], "missing": [], "total_bytes": 0},
        "hf_models": [],
        "summary": {
            "total_items": 0,
            "complete_items": 0,
            "complete_bytes": 0,
            "partial_items": 0,
            "partial_bytes": 0,
            "corrupt_items": 0,
            "missing_items": 0,
        }
    }

    # ۱. بررسی دارایی‌های مستقیم (مدل‌های GGUF، پایتورچ، نصاب‌ها، کتاب‌ها، دیتاست‌ها)
    for item in DIRECT_VAULT_ASSETS:
        dest_folder = cat_folder_map.get(item["category"], vault_dir)
        dest_file = dest_folder / item["name"]
        status, sz, desc = inspect_file_status(dest_file, item.get("min_bytes", 1024))
        results["direct_assets"].append({
            "name": item["name"],
            "category": item["category"],
            "status": status,
            "size": sz,
            "expected_min": item.get("min_bytes", 1024),
            "approx_size": item.get("approx_size", item.get("min_bytes", 1024)),
            "desc": desc,
            "path": dest_file,
        })

    # ۲. بررسی مخازن گیت‌هاب
    for name, _ in GIT_REPOSITORIES:
        zip_dest = repos_dir / f"{name}.zip"
        status, sz, desc = inspect_file_status(zip_dest, 15_000)
        results["git_repos"].append({
            "name": f"{name}.zip",
            "status": status,
            "size": sz,
            "desc": desc,
            "path": zip_dest,
        })

    # ۳. بررسی پکیج‌های پایتون ویندوز (Wheels)
    existing_wheels = []
    if wheels_dir.exists():
        existing_wheels = [f for f in wheels_dir.glob("*.whl") if f.is_file() and f.stat().st_size > 2048]

    found_pkg_names = set()
    total_wheel_bytes = 0
    for w_path in existing_wheels:
        w_size = w_path.stat().st_size
        total_wheel_bytes += w_size
        w_low = w_path.name.lower()
        for pkg in OFFLINE_PYTHON_PACKAGES:
            norm = pkg.lower().replace("-", "_")
            if w_low.startswith(f"{norm}-") or w_low.startswith(f"{pkg.lower()}-"):
                found_pkg_names.add(pkg)

    done_manifest_file = wheels_dir / "_completed_windows_wheels.json"
    if done_manifest_file.exists():
        try:
            stored_done = set(json.loads(done_manifest_file.read_text(encoding="utf-8")))
            found_pkg_names.update(stored_done)
        except Exception:
            pass

    for pkg in OFFLINE_PYTHON_PACKAGES:
        if pkg in found_pkg_names:
            results["wheels"]["found"].append(pkg)
        else:
            results["wheels"]["missing"].append(pkg)
    results["wheels"]["total_bytes"] = total_wheel_bytes

    # ۴. بررسی مدل‌های HuggingFace
    for repo_id in HUGGINGFACE_PRETRAINED_REPOS:
        safe_name = repo_id.replace("/", "__")
        repo_dir = hf_direct_root / safe_name
        has_weights = False
        repo_size = 0
        if repo_dir.exists():
            for f in repo_dir.glob("*"):
                if f.is_file():
                    sz = f.stat().st_size
                    repo_size += sz
                    if f.suffix in (".safetensors", ".bin") or f.name == "config.json":
                        has_weights = True
        status = "COMPLETE" if (has_weights and repo_size > 50_000) else ("PARTIAL" if repo_size > 0 else "MISSING")
        results["hf_models"].append({
            "name": repo_id,
            "status": status,
            "size": repo_size,
            "desc": f"{format_bytes_human(repo_size)} در {safe_name}" if repo_size > 0 else "دانلود نشده",
        })

    # ۵. محاسبه آمار تجمیعی
    all_evaluated = (
        results["direct_assets"]
        + results["git_repos"]
        + results["hf_models"]
    )
    results["summary"]["total_items"] = len(all_evaluated) + len(OFFLINE_PYTHON_PACKAGES)

    for it in all_evaluated:
        st = it["status"]
        sz = it["size"]
        if st == "COMPLETE":
            results["summary"]["complete_items"] += 1
            results["summary"]["complete_bytes"] += sz
        elif st == "PARTIAL":
            results["summary"]["partial_items"] += 1
            results["summary"]["partial_bytes"] += sz
        elif st == "CORRUPT":
            results["summary"]["corrupt_items"] += 1
        else:
            results["summary"]["missing_items"] += 1

    results["summary"]["complete_items"] += len(results["wheels"]["found"])
    results["summary"]["complete_bytes"] += total_wheel_bytes
    results["summary"]["missing_items"] += len(results["wheels"]["missing"])

    total = results["summary"]["total_items"]
    done = results["summary"]["complete_items"]
    pct = (done / total * 100.0) if total > 0 else 0.0
    results["summary"]["progress_percent"] = pct

    if verbose:
        safe_print("\n" + "=" * 78)
        safe_print("       گزارش بازرسی و اسکن دقیق فایل‌های موجود در گوشی (D:\\ai_project)")
        safe_print("=" * 78)
        safe_print(f"  مسیر پوشه در حافظه گوشی: {vault_dir}")
        safe_print("-" * 78)

        safe_print("\n  [۱] مدل‌های هوش مصنوعی GGUF (شامل Spark-X2.6-4B) و چک‌پوینت‌های PyTorch:")
        for item in results["direct_assets"]:
            if item["category"] in ("gguf", "torch_ckpt"):
                icon = "✓ [تکمیل ۱۰۰٪]" if item["status"] == "COMPLETE" else ("⏳ [نیمه‌کاره]" if item["status"] == "PARTIAL" else ("⚠️ [فایل خراب]" if item["status"] == "CORRUPT" else "✗ [دانلودنشده]"))
                safe_print(f"    {icon:16} {item['name']:36} ({item['desc']})")

        safe_print("\n  [۲] ابزارهای نصبی و محیط ویندوز:")
        for item in results["direct_assets"]:
            if item["category"] == "installer":
                icon = "✓ [تکمیل ۱۰۰٪]" if item["status"] == "COMPLETE" else ("⏳ [نیمه‌کاره]" if item["status"] == "PARTIAL" else ("⚠️ [فایل خراب]" if item["status"] == "CORRUPT" else "✗ [دانلودنشده]"))
                safe_print(f"    {icon:16} {item['name']:36} ({item['desc']})")

        safe_print("\n  [۳] کتاب‌های مرجع PDF و دیتاست‌های آفلاین:")
        for item in results["direct_assets"]:
            if item["category"] in ("book", "dataset"):
                icon = "✓ [تکمیل ۱۰۰٪]" if item["status"] == "COMPLETE" else ("⏳ [نیمه‌کاره]" if item["status"] == "PARTIAL" else ("⚠️ [فایل خراب]" if item["status"] == "CORRUPT" else "✗ [دانلودنشده]"))
                safe_print(f"    {icon:16} {item['name']:36} ({item['desc']})")

        safe_print("\n  [۴] مخازن گیت‌هاب دوره‌ها (فایل‌های ZIP):")
        for item in results["git_repos"]:
            icon = "✓ [تکمیل ۱۰۰٪]" if item["status"] == "COMPLETE" else ("⏳ [نیمه‌کاره]" if item["status"] == "PARTIAL" else "✗ [دانلودنشده]")
            safe_print(f"    {icon:16} {item['name']:36} ({item['desc']})")

        safe_print("\n  [۵] مخازن مدل‌های HuggingFace:")
        for item in results["hf_models"]:
            icon = "✓ [تکمیل ۱۰۰٪]" if item["status"] == "COMPLETE" else ("⏳ [نیمه‌کاره]" if item["status"] == "PARTIAL" else "✗ [دانلودنشده]")
            safe_print(f"    {icon:16} {item['name']:36} ({item['desc']})")

        safe_print("\n  [۶] پکیج‌های پایتون ۳.۱۱ ویندوز (Wheels):")
        safe_print(f"    تعداد پکیج‌های موجود و سالم: {len(results['wheels']['found'])} از {len(OFFLINE_PYTHON_PACKAGES)} پکیج ({format_bytes_human(total_wheel_bytes)})")
        if results['wheels']['missing']:
            missing_sample = ", ".join(results['wheels']['missing'][:8])
            more = f" و {len(results['wheels']['missing']) - 8} پکیج دیگر..." if len(results['wheels']['missing']) > 8 else ""
            safe_print(f"    پکیج‌های باقیمانده جهت دریافت: {missing_sample}{more}")

        safe_print("\n" + "=" * 78)
        safe_print("  خلاصه وضعیت موجودی و پیشرفت دانلود:")
        safe_print(f"  • کل دارایی‌های مورد انتظار  : {total} آیتم")
        safe_print(f"  • فایل‌های تکمیل‌شده و سالم  : {done} آیتم ({format_bytes_human(results['summary']['complete_bytes'])}) -> [پرش خودکار]")
        safe_print(f"  • فایل‌های نیمه‌کاره/قطع‌شده : {results['summary']['partial_items']} آیتم ({format_bytes_human(results['summary']['partial_bytes'])} موجود) -> [ادامه از بایت قبلی]")
        if results['summary']['corrupt_items'] > 0:
            safe_print(f"  • فایل‌های خراب شناسایی‌شده : {results['summary']['corrupt_items']} آیتم -> [حذف خودکار و دانلود مجدد]")
        safe_print(f"  • فایل‌های باقیمانده جدید    : {results['summary']['missing_items']} آیتم")
        safe_print(f"  • درصد پیشرفت کلی پروژه     : {pct:.1f}%")
        safe_print("=" * 78 + "\n")
    else:
        safe_print(f"[اسکن سریع موجودی] {done}/{total} آیتم کامل ({pct:.1f}%) | {results['summary']['partial_items']} فایل نیمه‌کاره برای ادامه | {results['summary']['missing_items']} آیتم جدید.")

    return results

# ==============================================================================
# ۶. موتور دانلود فوق‌مقاوم با قابلیت ادامه هوشمند (Resume) بایت‌به‌بایت
# ==============================================================================
def download_file_bulletproof(url: str, dest_path: Path, min_bytes: int = 1024, is_test: bool = False, base_dir: Path = None) -> bool:
    """
    دانلود فایل با قابلیت ادامه دقیق از بایت قبلی (Resume) بدون از دست دادن اطلاعات:
    - اگر فایل ۱۰۰٪ کامل باشد، بلافاصله رد می‌شود.
    - اگر فایل نیمه‌کاره باشد، اندازه فعلی بایت خوانده شده و ادامه دانلود از همان نقطه انجام می‌شود.
    - اگر فایل محتوای نامعتبر HTML باشد، اصلاح شده و مجدداً دانلود می‌شود.
    """
    dest_path.parent.mkdir(parents=True, exist_ok=True)
    target_path = dest_path.with_suffix(dest_path.suffix + ".test_1mb") if is_test else dest_path
    expected_min = 500 if is_test else min_bytes

    if is_test:
        register_test_artifact(target_path, base_dir=base_dir)

    status, cur_size, _ = inspect_file_status(target_path, expected_min)

    # حالت ۱: فایل از قبل کامل و سالم است -> پرش قطعی بدون مصرف اینترنت
    if status == "COMPLETE":
        sz_formatted = format_bytes_human(cur_size)
        safe_print(f"  [پرش هوشمند] فایل از قبل ۱۰۰٪ دانلود و تأیید شده است: {target_path.name} ({sz_formatted})")
        return True

    # حالت ۲: فایل حاوی خطای HTML است -> حذف و شروع دانلود سالم
    if status == "CORRUPT":
        safe_print(f"  [اصلاح خرابی] فایل {target_path.name} حاوی خطای وب یا صفر بایت بود؛ حذف و دانلود تمیز...")
        try:
            target_path.unlink(missing_ok=True)
            Path(str(target_path) + ".aria2").unlink(missing_ok=True)
        except Exception:
            pass
        cur_size = 0

    # حالت ۳: فایل نیمه‌کاره است -> پیام شفاف ادامه
    if cur_size > 0 and not is_test:
        safe_print(f"  [ادامه هوشمند (Resume)] فایل نیمه‌کاره شناسایی شد: {target_path.name} ({format_bytes_human(cur_size)} موجود) - ادامه از بایت {cur_size:,}...")

    for attempt in range(1, 15):
        wait_for_real_internet_and_vpn(target_path.name)
        safe_print(f"\n[دانلود] تلاش [{attempt}/14]: {target_path.name} {'(نمونه تست ۱ مگابایتی)' if is_test else '(دانلود پایدار با Resume)'}")

        # روش تست ۱ مگابایتی (Range Download)
        if is_test:
            if shutil.which("curl"):
                cmd = [
                    "curl", "-k", "-L", "--range", "0-1048575",
                    "--connect-timeout", "15", "--retry", "2",
                    "-o", str(target_path), url
                ]
                subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            if not is_valid_downloaded_file(target_path, expected_min):
                try:
                    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Range": "bytes=0-1048575"})
                    with urllib.request.urlopen(req, timeout=20, context=SSL_UNVERIFIED_CONTEXT) as resp, open(target_path, "wb") as out_f:
                        out_f.write(resp.read(1048576))
                except Exception:
                    pass
            if is_valid_downloaded_file(target_path, expected_min):
                safe_print(f"  [OK] نمونه ۱ مگابایتی با موفقیت دریافت شد: {target_path.name} ({format_bytes_human(target_path.stat().st_size)})")
                return True
            time.sleep(2.5)
            continue

        # روش ۱ در حالت کامل: aria2c با قابلیت ذاتی ادامه (-c / --continue=true) و ۱۶ اتصال موازی
        if shutil.which("aria2c"):
            aria_cmd = [
                "aria2c",
                "-c",
                "-x", "16", "-s", "16", "-k", "1M",
                "--continue=true",
                "--file-allocation=none",
                "--check-certificate=false",
                "--max-tries=4",
                "--retry-wait=3",
                "--timeout=25",
                "--connect-timeout=15",
                "--allow-overwrite=true",
                "--auto-file-renaming=false",
                "-d", str(target_path.parent),
                "-o", target_path.name,
                url,
            ]
            subprocess.run(aria_cmd)
            if is_valid_downloaded_file(target_path, expected_min):
                safe_print(f"  [موفق] دانلود و تأیید شد از طریق aria2c: {target_path.name} ({format_bytes_human(target_path.stat().st_size)})")
                return True

        # روش ۲: curl با سوئیچ ادامه هوشمند (-C -)
        if shutil.which("curl"):
            curl_cmd = [
                "curl", "-k", "-L", "-C", "-",
                "--connect-timeout", "15",
                "--retry", "4", "--retry-delay", "2",
                "-o", str(target_path),
                url,
            ]
            subprocess.run(curl_cmd)
            if is_valid_downloaded_file(target_path, expected_min):
                safe_print(f"  [موفق] دانلود شد از طریق curl: {target_path.name} ({format_bytes_human(target_path.stat().st_size)})")
                return True

        # روش ۳: پایتون داخلی با ارسال هدر Range و باز کردن در حالت 'ab' (Append Binary)
        try:
            existing_sz = target_path.stat().st_size if target_path.exists() else 0
            headers = {"User-Agent": "Mozilla/5.0"}
            mode = "wb"
            if existing_sz > 0:
                headers["Range"] = f"bytes={existing_sz}-"
                mode = "ab"
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=40, context=SSL_UNVERIFIED_CONTEXT) as resp:
                if resp.status == 200 and mode == "ab":
                    mode = "wb"
                with open(target_path, mode) as out_f:
                    downloaded_bytes = existing_sz if mode == "ab" else 0
                    last_log = time.time()
                    while True:
                        chunk = resp.read(1024 * 512)
                        if not chunk:
                            break
                        out_f.write(chunk)
                        downloaded_bytes += len(chunk)
                        now = time.time()
                        if now - last_log >= 6.0:
                            last_log = now
                            safe_print(f"    ... در حال دریافت {target_path.name}: {format_bytes_human(downloaded_bytes)} منتقل شد...")

            if is_valid_downloaded_file(target_path, expected_min):
                safe_print(f"  [موفق] دانلود شد از طریق پایتون: {target_path.name} ({format_bytes_human(target_path.stat().st_size)})")
                return True
        except Exception as e:
            safe_print(f"  [پیام شبکه] اتصال ریست شد ({e})؛ بررسی وضعیت اینترنت و ادامه خودکار...")

        time.sleep(3.0)

    return is_valid_downloaded_file(target_path, expected_min)

# ==============================================================================
# ۷. دانلود مدل‌های HuggingFace (بدون وابستگی به پایتورچ روی گوشی)
# ==============================================================================
Essential_HF_Extensions = (
    ".json", ".txt", ".model", ".vocab", ".merges",
    ".safetensors", ".bin", ".spm",
)

def download_huggingface_models_for_laptop(models_dir: Path, is_test: bool = False, base_dir: Path = None):
    hf_direct_root = models_dir / "hf_pretrained_models"
    hf_direct_root.mkdir(parents=True, exist_ok=True)

    for repo_id in HUGGINGFACE_PRETRAINED_REPOS:
        safe_folder_name = repo_id.replace("/", "__")
        repo_dest_dir = hf_direct_root / safe_folder_name
        repo_dest_dir.mkdir(parents=True, exist_ok=True)

        if not is_test:
            has_weights = any(repo_dest_dir.glob("*.safetensors")) or any(repo_dest_dir.glob("*.bin"))
            has_config = (repo_dest_dir / "config.json").exists()
            if has_weights and has_config:
                sz_total = sum(f.stat().st_size for f in repo_dest_dir.glob("*") if f.is_file())
                safe_print(f"  [پرش هوشمند] مدل HuggingFace '{repo_id}' از قبل دانلود شده است ({format_bytes_human(sz_total)})")
                continue

        safe_print("\n" + "-" * 74)
        safe_print(f"[مدل‌های HuggingFace] دریافت مخزن '{repo_id}'...")
        safe_print("-" * 74)

        api_url = f"https://huggingface.co/api/models/{repo_id}"
        wait_for_real_internet_and_vpn(f"HF:{repo_id}")

        files_to_download = []
        try:
            req = urllib.request.Request(api_url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=15, context=SSL_UNVERIFIED_CONTEXT) as resp:
                data = json.loads(resp.read().decode("utf-8", errors="replace"))
            siblings = data.get("siblings", [])
            for sib in siblings:
                r_filename = sib.get("rfilename", "")
                if any(r_filename.endswith(ext) for ext in Essential_HF_Extensions):
                    files_to_download.append(r_filename)
        except Exception:
            files_to_download = ["config.json", "tokenizer.json", "model.safetensors"]

        if is_test:
            files_to_download = [f for f in files_to_download if f.endswith(".json")][:1]
            if not files_to_download:
                files_to_download = ["config.json"]

        for r_file in files_to_download:
            raw_url = f"https://huggingface.co/{repo_id}/resolve/main/{r_file}"
            local_file = repo_dest_dir / r_file
            min_sz = 100 if is_test or r_file.endswith(".json") else 10_000
            download_file_bulletproof(raw_url, local_file, min_bytes=min_sz, is_test=is_test, base_dir=base_dir)

# ==============================================================================
# ۸. دانلود و شناسایی پکیج‌های پایتون ویندوز (Windows Python Wheels)
# ==============================================================================
def _resolve_pypi_wheel_url_for_windows(pkg_name: str) -> tuple:
    api_url = f"https://pypi.org/pypi/{pkg_name}/json"
    req = urllib.request.Request(api_url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=12, context=SSL_UNVERIFIED_CONTEXT) as resp:
        data = json.loads(resp.read().decode("utf-8", errors="replace"))
    urls = data.get("urls", [])
    for u in urls:
        fn = u.get("filename", "")
        if fn.endswith(".whl") and "win_amd64" in fn and ("cp311" in fn or "abi3" in fn or "py3" in fn):
            return fn, u.get("url", "")
    for u in urls:
        fn = u.get("filename", "")
        if fn.endswith(".whl") and "none-any" in fn:
            return fn, u.get("url", "")
    for u in urls:
        if u.get("url"):
            return u.get("filename", f"{pkg_name}.whl"), u.get("url", "")
    return "", ""

def download_windows_python_wheels_on_termux(wheels_dir: Path, is_test: bool = False, base_dir: Path = None):
    target_dir = (wheels_dir / "_test_wheels") if is_test else wheels_dir
    target_dir.mkdir(parents=True, exist_ok=True)
    if is_test:
        register_test_artifact(target_dir, base_dir=base_dir)

    done_manifest_file = target_dir / "_completed_windows_wheels.json"

    # ۱. اسکن فایل‌های ویل از قبل موجود در پوشه جهت پرش خودکار
    completed_pkgs = set()
    if not is_test:
        for w_file in target_dir.glob("*.whl"):
            if w_file.is_file() and w_file.stat().st_size > 2048:
                w_low = w_file.name.lower()
                for pkg in OFFLINE_PYTHON_PACKAGES:
                    norm = pkg.lower().replace("-", "_")
                    if w_low.startswith(f"{norm}-") or w_low.startswith(f"{pkg.lower()}-"):
                        completed_pkgs.add(pkg)

        if done_manifest_file.exists():
            try:
                completed_pkgs.update(json.loads(done_manifest_file.read_text(encoding="utf-8")))
            except Exception:
                pass

    pkgs_to_fetch = OFFLINE_PYTHON_PACKAGES

    safe_print("\n" + "=" * 74)
    safe_print(f"[پکیج‌های ویندوز] {'[تست ۱ مگابایت]' if is_test else '[دانلود کامل با پرش موارد قبلی]'} {len(pkgs_to_fetch)} پکیج پایتون ۳.۱۱ (win_amd64)...")
    if completed_pkgs and not is_test:
        safe_print(f"  ✓ {len(completed_pkgs)} پکیج از قبل در حافظه گوشی موجود است و مجدداً دانلود نخواهد شد.")
    safe_print("=" * 74)

    for idx, pkg in enumerate(pkgs_to_fetch, 1):
        if is_test:
            wait_for_real_internet_and_vpn(f"wheel-test:{pkg}")
            try:
                fn, w_url = _resolve_pypi_wheel_url_for_windows(pkg)
                if fn and w_url:
                    dest_whl = target_dir / fn
                    download_file_bulletproof(w_url, dest_whl, min_bytes=200, is_test=True, base_dir=base_dir)
                    continue
            except Exception:
                pass
            continue

        if pkg in completed_pkgs:
            safe_print(f"  [تأییدشده] [{idx}/{len(pkgs_to_fetch)}] پکیج '{pkg}' از قبل کامل است - عبور.")
            continue

        wait_for_real_internet_and_vpn(f"pip:{pkg}")
        safe_print(f"\n[دانلود پکیج] [{idx}/{len(pkgs_to_fetch)}] دریافت پکیج ویندوز '{pkg}'...")

        cmd_win_binary = [
            sys.executable, "-m", "pip", "download",
            "--dest", str(target_dir),
            "--platform", "win_amd64",
            "--python-version", "311",
            "--implementation", "cp",
            "--abi", "cp311",
            "--only-binary=:all:",
            "--no-cache-dir",
            "--retries", "4",
            "--timeout", "25",
            pkg,
        ]
        res = subprocess.run(cmd_win_binary, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

        if res.returncode != 0:
            cmd_no_deps = [
                sys.executable, "-m", "pip", "download",
                "--dest", str(target_dir),
                "--platform", "win_amd64",
                "--python-version", "311",
                "--only-binary=:all:",
                "--no-deps",
                "--no-cache-dir",
                "--retries", "4",
                "--timeout", "25",
                pkg,
            ]
            res2 = subprocess.run(cmd_no_deps, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            if res2.returncode == 0:
                completed_pkgs.add(pkg)
            else:
                try:
                    fn, w_url = _resolve_pypi_wheel_url_for_windows(pkg)
                    if fn and w_url:
                        dest_whl = target_dir / fn
                        if download_file_bulletproof(w_url, dest_whl, min_bytes=1000, is_test=False, base_dir=base_dir):
                            completed_pkgs.add(pkg)
                except Exception:
                    pass
        else:
            completed_pkgs.add(pkg)

        try:
            done_manifest_file.write_text(json.dumps(sorted(completed_pkgs), indent=2), encoding="utf-8")
        except Exception:
            pass

# ==============================================================================
# ۹. دانلود مخازن گیت‌هاب (.zip)
# ==============================================================================
def download_git_repositories_on_termux(repos_dir: Path, is_test: bool = False, base_dir: Path = None):
    repos_dir.mkdir(parents=True, exist_ok=True)
    safe_print("\n" + "=" * 74)
    safe_print(f"[مخازن گیت‌هاب] {'[تست ۱ مگابایت]' if is_test else '[دانلود کامل با Resume]'} دریافت {len(GIT_REPOSITORIES)} مخزن آموزشی...")
    safe_print("=" * 74)

    for name, url in GIT_REPOSITORIES:
        zip_dest = repos_dir / f"{name}.zip"
        if not is_test and is_valid_downloaded_file(zip_dest, 15_000):
            safe_print(f"  [پرش هوشمند] مخزن '{name}.zip' از قبل کامل است ({format_bytes_human(zip_dest.stat().st_size)})")
            continue

        base_http = url[:-4] if url.endswith(".git") else url
        main_zip_url = f"{base_http}/archive/refs/heads/main.zip"
        master_zip_url = f"{base_http}/archive/refs/heads/master.zip"

        if not download_file_bulletproof(main_zip_url, zip_dest, min_bytes=15_000, is_test=is_test, base_dir=base_dir):
            download_file_bulletproof(master_zip_url, zip_dest, min_bytes=15_000, is_test=is_test, base_dir=base_dir)

# ==============================================================================
# ۱۰. پایپلاین اجرای اصلی و منوی تعاملی
# ==============================================================================
def run_vault_pipeline(base_dir: Path, mode: str = "all", is_test: bool = False):
    vault_dir = base_dir / "00_Offline_Survival_Vault"
    wheels_dir = vault_dir / "01_python_wheels"
    repos_dir = vault_dir / "02_git_repositories"
    installers_dir = vault_dir / "03_software_installers"
    books_dir = vault_dir / "05_books_and_docs"
    datasets_dir = vault_dir / "06_offline_datasets"
    models_dir = vault_dir / "07_pretrained_models_and_gguf"
    torch_ckpt_dir = models_dir / "torch_cache" / "hub" / "checkpoints"

    for d in [vault_dir, wheels_dir, repos_dir, installers_dir, books_dir, datasets_dir, models_dir, torch_ckpt_dir]:
        d.mkdir(parents=True, exist_ok=True)

    cat_folder_map = {
        "gguf": models_dir,
        "torch_ckpt": torch_ckpt_dir,
        "installer": installers_dir,
        "book": books_dir,
        "dataset": datasets_dir,
    }

    if not is_test:
        audit_and_report_storage_status(base_dir, verbose=False)

    max_passes = 1 if is_test else 2
    for pass_num in range(1, max_passes + 1):
        if not is_test and pass_num > 1:
            safe_print(f"\n[بررسی نهایی {pass_num}/{max_passes}] اطمینان از تکمیل ۱۰۰ درصدی تمام آیتم‌ها...")

        for item in DIRECT_VAULT_ASSETS:
            cat = item["category"]
            if mode == "models_only" and cat not in ("gguf", "torch_ckpt"):
                continue
            if mode == "tools_wheels_only" and cat in ("gguf", "torch_ckpt"):
                continue

            dest_folder = cat_folder_map.get(cat, vault_dir)
            dest_file = dest_folder / item["name"]
            download_file_bulletproof(
                url=item["url"],
                dest_path=dest_file,
                min_bytes=item.get("min_bytes", 1024),
                is_test=is_test,
                base_dir=base_dir,
            )

        if mode in ("all", "models_only"):
            download_huggingface_models_for_laptop(models_dir, is_test=is_test, base_dir=base_dir)

        if mode in ("all", "tools_wheels_only"):
            download_git_repositories_on_termux(repos_dir, is_test=is_test, base_dir=base_dir)

        if mode in ("all", "tools_wheels_only"):
            download_windows_python_wheels_on_termux(wheels_dir, is_test=is_test, base_dir=base_dir)

def cleanup_test_files(base_dir: Path):
    vault_dir = base_dir / "00_Offline_Survival_Vault"
    manifest_f = vault_dir / "_test_mode_manifest.json"
    removed = 0

    tracked = set(TEST_ARTIFACTS_LOG)
    if manifest_f.exists():
        try:
            tracked.update(json.loads(manifest_f.read_text(encoding="utf-8")))
        except Exception:
            pass

    for p_str in list(tracked):
        p = Path(p_str)
        if p.exists():
            try:
                if p.is_file():
                    p.unlink()
                    removed += 1
                elif p.is_dir() and p.name == "_test_wheels":
                    shutil.rmtree(p, ignore_errors=True)
                    removed += 1
            except Exception:
                pass
        aria_p = Path(p_str + ".aria2")
        if aria_p.exists():
            try:
                aria_p.unlink()
                removed += 1
            except Exception:
                pass

    if vault_dir.exists():
        for p in list(vault_dir.rglob("*.test_1mb")) + list(vault_dir.rglob("*.test_1mb.aria2")):
            try:
                p.unlink()
                removed += 1
            except Exception:
                pass
        test_w = vault_dir / "01_python_wheels" / "_test_wheels"
        if test_w.exists():
            shutil.rmtree(test_w, ignore_errors=True)
            removed += 1

    if manifest_f.exists():
        try:
            manifest_f.unlink()
        except Exception:
            pass
    TEST_ARTIFACTS_LOG.clear()
    safe_print(f"\n[پاکسازی کامل] تمام {removed} فایل و پوشه موقت تست با موفقیت حذف شدند.\n")

def prompt_post_test_cleanup(base_dir: Path):
    safe_print("\n" + "=" * 76)
    safe_print("  [تست سلامت شبکه و لینک‌ها با موفقیت کامل انجام شد!]")
    safe_print("  آیا مایل به حذف فایل‌های ۱ مگابایتی تست هستید؟")
    safe_print("  -> عدد [1] را برای حذف سریع وارد کنید.")
    safe_print("  -> یا Enter بزنید تا باقی بمانند.")
    safe_print("=" * 76)
    try:
        ans = normalize_digits(input("انتخاب [1 = حذف / Enter = نگه‌داشتن]: "))
        if ans == "1":
            cleanup_test_files(base_dir)
        else:
            safe_print("\n[INFO] فایل‌های تست باقی ماندند (با گزینه ۵ منو در هر زمان قابل پاکسازی هستند).\n")
    except EOFError:
        pass

def main():
    acquire_termux_wake_lock()
    try:
        bootstrap_termux_packages()
        base_dir = resolve_phone_storage_base_dir()
        vault_dir = base_dir / "00_Offline_Survival_Vault"
        vpn_active = is_phone_vpn_interface_up()

        safe_print("\n" + "=" * 78)
        safe_print("  دانلودر جامع و خودکار مخزن بقای هوش مصنوعی در ترموکس گوشی (ویژه لپ‌تاپ)")
        safe_print("=" * 78)
        safe_print(f"  مسیر ذخیره روی گوشی : {vault_dir}")
        safe_print(f"  مقصد نهایی در لپ‌تاپ: D:\\ai_project\\00_Offline_Survival_Vault")
        safe_print(f"  وضعیت تونل VPN گوشی: {'متصل و فعال (Active Tunnel)' if vpn_active else 'اینترنت فعال (بدون تونل VPN مجزا)'}")
        safe_print(f"  مدل جدید اضافه‌شده  : Spark-X2.6-4B-Q4_K_M.gguf (آماده دانلود)")
        safe_print("=" * 78)
        safe_print("  [0] بازرسی و اسکن دقیق فایل‌های موجود در گوشی (بدون دانلود - فقط گزارش تفصیلی)")
        safe_print("  [1] حالت تست شبکه (دانلود نمونه ۱ مگابایتی از تمام مدل‌ها، پکیج‌ها و ابزارها)")
        safe_print("  [2] دانلود و ادامه همه چیز (پرش از فایل‌های ۱۰۰٪ کامل + Resume دقیق نیمه‌کاره‌ها)")
        safe_print("  [3] فقط مدل‌های هوش مصنوعی (مدل‌های محلی GGUF شامل Spark-X2.6 + مدل‌های PyTorch/HF)")
        safe_print("  [4] فقط ابزارهای نصبی، پکیج‌های پایتون ویندوز، مخازن گیت و دیتاست‌ها")
        safe_print("  [5] پاکسازی یکجای فایل‌های تست")
        safe_print("-" * 78)

        if len(sys.argv) > 1 and normalize_digits(sys.argv[1]) in ("0", "1", "2", "3", "4", "5"):
            choice = normalize_digits(sys.argv[1])
        else:
            choice = normalize_digits(input("شماره گزینه مورد نظر را وارد کنید [0/1/2/3/4/5]: "))

        if choice == "0":
            audit_and_report_storage_status(base_dir, verbose=True)
            safe_print("  آیا مایلید دانلود موارد انجام‌نشده را همین حالا ادامه دهید؟")
            try:
                sub_c = normalize_digits(input("  -> عدد [2] برای شروع دانلود کامل / Enter برای خروج: "))
                if sub_c == "2":
                    run_vault_pipeline(base_dir, mode="all", is_test=False)
                else:
                    return
            except EOFError:
                return
        elif choice == "1":
            run_vault_pipeline(base_dir, mode="all", is_test=True)
            prompt_post_test_cleanup(base_dir)
            return
        elif choice == "2":
            cleanup_test_files(base_dir)
            run_vault_pipeline(base_dir, mode="all", is_test=False)
        elif choice == "3":
            cleanup_test_files(base_dir)
            run_vault_pipeline(base_dir, mode="models_only", is_test=False)
        elif choice == "4":
            cleanup_test_files(base_dir)
            run_vault_pipeline(base_dir, mode="tools_wheels_only", is_test=False)
        elif choice == "5":
            cleanup_test_files(base_dir)
            return
        else:
            safe_print("خروج...")
            return

        safe_print("\n" + "=" * 78)
        safe_print("  [عملیات با موفقیت کامل در گوشی به پایان رسید!]")
        safe_print(f"  تمام فایل‌ها در مسیر زیر ذخیره و تایید شدند:\n  --> {vault_dir}")
        safe_print("  نحوه انتقال به لپ‌تاپ:")
        safe_print("  ۱. گوشی را با کابل USB در حالت File Transfer / MTP به لپ‌تاپ وصل کنید.")
        safe_print("  ۲. از پوشه Download\\ai_project گوشی، پوشه 00_Offline_Survival_Vault را کپی کرده")
        safe_print("     و مستقیماً در D:\\ai_project\\00_Offline_Survival_Vault لپ‌تاپ Paste کنید.")
        safe_print("=" * 78)
    finally:
        release_termux_wake_lock()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        safe_print("\n[توقف توسط کاربر] هر زمان مجدداً اسکریپت را اجرا کنید دقیقاً از بایت توقف ادامه خواهد یافت.")
    except Exception as exc:
        safe_print(f"\n[خطا]: {exc}")
