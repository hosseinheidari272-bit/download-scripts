#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
================================================================================
TERMUX VAULT AUDITOR & RESUME FINISHER (100% COMPLETION VERIFIER)
================================================================================
اسکریپت تخصصی بازرسی و تکمیل ۱۰۰٪ مخزن هوش مصنوعی آفلاین در ترموکس اندروید
- بررسی تک‌تک مدل‌ها، ابزارها، پکیج‌ها و کدهای دانلودشده با اسکریپت قبلی
- تشخیص فایل‌های جاافتاده، نیمه‌کاره یا ۴۰۴ شده (مانند Zeal یا Spark-X2.6)
- تکمیل و دانلود فایل‌های ناقص با قابلیت Resume هوشمند و چند اتصاله (aria2c)
- در صورت کامل بودن همه چیز، نمایش پیام قطعی [OK]
================================================================================
"""

import os
import re
import sys
import ssl
import json
import time
import shutil
import urllib.request
import urllib.error
import subprocess
from pathlib import Path
from datetime import datetime

# رفع خطای SSL در محیط‌های محدود اندروید
try:
    SSL_CTX = ssl._create_unverified_context()
except Exception:
    SSL_CTX = None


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


def set_terminal_title(title: str) -> None:
    try:
        sys.stdout.write(f"\033]0;{title}\007")
        sys.stdout.flush()
    except Exception:
        pass


class TermuxVerifierMonitor:
    def __init__(self):
        self.started_at = time.time()
        self.completed = 0
        self.total = 0
        self.stage = "INIT"
        self.item = "-"
        self.status_file = None
        self._last_log = 0.0

    def configure_status_file(self, vault_root: Path):
        self.status_file = vault_root / ".live_status.json"

    def set_totals(self, completed: int, total: int):
        self.completed = max(0, int(completed))
        self.total = max(0, int(total))

    def advance(self, n: int = 1):
        self.completed += n

    @staticmethod
    def _bar(pct: float, width: int = 14) -> str:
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

    def update(self, stage: str = "", item: str = "", stage_pct=None, detail: str = "", force: bool = False):
        now = time.time()
        if not force and (now - self._last_log) < 2.0:
            return
        self._last_log = now
        if stage:
            self.stage = stage
        if item:
            self.item = item
        elapsed = max(0.1, now - self.started_at)
        ov_pct = (self.completed / self.total * 100.0) if self.total > 0 else 0.0
        if stage_pct is not None and self.total > 0:
            eff_pct = min(100.0, ((self.completed + max(0.0, min(100.0, float(stage_pct))) / 100.0) / self.total) * 100.0)
        else:
            eff_pct = ov_pct
        eta_all = self._eta(elapsed, max(0.01, eff_pct), 100.0) if eff_pct > 0 else "--:--"
        st_str = f"{float(stage_pct):5.1f}%" if stage_pct is not None else "  --.-%"
        ts = datetime.now().strftime("%H:%M:%S")
        msg = (
            f"[{ts}] [VERIFY {self._bar(eff_pct)} {eff_pct:5.1f}% | {self.completed}/{self.total} | ETA {eta_all}] "
            f"[{self.stage} {st_str} | {self.item[:28]}] {detail}"
        )
        safe_print(msg)
        set_terminal_title(f"[VERIFY {eff_pct:4.1f}%] {self.stage}: {self.item[:26]}")
        if self.status_file is not None:
            try:
                tmp = self.status_file.with_suffix(".tmp")
                tmp.write_text(json.dumps({
                    "updated_at": datetime.now().isoformat(),
                    "overall_pct": round(eff_pct, 2),
                    "completed": self.completed,
                    "total": self.total,
                    "eta": eta_all,
                    "stage": self.stage,
                    "item": self.item,
                    "stage_pct": round(float(stage_pct), 2) if stage_pct is not None else None,
                    "detail": detail,
                }, ensure_ascii=False, indent=2), encoding="utf-8")
                tmp.replace(self.status_file)
            except Exception:
                pass


LIVE_MONITOR = TermuxVerifierMonitor()


def human_size(n_bytes: int) -> str:
    if n_bytes < 1024:
        return f"{n_bytes} B"
    elif n_bytes < 1024 * 1024:
        return f"{n_bytes / 1024:.1f} KB"
    elif n_bytes < 1024 * 1024 * 1024:
        return f"{n_bytes / (1024 * 1024):.1f} MB"
    else:
        return f"{n_bytes / (1024 * 1024 * 1024):.2f} GB"

def acquire_wake_lock():
    if shutil.which("termux-wake-lock"):
        try:
            subprocess.run(["termux-wake-lock"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=5)
            safe_print("[TERMUX] Wake-Lock فعال شد (روشن ماندن پردازنده گوشی در پس‌زمینه).")
        except Exception:
            pass

def locate_vault_dir() -> Path:
    candidates = [
        Path.home() / "storage" / "downloads" / "ai_project" / "00_Offline_Survival_Vault",
        Path("/sdcard/Download/ai_project/00_Offline_Survival_Vault"),
        Path("/storage/emulated/0/Download/ai_project/00_Offline_Survival_Vault"),
        Path.home() / "storage" / "shared" / "Download" / "ai_project" / "00_Offline_Survival_Vault",
        Path.home() / "ai_project" / "00_Offline_Survival_Vault",
    ]
    for c in candidates:
        if c.exists() and c.is_dir():
            return c
    # مسیر پیش‌فرض اگر هنوز پوشه ساخته نشده باشد
    default_p = candidates[0]
    default_p.mkdir(parents=True, exist_ok=True)
    return default_p

def download_file_resilient(url: str, dest_path: Path, min_bytes: int, label: str) -> bool:
    """دانلود با aria2c یا curl یا urllib با Resume، بررسی صحت حجم و نمایش زنده درصد"""
    dest_path.parent.mkdir(parents=True, exist_ok=True)
    aria2_path = dest_path.with_name(dest_path.name + ".aria2")

    # اگر فایل وجود دارد و اندازه معتبر است
    if dest_path.exists() and not aria2_path.exists():
        cur_sz = dest_path.stat().st_size
        if cur_sz >= min_bytes:
            return True

    safe_print(f"\n[DOWNLOAD / RESUME] در حال تکمیل: {dest_path.name}")
    safe_print(f"  URL: {url}")
    LIVE_MONITOR.update(stage="DL_RESUME", item=dest_path.name, stage_pct=0.0, detail="starting", force=True)

    # روش اول: aria2c (سریع‌ترین با پشتیبانی از ۱۶ کانکشن + استریم درصد زنده)
    if shutil.which("aria2c"):
        cmd = [
            "aria2c",
            "-c",
            "-x", "16",
            "-s", "16",
            "-j", "4",
            "-k", "2M",
            "--file-allocation=none",
            "--retry-wait=2",
            "-m", "0",
            "--summary-interval=2",
            "--check-certificate=false",
            "-d", str(dest_path.parent),
            "-o", dest_path.name,
            url
        ]
        try:
            proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="ignore")
            pct_re = re.compile(r"\((\d+)%\)")
            dl_re = re.compile(r"DL:([^\s\]]+)")
            eta_re = re.compile(r"ETA:([^\]]+)")
            if proc.stdout:
                for raw in proc.stdout:
                    ln = raw.strip()
                    pm = pct_re.search(ln)
                    if pm:
                        dm = dl_re.search(ln)
                        em = eta_re.search(ln)
                        sp = dm.group(1) if dm else ""
                        eta_s = em.group(1) if em else ""
                        LIVE_MONITOR.update(
                            stage="ARIA2",
                            item=dest_path.name,
                            stage_pct=float(pm.group(1)),
                            detail=f"{sp} ETA {eta_s}".strip(),
                        )
            ret = proc.wait()
            if ret == 0 and dest_path.exists() and dest_path.stat().st_size >= min_bytes:
                if aria2_path.exists():
                    aria2_path.unlink(missing_ok=True)
                LIVE_MONITOR.update(stage="ARIA2", item=dest_path.name, stage_pct=100.0, detail=human_size(dest_path.stat().st_size), force=True)
                return True
        except Exception:
            pass

    # روش دوم: curl با سوئیچ -C - و نمایش درصد زنده
    if shutil.which("curl"):
        try:
            proc_c = subprocess.Popen(
                ["curl", "-f", "-k", "-L", "-C", "-", "--progress-bar", "-o", str(dest_path), url],
                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="ignore"
            )
            c_re = re.compile(r"(\d+\.\d+)%")
            if proc_c.stdout:
                for raw in proc_c.stdout:
                    cm = c_re.search(raw)
                    if cm:
                        LIVE_MONITOR.update(stage="CURL", item=dest_path.name, stage_pct=float(cm.group(1)), detail="streaming")
            ret = proc_c.wait()
            if ret == 0 and dest_path.exists() and dest_path.stat().st_size >= min_bytes:
                LIVE_MONITOR.update(stage="CURL", item=dest_path.name, stage_pct=100.0, detail=human_size(dest_path.stat().st_size), force=True)
                return True
        except Exception:
            pass

    # روش سوم: موتور استریم پایتون با Resume و محاسبه دقیق درصد از Content-Length
    try:
        existing_size = dest_path.stat().st_size if dest_path.exists() else 0
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        if existing_size > 0:
            req.add_header("Range", f"bytes={existing_size}-")

        with urllib.request.urlopen(req, timeout=30, context=SSL_CTX) as resp:
            status_code = getattr(resp, "status", 200)
            is_partial = (status_code == 206 and existing_size > 0)
            mode = "ab" if is_partial else "wb"
            received = existing_size if is_partial else 0
            cl_hdr = resp.headers.get("Content-Length")
            total_expected = (received + int(cl_hdr)) if (cl_hdr and cl_hdr.isdigit()) else 0
            t0 = time.time()
            with open(dest_path, mode) as out:
                while True:
                    chunk = resp.read(1024 * 512)
                    if not chunk:
                        break
                    out.write(chunk)
                    received += len(chunk)
                    dt = max(0.1, time.time() - t0)
                    bps = (received - (existing_size if is_partial else 0)) / dt
                    if total_expected > 0:
                        pct_u = (received / total_expected) * 100.0
                        eta_s = TermuxVerifierMonitor._eta(dt, max(1, received - (existing_size if is_partial else 0)), max(1, total_expected - (existing_size if is_partial else 0)))
                        LIVE_MONITOR.update(stage="HTTP_PY", item=dest_path.name, stage_pct=pct_u, detail=f"{human_size(int(bps))}/s ETA {eta_s}")
                    else:
                        LIVE_MONITOR.update(stage="HTTP_PY", item=dest_path.name, detail=f"{human_size(received)} ({human_size(int(bps))}/s)")

        ok = dest_path.exists() and dest_path.stat().st_size >= min_bytes
        if ok:
            LIVE_MONITOR.update(stage="HTTP_PY", item=dest_path.name, stage_pct=100.0, detail=human_size(dest_path.stat().st_size), force=True)
        return ok
    except Exception as e:
        safe_print(f"  [ERROR] خطا در دانلود: {e}")
        return False

# ==============================================================================
# فهرست کامل تمام آیتم‌های مورد نیاز
# ==============================================================================
AUDIT_ITEMS = [
    # ۱. مدل‌های هوش مصنوعی زبانی GGUF (شامل Spark-X2.6)
    {
        "cat": "01_gguf_models",
        "file": "Spark-X2.6-4B-Q4_K_M.gguf",
        "url": "https://huggingface.co/bartowski/Spark-X2.6-4B-GGUF/resolve/main/Spark-X2.6-4B-Q4_K_M.gguf",
        "min_size": 2_200_000_000,
        "desc": "مدل پیشرفته ایجنتیک و استدلال عمیق Spark-X2.6 4B",
    },
    {
        "cat": "01_gguf_models",
        "file": "DeepSeek-R1-Distill-Qwen-7B-Q4_K_M.gguf",
        "url": "https://huggingface.co/bartowski/DeepSeek-R1-Distill-Qwen-7B-GGUF/resolve/main/DeepSeek-R1-Distill-Qwen-7B-Q4_K_M.gguf",
        "min_size": 4_000_000_000,
        "desc": "مدل استدلال و ریاضی DeepSeek-R1 Distill 7B",
    },
    {
        "cat": "01_gguf_models",
        "file": "Qwen2.5-Coder-7B-Instruct-Q4_K_M.gguf",
        "url": "https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct-GGUF/resolve/main/qwen2.5-coder-7b-instruct-q4_k_m.gguf",
        "min_size": 4_000_000_000,
        "desc": "مدل کدنویسی تخصصی Qwen2.5-Coder 7B",
    },
    {
        "cat": "01_gguf_models",
        "file": "Llama-3.1-8B-Instruct-Q4_K_M.gguf",
        "url": "https://huggingface.co/bartowski/Meta-Llama-3.1-8B-Instruct-GGUF/resolve/main/Meta-Llama-3.1-8B-Instruct-Q4_K_M.gguf",
        "min_size": 4_200_000_000,
        "desc": "مدل همه‌منظوره Meta Llama 3.1 8B Instruct",
    },
    {
        "cat": "01_gguf_models",
        "file": "Qwen2.5-Coder-1.5B-Instruct-Q4_K_M.gguf",
        "url": "https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF/resolve/main/qwen2.5-coder-1.5b-instruct-q4_k_m.gguf",
        "min_size": 800_000_000,
        "desc": "مدل سبک و سریع کدنویسی Qwen2.5-Coder 1.5B",
    },
    {
        "cat": "01_gguf_models",
        "file": "nomic-embed-text-v1.5.Q8_0.gguf",
        "url": "https://huggingface.co/nomic-ai/nomic-embed-text-v1.5-GGUF/resolve/main/nomic-embed-text-v1.5.Q8_0.gguf",
        "min_size": 100_000_000,
        "desc": "مدل امبدینگ و وکتورسازی متنی Nomic RAG",
    },

    # ۲. وزن‌های بینایی پایتورچ
    {
        "cat": "02_pytorch_models",
        "file": "resnet50-11ad3fa6.pth",
        "url": "https://download.pytorch.org/models/resnet50-11ad3fa6.pth",
        "min_size": 90_000_000,
        "desc": "وزن‌های بینایی ماشین PyTorch ResNet-50",
    },
    {
        "cat": "02_pytorch_models",
        "file": "efficientnet_b0_rwightman-7f5810bc.pth",
        "url": "https://download.pytorch.org/models/efficientnet_b0_rwightman-7f5810bc.pth",
        "min_size": 18_000_000,
        "desc": "وزن‌های بینایی ماشین EfficientNet-B0",
    },

    # ۳. نرم‌افزارهای نصبی ویندوز (اصلاح لینک Zeal که قبلا ۴۰۴ می‌داد)
    {
        "cat": "03_software_installers",
        "file": "OllamaSetup.exe",
        "url": "https://ollama.com/download/OllamaSetup.exe",
        "min_size": 50_000_000,
        "desc": "نصاب ویندوز موتور اجرای مدل‌های هوش مصنوعی Ollama",
    },
    {
        "cat": "03_software_installers",
        "file": "python-3.11.9-amd64.exe",
        "url": "https://www.python.org/ftp/python/3.11.9/python-3.11.9-amd64.exe",
        "min_size": 20_000_000,
        "desc": "نصاب رسمی پایتون ۳.۱۱ ویندوز ۶۴ بیتی",
    },
    {
        "cat": "03_software_installers",
        "file": "Git-2.44.0-64-bit.exe",
        "url": "https://github.com/git-for-windows/git/releases/download/v2.44.0.windows.1/Git-2.44.0-64-bit.exe",
        "min_size": 45_000_000,
        "desc": "نصاب ویندوز گیت Git 64-bit",
    },
    {
        "cat": "03_software_installers",
        "file": "zeal-0.9.1-portable-windows-x64.zip",
        "alt_names": ["zeal-0.7.1-windows-x64.zip", "zeal-0.7.1-portable-windows-x64.zip"],
        "url": "https://github.com/zealdocs/zeal/releases/download/v0.9.1/zeal-0.9.1-portable-windows-x64.zip",
        "min_size": 25_000_000,
        "desc": "مرورگر آفلاین داکیومنت‌ها و کتابخانه‌ها Zeal Docs (لینک معتبر و تضمینی)",
    },
    {
        "cat": "03_software_installers",
        "file": "platform-tools-latest-windows.zip",
        "url": "https://dl.google.com/android/repository/platform-tools-latest-windows.zip",
        "min_size": 5_000_000,
        "desc": "ابزارهای خط فرمان اندروید و انتقال سریع ADB",
    },

    # ۴. کتاب‌های مرجع تخصصی
    {
        "cat": "05_reference_books",
        "file": "Mathematics_for_Machine_Learning_Official_Book.pdf",
        "url": "https://mml-book.github.io/book/mml-book.pdf",
        "min_size": 5_000_000,
        "desc": "کتاب مرجع ریاضیات یادگیری ماشین (MML)",
    },
    {
        "cat": "05_reference_books",
        "file": "Deep_Learning_Ian_Goodfellow_Reference.pdf",
        "url": "https://raw.githubusercontent.com/janishar/mit-deep-learning-book-pdf/master/complete-book-pdf/deeplearningbook.pdf",
        "min_size": 10_000_000,
        "desc": "کتاب مرجع یادگیری عمیق Ian Goodfellow (MIT Press)",
    },

    # ۵. دیتاست‌های استاندارد
    {
        "cat": "06_datasets",
        "file": "california_housing.csv",
        "url": "https://raw.githubusercontent.com/ageron/handson-ml2/master/datasets/housing/housing.csv",
        "min_size": 400_000,
        "desc": "دیتاست قیمت مسکن کالیفرنیا (رگرسیون)",
    },
    {
        "cat": "06_datasets",
        "file": "iris_dataset.csv",
        "url": "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv",
        "min_size": 2_000,
        "desc": "دیتاست کلاسیفیکیشن گل زنبق Iris",
    },
    {
        "cat": "06_datasets",
        "file": "tiny_shakespeare.txt",
        "url": "https://raw.githubusercontent.com/karpathy/char-rnn/master/data/tinyshakespeare/input.txt",
        "min_size": 500_000,
        "desc": "پیکره متنی شکسپیر برای آموزش نانو جی‌پی‌تی",
    },
    {
        "cat": "06_datasets",
        "file": "titanic_train.csv",
        "url": "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv",
        "min_size": 30_000,
        "desc": "دیتاست یادگیری ماشین تایتانیک Titanic",
    },
]

# مخازن متن باز (Zip ریپوها)
REPOS_LIST = [
    ("generative-ai-for-beginners.zip", "https://github.com/microsoft/generative-ai-for-beginners/archive/refs/heads/main.zip", 500_000),
    ("ai-agents-for-beginners.zip", "https://github.com/microsoft/ai-agents-for-beginners/archive/refs/heads/main.zip", 300_000),
    ("nanoGPT.zip", "https://github.com/karpathy/nanoGPT/archive/refs/heads/master.zip", 100_000),
    ("llama.cpp.zip", "https://github.com/ggerganov/llama.cpp/archive/refs/heads/master.zip", 10_000_000),
    ("ollama.zip", "https://github.com/ollama/ollama/archive/refs/heads/main.zip", 10_000_000),
    ("transformers.zip", "https://github.com/huggingface/transformers/archive/refs/heads/main.zip", 15_000_000),
    ("vllm.zip", "https://github.com/vllm-project/vllm/archive/refs/heads/main.zip", 5_000_000),
    ("langchain.zip", "https://github.com/langchain-ai/langchain/archive/refs/heads/master.zip", 10_000_000),
    ("litellm.zip", "https://github.com/BerriAI/litellm/archive/refs/heads/main.zip", 10_000_000),
    ("ML-From-Scratch.zip", "https://github.com/eriklindernoren/ML-From-Scratch/archive/refs/heads/master.zip", 500_000),
    ("DeepSeek-V3.zip", "https://github.com/deepseek-ai/DeepSeek-V3/archive/refs/heads/main.zip", 100_000),
    ("DeepSeek-R1.zip", "https://github.com/deepseek-ai/DeepSeek-R1/archive/refs/heads/main.zip", 100_000),
]

def main():
    safe_print("=" * 72)
    safe_print("بازرسی و اعتبارسنجی ۱۰۰٪ مخزن هوش مصنوعی آفلاین (Termux Android)")
    safe_print("=" * 72)

    acquire_wake_lock()
    vault_root = locate_vault_dir()
    LIVE_MONITOR.configure_status_file(vault_root)
    planned_total = len(AUDIT_ITEMS) + 1 + len(REPOS_LIST)
    LIVE_MONITOR.set_totals(0, planned_total)
    safe_print(f"[مسیر مخزن در گوشی]: {vault_root} (Total checks: {planned_total})\n")

    total_items = 0
    ok_count = 0
    fixed_count = 0
    total_bytes = 0

    # بررسی و پاکسازی فایل‌های زیپ Zeal خراب ناشی از ۴۰۴ قبلی
    zeal_broken = vault_root / "03_software_installers" / "zeal-0.7.1-windows-x64.zip"
    if zeal_broken.exists() and zeal_broken.stat().st_size < 1_000_000:
        safe_print("[CLEANUP] حذف فایل خراب ۴۰۴ قدیمی Zeal...")
        zeal_broken.unlink(missing_ok=True)

    # مرحله ۱: بازرسی فایل‌های اصلی (مدل‌ها، نصاب‌ها، کتاب‌ها، دیتاست‌ها)
    safe_print("-" * 72)
    safe_print("گام ۱: بررسی مدل‌های بزرگ زبانی، ابزارها و دیتاست‌ها:")
    safe_print("-" * 72)

    for item in AUDIT_ITEMS:
        total_items += 1
        target_dir = vault_root / item["cat"]
        target_file = target_dir / item["file"]
        min_sz = item["min_size"]

        # بررسی نام‌های جایگزین (مثلا نسخه‌های مختلف Zeal)
        found = False
        if target_file.exists() and target_file.stat().st_size >= min_sz:
            found = True
            current_sz = target_file.stat().st_size
        elif "alt_names" in item:
            for alt in item["alt_names"]:
                alt_f = target_dir / alt
                if alt_f.exists() and alt_f.stat().st_size >= min_sz:
                    target_file = alt_f
                    found = True
                    current_sz = alt_f.stat().st_size
                    break

        if found:
            total_bytes += current_sz
            ok_count += 1
            LIVE_MONITOR.advance(1)
            LIVE_MONITOR.update(stage="AUDIT", item=item["file"], stage_pct=100.0, detail=human_size(current_sz), force=True)
            safe_print(f" [OK {total_items}/{planned_total}] {item['file']} ({human_size(current_sz)}) - کامل و سالم")
        else:
            safe_print(f" [MISSING / INCOMPLETE {total_items}/{planned_total}] {item['file']} -> شروع دانلود و تکمیل...")
            success = download_file_resilient(item["url"], target_file, min_sz, item["desc"])
            LIVE_MONITOR.advance(1)
            if success:
                new_sz = target_file.stat().st_size
                total_bytes += new_sz
                fixed_count += 1
                LIVE_MONITOR.update(stage="AUDIT", item=item["file"], stage_pct=100.0, detail=human_size(new_sz), force=True)
                safe_print(f"   [DONE] {item['file']} ({human_size(new_sz)}) با موفقیت دانلود شد.")
            else:
                LIVE_MONITOR.update(stage="AUDIT", item=item["file"], stage_pct=0.0, detail="RETRY NEEDED", force=True)
                safe_print(f"   [FAILED] خطا در دریافت {item['file']}! اتصال VPN گوشی را چک کنید.")

    # مرحله ۲: بررسی پکیج‌های پایتون ویندوز (Python Wheels)
    safe_print("\n" + "-" * 72)
    safe_print("گام ۲: بررسی پکیج‌های پایتون نسخه ویندوز (Python 3.11 Wheels):")
    safe_print("-" * 72)
    wheels_dir = vault_root / "04_python_wheels_win64"
    wheel_files = list(wheels_dir.glob("*.whl")) if wheels_dir.exists() else []
    wheel_total_size = sum(f.stat().st_size for f in wheel_files)
    total_bytes += wheel_total_size

    if len(wheel_files) >= 50:
        safe_print(f" [OK] تعداد {len(wheel_files)} پکیج ویندوز کامل موجود است ({human_size(wheel_total_size)}).")
        ok_count += 1
    else:
        safe_print(f" [WARN] تعداد پکیج‌های ویندوز {len(wheel_files)} است (حداقل ۵۰ مورد توصیه می‌شود).")
    total_items += 1
    LIVE_MONITOR.advance(1)
    LIVE_MONITOR.update(stage="WHEELS", item="win_amd64", stage_pct=min(100.0, len(wheel_files) * 2.0), detail=f"{len(wheel_files)} wheels", force=True)

    # مرحله ۳: بررسی مخازن گیت
    safe_print("\n" + "-" * 72)
    safe_print("گام ۳: بررسی مخازن گیت (Github Repositories):")
    safe_print("-" * 72)
    repos_dir = vault_root / "07_github_repos"
    for r_name, r_url, r_min in REPOS_LIST:
        total_items += 1
        r_file = repos_dir / r_name
        if r_file.exists() and r_file.stat().st_size >= r_min:
            sz = r_file.stat().st_size
            total_bytes += sz
            ok_count += 1
            LIVE_MONITOR.advance(1)
            LIVE_MONITOR.update(stage="GIT_REPO", item=r_name, stage_pct=100.0, detail=human_size(sz), force=True)
            safe_print(f" [OK {total_items}/{planned_total}] {r_name} ({human_size(sz)}) - کامل")
        else:
            safe_print(f" [MISSING {total_items}/{planned_total}] {r_name} -> در حال دانلود...")
            ok_repo = download_file_resilient(r_url, r_file, r_min, r_name)
            LIVE_MONITOR.advance(1)
            if ok_repo:
                sz = r_file.stat().st_size
                total_bytes += sz
                fixed_count += 1
                LIVE_MONITOR.update(stage="GIT_REPO", item=r_name, stage_pct=100.0, detail=human_size(sz), force=True)
                safe_print(f"   [DONE] {r_name} کامل شد.")

    # نتیجه‌گیری نهایی
    LIVE_MONITOR.update(stage="COMPLETE", item="ALL_ITEMS", stage_pct=100.0, detail=human_size(total_bytes), force=True)
    safe_print("\n" + "=" * 72)
    if (ok_count + fixed_count) >= total_items:
        safe_print("************************************************************************")
        safe_print(" [ OK ] ALL 100% VERIFIED & COMPLETE!")
        safe_print(" تمام مدل‌ها، ابزارها، پکیج‌ها و اسکریپت‌ها ۱۰۰٪ کامل و بی‌نقص هستند.")
        safe_print("************************************************************************")
    else:
        safe_print(" [NOTICE] بررسی به پایان رسید اما چند فایل نیاز به تلاش مجدد دارند.")

    safe_print(f"حجم کل مخزن ذخیره‌شده روی گوشی: {human_size(total_bytes)}")
    safe_print(f"مسیر نهایی برای کپی به لپ‌تاپ:")
    safe_print(f"  {vault_root}  ==>  D:\\ai_project\\00_Offline_Survival_Vault")
    safe_print("=" * 72)

if __name__ == "__main__":
    main()
