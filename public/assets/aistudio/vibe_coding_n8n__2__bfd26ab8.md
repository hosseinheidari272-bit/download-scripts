# راهنمای جامع استقلال دیجیتال: Vibe Coding، تولید تصویر، اتوماسیون آفلاین (n8n) و بقا در اینترنت ملی
### معماری عملیاتی برای ادامه دادن کدنویسی با هوش مصنوعی، ساخت وب‌سایت، تولید محتوای بصری و اتوماسیون بدون وابستگی به اینترنت جهانی

---

## مقدمه: چالش اصلی Vibe Coderها در زمان قطعی اینترنت چیست؟
وقتی شما به سبک **Vibe Coding** کار می‌کنید (یعنی با کمک دستیارهای هوش مصنوعی مثل Cursor، Windsurf، Cline، Claude و ChatGPT معماری نرم‌افزار می‌چینید، سایت و اپلیکیشن می‌سازید، با مدل‌های تصویرساز دارایی‌های گرافیکی تولید می‌کنید و با **n8n** فرآیندها را خودکار می‌کنید)، کار شما به **۳ رگ حیاتی اینترنت** وابسته است:
1. **مغز متفکر (LLM & Image APIs):** اتصال به سرورهای Anthropic، OpenAI و غیره.
2. **مخازن پکیج و کتابخانه‌ها (Package Registries):** وقتی هوش مصنوعی برای شما یک پروژه React، Next.js یا پایتون می‌نویسد، شما باید دستور `npm install` یا `pip install` را بزنید و ایمیج‌های Docker را دانلود کنید. بدون اینترنت، حتی اگر بهترین کد را هم داشته باشید، پروژه Build نمی‌شود!
3. **اتوماسیون و وب‌هوک‌ها (n8n Cloud / APIs):** گردش‌کارهای n8n که به سرویس‌های بیرونی وصل هستند.

این سند دقیقاً به شما نشان می‌دهد چطور **هر ۳ رگ حیاتی** را روی سیستم شخصی خودتان (۱۰۰٪ آفلاین) و یا بر بستر **شبکه ملی اطلاعات (NIN)** بومی‌سازی کنید تا کار شما حتی یک ساعت هم متوقف نشود.

---

# بخش اول: راه‌اندازی محیط ۱۰۰٪ آفلاین Vibe Coding (طراحی سایت و برنامه بدون اینترنت)

در زمان قطعی اینترنت، IDEهایی مثل **Cursor** یا **Windsurf** حتی اگر به مدل محلی وصل شوند، به دلیل اینکه درخواست‌ها را ابتدا از سرورهای ابری خودشان عبور می‌دهند، دچار اختلال می‌شوند. راه‌حل مهندسی، استفاده از **VS Code (یا VSCodium)** به همراه افزونه‌های متن‌باز ایجنتیک و سرور محلی است.

### ۱. جایگزین‌های ۱۰۰٪ آفلاین Cursor و Claude Code
قبل از قطع شدن اینترنت، افزونه‌های زیر را در VS Code نصب کنید (و فایل `.vsix` آن‌ها را هم از سایت Open VSX دانلود و آرشیو نمایید):

1. **افزونه Cline یا Roo Code (قدرتمندترین ایجنت کدنویسی автоном در VS Code):**
   * دقیقاً مثل Cursor Composer و Claude Code عمل می‌کند: خودش فایل‌های پروژه شما را می‌خواند، فایل جدید می‌سازد، در ترمینال دستور اجرا می‌کند، خطاهای کامپایلر را می‌بیند، مرورگر محلی را باز می‌کند و باگ‌ها را اصلاح می‌کند.
   * **تنظیم آفلاین:** در تنظیمات Cline، گزینه `API Provider` را روی **Ollama** یا **OpenAI Compatible** (متصل به `http://localhost:11434/v1` یا `vLLM` محلی) قرار دهید.
2. **افزونه Continue.dev (برای تکمیل خودکار خط‌به‌خط کد - Tab Autocomplete):**
   * برای اینکه وقتی تایپ می‌کنید، هوش مصنوعی در کسری از ثانیه ادامه کد را پیشنهاد دهد (جایگزین GitHub Copilot).
   * فایل تنظیمات `~/.continue/config.json` را به این شکل تنظیم کنید تا ۱۰۰٪ آفلاین با Ollama کار کند:

```json
{
  "models": [
    {
      "title": "Qwen 2.5 Coder (Main Architect)",
      "provider": "ollama",
      "model": "qwen2.5-coder:14b"
    },
    {
      "title": "DeepSeek R1 (Reasoning & Debugging)",
      "provider": "ollama",
      "model": "deepseek-r1:14b"
    }
  ],
  "tabAutocompleteModel": {
    "title": "Fast Autocomplete",
    "provider": "ollama",
    "model": "qwen2.5-coder:1.5b"
  },
  "embeddingsProvider": {
    "provider": "ollama",
    "model": "nomic-embed-text"
  }
}
```

---

### ۲. بهترین مدل‌های هوش مصنوعی آفلاین برای Vibe Coding (بر اساس سخت‌افزار شما)
همین الان با نرم‌افزار **Ollama** (یا از سایت Hugging Face با فرمت `GGUF` برای اجرای در **LM Studio** / **llama.cpp**) مدل‌های زیر را متناسب با کارت گرافیک (VRAM) و رم سیستم خود دانلود کنید:

* **رده ۱ (سیستم‌های معمولی: ۸ تا ۱۶ گیگابایت رم / گرافیک ۶ تا ۸ گیگ):**
  * مدل اصلی کدنویسی: `ollama pull qwen2.5-coder:7b-instruct-q4_K_M` (فوق‌العاده سریع و دقیق در React، پایتون، HTML/CSS و Tailwind).
  * مدل تکمیل خودکار (Autocomplete): `ollama pull qwen2.5-coder:1.5b`
  * مدل تفکر و حل باگ‌های منطقی: `ollama pull deepseek-r1:8b`
* **رده ۲ (سیستم‌های میان‌رده و قوی: ۳۲ گیگابایت رم / گرافیک ۱۲ تا ۱۶ گیگ مثل RTX 3060/4070 یا Mac M1/M2/M3 Pro):**
  * مدل اصلی کدنویسی: `ollama pull qwen2.5-coder:14b` و `ollama pull qwen2.5-coder:32b-instruct-q4_K_M` (مدل ۳۲ میلیارد پارامتری Qwen2.5-Coder در بنچمارک‌های کدنویسی با GPT-4o رقابت می‌کند!).
* **رده ۳ (سیستم‌های حرفه‌ای: ۶۴ گیگابایت رم یا دو کارت گرافیک ۲۴ گیگ مثل RTX 3090/4090):**
  * مدل‌های `qwen2.5-coder:32b-instruct-q8_0`، `deepseek-r1:32b` و `llama3.3:70b`.

> **تنظیم حیاتی برای Vibe Coding با Ollama:**
> به صورت پیش‌فرض، Ollama طول حافظه زمینه (Context Length) را روی ۲۰۴۸ یا ۴۰۹۶ توکن می‌گذارد که برای خواندن فایل‌های یک وب‌سایت در Cline کافی نیست و باعث می‌شود مدل کدهای قبلی را فراموش کند! حتماً متغیر محیطی `OLLAMA_FLASH_ATTENTION=1` و `OLLAMA_KV_CACHE_TYPE=q8_0` را فعال کنید و در تنظیمات Cline/Continue مقدار Context Length را روی `32768` (۳۲ هزار توکن) قرار دهید.

---

### ۳. حل معضل `npm install`، فونت‌ها و کامپوننت‌های طراحی سایت در حالت ۱۰۰٪ آفلاین!
فرض کنید اینترنت قطع است و به Cline می‌گویید: «یک داشبورد مدیریت مدرن با Next.js، TailwindCSS، Shadcn UI و آیکون‌های Lucide بساز». اگر از قبل پکیج‌های جاوااسکریپت را کش نکرده باشید، پروژه اجرا نمی‌شود! برای حل دائمی این مشکل، این ۴ کار را همین امروز انجام دهید:

#### گام ۱: مهاجرت از `npm` به `pnpm` + راه‌اندازی رجیستری محلی `Verdaccio`
ابزار **pnpm** تمام پکیج‌هایی که یک‌بار روی سیستم شما دانلود شوند را در یک مخزن مرکزی روی هارد (`~/.local/share/pnpm/store`) نگه می‌دارد و هرگز دوباره از اینترنت دانلود نمی‌کند!
علاوه بر آن، با اجرای کانتینر **Verdaccio**، شما یک سرور `npmjs.com` شخصی و آفلاین روی کامپیوتر خودتان خواهید داشت:

```bash
# ۱. نصب pnpm
npm install -g pnpm

# ۲. ساخت یک پروژه جامع نمونه (Boilerplate) در زمان وصل بودن اینترنت تا تمام پکیج‌های پرکاربرد کش شوند:
mkdir ~/offline-web-template && cd ~/offline-web-template
pnpm create next-app@latest my-base-app --ts --tailwind --eslint --app --src-dir --use-pnpm
cd my-base-app

# ۳. نصب و کش کردن تمام کتابخانه‌هایی که در Vibe Coding برای طراحی سایت و برنامه نیاز دارید:
pnpm add lucide-react framer-motion gsap three @types/three \
         clsx tailwind-merge class-variance-authority \
         zustand @tanstack/react-query axios zod react-hook-form @hookform/resolvers \
         recharts date-fns prisma @prisma/client better-sqlite3 \
         @radix-ui/react-dialog @radix-ui/react-dropdown-menu @radix-ui/react-tabs \
         @radix-ui/react-tooltip @radix-ui/react-select @radix-ui/react-slot

# در زمان قطعی اینترنت، برای ساخت هر پروژه جدید فقط کافیست:
# ۱) یا پوشه my-base-app را کپی کنید!
# ۲) یا از پرچم آفلاین استفاده کنید: pnpm install --offline
```

#### گام ۲: دانلود باینری مستقل TailwindCSS و فونت‌های فارسی/انگلیسی
* فایل اجرایی مستقل **Tailwind CLI** را از گیت‌هاب رسمی (`https://github.com/tailwindlabs/tailwindcss/releases`) دانلود کنید تا حتی در پروژه‌های HTML/Python ساده بدون Node.js بتوانید فایل CSS تولید کنید.
* فایل‌های `.woff2` فونت‌های **Vazirmatn**، **IRANSans**، **Inter** و **JetBrains Mono** را در یک پوشه محلی ذخیره کنید و به هوش مصنوعی (در فایل `.clinerules`) دستور دهید همیشه به جای لینک دادن به `fonts.googleapis.com` (که در زمان قطعی اینترنت باعث کندی شدید لود سایت می‌شود)، از فایل‌های فونت محلی استفاده کند.

#### گام ۳: کلون کردن کتابخانه‌های کامپوننت و آیکون‌ها
* مخزن کامل **Shadcn UI** (`https://github.com/shadcn-ui/ui.git`) و **Lucide Icons** (`https://github.com/lucide-icons/lucide.git`) را کلون کنید تا کل کدهای کامپوننت‌ها و فایل‌های SVG آیکون‌ها روی هارد شما باشد.

---

# بخش دوم: کارخانه ۱۰۰٪ آفلاین تولید تصویر، گرافیک، صوت و ویدیو

اگر در پروژه‌های خود به تولید لوگو، بنر سایت، رابط کاربری، عکس‌های واقع‌گرایانه، تبدیل متن به صدا یا پیاده‌سازی صوت نیاز دارید، این پشته نرم‌افزاری شما را کاملاً از Midjourney، DALL-E و ElevenLabs بی‌نیاز می‌کند:

### ۱. تولید تصویر و گرافیک حرفه‌ای با ComfyUI + Flux.1 / SDXL
نرم‌افزار **ComfyUI** قدرتمندترین موتور گرافیکی و گره‌محور (Node-based) هوش مصنوعی در دنیاست که ۱۰۰٪ آفلاین روی سیستم شما اجرا می‌شود و دارای یک **API داخلی** است (که در بخش بعدی آن را به **n8n** وصل می‌کنیم!).

* **نحوه نصب آفلاین:** نسخه Portable ویندوز یا مخزن گیت‌هاب آن (`https://github.com/comfyanonymous/ComfyUI`) را دانلود کنید.
* **مدل‌هایی که باید همین الان دانلود و در پوشه `models/` قرار دهید:**
  1. **مدل Flux.1-Dev یا Flux.1-Schnell (نسخه کوانتایزشده GGUF یا FP8):**
     * مدل Flux در حال حاضر بهترین مدل متن‌باز جهان است که حتی متن‌های انگلیسی روی تصاویر و طراحی‌های سایت/لوگو را با دقت خیره‌کننده رندر می‌کند. اگر کارت گرافیک ۸ تا ۱۲ گیگابایتی دارید، نسخه `flux1-dev-Q4_K_S.gguf` یا `flux1-schnell-fp8.safetensors` را از Hugging Face دانلود کنید (مدل Schnell فقط در ۴ گام و در عرض چند ثانیه تصویر می‌سازد!).
  2. **مدل Juggernaut XL (بر پایه SDXL):**
     * فوق‌العاده سبک، سریع و عالی برای عکس‌های واقعی و آیکون‌سازی روی کارت‌های گرافیک ضعیف‌تر.
  3. **مدل‌های کنترلی و ارتقای کیفیت (ControlNet & Upscalers):**
     * مدل `4x-UltraSharp.pth` (برای ۴ برابر کردن رزولوشن تصاویر بدون افت کیفیت).
     * مدل `RMBG-2.0` یا `Inspyrenet` (برای حذف خودکار و دقیق پس‌زمینه تصاویر در پروژه‌های طراحی سایت).

### ۲. هوش مصنوعی صوتی آفلاین (تبدیل گفتار به متن و متن به گفتار)
* **تبدیل صوت به متن (STT):** کتابخانه `faster-whisper` به همراه وزن مدل `large-v3-turbo` (پشتیبانی عالی از زبان فارسی و انگلیسی به صورت کاملاً آفلاین).
* **تبدیل متن به گفتار طبیعی (TTS):** مدل فوق‌العاده سبک **Kokoro-82M** (فقط ۸۲ میلیون پارامتر ولی با کیفیتی در حد مدل‌های ابری!) و **F5-TTS** (برای کلون کردن صدا به صورت آفلاین).

---

# بخش سوم: اتوماسیون ۱۰۰٪ آفلاین با n8n (متصل به هوش مصنوعی و ابزارهای محلی)

شما از **n8n** برای اتوماسیون استفاده می‌کنید. خبر فوق‌العاده این است که n8n یک نرم‌افزار Self-Hosted بی‌نظیر است که تمام گره‌های هوش مصنوعی (AI Agents, LangChain Nodes, Vector Store, Webhook, Code, HTTP Request) را در نسخه رایگان و محلی خود دارد!

### ۱. معماری پشته اتوماسیون آفلاین با Docker Compose
فایل `docker-compose.yml` زیر، یک ابرسیستم اتوماسیون ۱۰۰٪ آفلاین شامل **n8n**، دیتابیس **PostgreSQL**، دیتابیس برداری **Qdrant** (برای حافظه بلندمدت ایجنت‌های n8n و RAG آفلاین) را بالا می‌آورد و آن‌ها را مستقیماً به **Ollama** و **ComfyUI** روی سیستم شما متصل می‌کند:

```yaml
# نام فایل: docker-compose.yml
version: '3.8'

services:
  postgres:
    image: postgres:16-alpine
    container_name: offline_postgres
    restart: always
    environment:
      - POSTGRES_USER=n8n
      - POSTGRES_PASSWORD=n8n_offline_pass
      - POSTGRES_DB=n8n
    volumes:
      - ./postgres_data:/var/lib/postgresql/data

  qdrant:
    image: qdrant/qdrant:latest
    container_name: offline_qdrant
    restart: always
    ports:
      - "6333:6333"
    volumes:
      - ./qdrant_data:/qdrant/storage

  n8n:
    image: n8nio/n8n:latest
    container_name: offline_n8n
    restart: always
    ports:
      - "5678:5678"
    environment:
      - DB_TYPE=postgresdb
      - DB_POSTGRESDB_HOST=postgres
      - DB_POSTGRESDB_PORT=5432
      - DB_POSTGRESDB_DATABASE=n8n
      - DB_POSTGRESDB_USER=n8n
      - DB_POSTGRESDB_PASSWORD=n8n_offline_pass
      # غیرفعال کردن کامل تلمتری، بررسی آپدیت و ارتباطات اینترنتی n8n تا در حالت آفلاین کند نشود!
      - N8N_DIAGNOSTICS_ENABLED=false
      - N8N_VERSION_NOTIFICATIONS_ENABLED=false
      - N8N_TEMPLATES_ENABLED=false
      - N8N_PERSONALIZATION_ENABLED=false
      - EXECUTIONS_DATA_PRUNE=true
      - EXECUTIONS_DATA_MAX_AGE=168
      # اجازه دسترسی به پوشه فایل‌های روی سیستم برای خواندن و نوشتن فایل‌های آفلاین
      - N8N_DEFAULT_BINARY_DATA_MODE=filesystem
    extra_hosts:
      - "host.docker.internal:host-gateway"
    volumes:
      - ./n8n_data:/home/node/.n8n
      - ./local_workspace:/workspace
    depends_on:
      - postgres
      - qdrant
```

### ۲. نحوه اتصال n8n به Ollama و ComfyUI بدون اینترنت:
1. **اتصال AI Agent در n8n به Ollama:**
   * در محیط n8n (آدرس `http://localhost:5678`)، یک گره **AI Agent** بسازید.
   * در بخش `Chat Model`، گره **Ollama Chat Model** را انتخاب کنید.
   * در تنظیمات Credential، آدرس Base URL را روی `http://host.docker.internal:11434` بگذارید! اکنون ایجنت‌های n8n شما بدون نیاز به اینترنت، از مدل‌های `qwen2.5-coder` یا `llama3.1` روی کارت گرافیک خودتان استفاده می‌کنند.
2. **تولید خودکار تصویر در n8n با ComfyUI آفلاین:**
   * در ComfyUI، از منوی تنظیمات تیک `Enable Dev mode Options` را بزنید و گردش‌کار تولید تصویر خود را با دکمه **Save (API Format)** به صورت یک فایل JSON ذخیره کنید.
   * در n8n، یک گره **HTTP Request** قرار دهید، متد را روی `POST` و آدرس را روی `http://host.docker.internal:8188/prompt` بگذارید و آن JSON را ارسال کنید! به همین سادگی، گردش‌کار n8n شما به صورت ۱۰۰٪ آفلاین متن می‌نویسد، کد تولید می‌کند، تصویر می‌سازد و در پوشه `/workspace` ذخیره می‌کند.

### ۳. پشتیبان‌گیری از ایمیج‌های Docker برای روز مبادا (حیاتی!)
اگر ویندوز یا لینوکس خود را عوض کنید و اینترنت قطع باشد، دستور `docker compose up` کار نمی‌کند چون نمی‌تواند ایمیج‌ها را دانلود کند! همین امروز که اینترنت وصل است، ایمیج‌ها را دانلود و به صورت فایل `.tar` روی هارد اکسترنال ذخیره کنید:

```bash
# ۱. دانلود ایمیج‌های حیاتی برای توسعه وب، دیتابیس و اتوماسیون
docker pull n8nio/n8n:latest
docker pull postgres:16-alpine
docker pull redis:7-alpine
docker pull qdrant/qdrant:latest
docker pull node:20-alpine
docker pull python:3.11-slim
docker pull verdaccio/verdaccio:latest

# ۲. ذخیره تمام ایمیج‌ها در یک فایل آرشیو آفلاین
docker save -o ~/offline_docker_images.tar \
  n8nio/n8n:latest postgres:16-alpine redis:7-alpine \
  qdrant/qdrant:latest node:20-alpine python:3.11-slim verdaccio/verdaccio:latest

# ۳. نحوه بازیابی در زمان قطعی کامل اینترنت (بدون نیاز به هیچ اتصالی):
# docker load -i ~/offline_docker_images.tar
```

---

# بخش چهارم: استراتژی بقا، حفظ اتصال و کار با بهترین مدل‌ها در شرایط «اینترنت ملی» (NIN)

وقتی اینترنت جهانی در ایران قطع یا به شدت محدود می‌شود (سطوح ۲، ۳ و ۴ که در فایل اول کالبدشکافی کردیم)، شبکه ملی اطلاعات (ارتباط بین کاربران و دیتاسنترهای داخل ایران مثل ابرآروان، شاتل، آسیاتک، پارس‌پک، عصر تلکام و...) همچنان با سرعت بالا برقرار است. چگونه در این شرایط هم ارتباط خود را حفظ کنیم و هم به بهترین مدل‌های هوش مصنوعی دسترسی داشته باشیم؟

---

### ۱. استفاده از مخازن آینه داخلی (Domestic Mirrors) زمانی که اینترنت جهانی قطع است
اگر در زمان اینترنت ملی نیاز به نصب پکیج لینوکس، پایتون، Node.js یا دانلود ایمیج داکر داشتید و آن را از قبل کش نکرده بودید، از سرورهای آینه داخل ایران استفاده کنید که روی شبکه ملی کار می‌کنند:

* **مخزن آینه Docker در شبکه ملی:**
  در فایل `/etc/docker/daemon.json` آدرس رجیستری‌های کش داخلی (مثل `https://docker.arvancloud.ir`) را قرار دهید:
  ```json
  {
    "registry-mirrors": ["https://docker.arvancloud.ir"]
  }
  ```
* **مخزن آینه پایتون (PyPI) و لینوکس (Ubuntu/Debian):**
  استفاده از میرورهای داخلی مستقر در دیتاسنترهای ایران (مانند میرورهای ابرآروان و دانشگاه‌های داخلی برای `apt` و `pip`).

---

### ۲. معماری شبکه برای حفظ اتصال در زمان اختلال شدید و اینترنت ملی

#### الف) معماری پل دوپله‌ای (Double-Hop / Domestic BGP Relay)
در بسیاری از قطعی‌ها (به‌ویژه سطح ۲ و ۳)، دسترسی اینترنت خطوط موبایل و خانگی به IPهای خارج از کشور کاملاً مسدود می‌شود، **اما** سرورهای مجازی (VPS) داخل برخی دیتاسنترهای ایران (به دلیل نیاز شرکت‌های تجاری، خطوط BGP متفاوت یا لیست سفید زیرساخت) هنوز به برخی رنج‌های IP خارجی یا شبکه ابری کلودفلر دسترسی دارند.

```
[لپ‌تاپ شما در خانه/موبایل] 
       │
       │  (۱. اتصال کاملاً داخلی بر بستر اینترنت ملی - بدون عبور از فایروال مرزی بین‌الملل)
       ▼
[سرور مجازی لینوکس در دیتاسنتر داخل ایران (Relay Server)]
       │
       │  (۲. تانل مقاوم در برابر DPI: XTLS-Reality / Hysteria2 / تانل معکوس Rathole)
       ▼
[سرور مجازی خارج از کشور (Exit Node) ──► اینترنت آزاد و APIهای OpenAI / Anthropic]
```

1. **تانل معکوس (Reverse Tunneling با ابزار `Rathole` یا `Chisel`):**
   گاهی دیتاسنتر داخلی نمی‌تواند به خارج وصل شود، اما سرور خارج از کشور می‌تواند به پورت ۴۴۳ سرور داخل ایران (که به عنوان یک وب‌سایت داخلی شناخته می‌شود!) درخواست بفرستد! در این حالت، شما با ابزار فوق سریع و مبتنی بر زبان Rust به نام **Rathole** (`https://github.com/rapiz1/rathole`) یا **Xray Reverse Proxy**، اتصال را از سمت خارج به داخل برقرار می‌کنید و ترافیک را از داخل آن به بیرون هدایت می‌نمایید.
2. **تانلینگ اضطراری بر بستر DNS (`dnstt` / `Slipstream`):**
   در شدیدترین وضعیت‌های قطعی (سطح ۴)، گاهی تمام پورت‌های TCP و UDP به خارج بسته می‌شوند، اما سرورهای DNS داخلی برای برخی کوئری‌ها هنوز با بیرون تبادل دارند. ابزار **`dnstt`** (`https://www.bamsoftware.com/software/dnstt/`) بسته‌های داده را داخل کوئری‌های رمزنگاری‌شده DNS (رکوردهای TXT) جاسازی می‌کند. سرعت آن پایین است (در حد چند ده کیلوبایت بر ثانیه)، اما برای ارسال پیام، کار با ترمینال SSH و حتی ارسال پرامپت متنی به APIهای هوش مصنوعی (که فقط متن خالص JSON است!) در شرایط بحرانی کارایی دارد.

---

### ۳. دروازه هوشمند هوش مصنوعی با `LiteLLM`: سوییچ خودکار بین مدل‌های جهانی و مدل‌های آفلاین!
وقتی شما در حال Vibe Coding در VS Code (با Cline) یا اجرای اتوماسیون در **n8n** هستید، نمی‌خواهید هر بار که اینترنت قطع و وصل شد، تنظیمات تمام برنامه‌هایتان را دستی تغییر دهید!

با راه‌اندازی پروکسی محلی **LiteLLM** روی سیستم خودتان، یک آدرس واحد (`http://localhost:4000/v1`) به Cline و n8n می‌دهید. LiteLLM به صورت هوشمند:
1. **اولویت اول:** اگر تانل شما وصل باشد، درخواست را به بهترین مدل‌های دنیا (`Claude 3.7 Sonnet` یا `GPT-4o` یا `DeepSeek-V3`) می‌فرستد.
2. **اولویت دوم (در صورت قطع تانل خارجی و فعال بودن اینترنت ملی):** درخواست را به یک سرور GPU که در دیتاسنتر داخل ایران اجاره کرده‌اید یا سرویس‌های API واسط داخلی می‌فرستد.
3. **اولویت سوم (قطع کامل اینترنت - Fallback در ۱ میلی‌ثانیه):** بدون اینکه کدنویسی شما یا گردش‌کار n8n خطا بدهد، به صورت خودکار درخواست را به **Ollama** روی کارت گرافیک خودتان (`Qwen2.5-Coder`) هدایت می‌کند!

**فایل تنظیمات آماده `litellm_config.yaml` برای این معماری ضدضربه:**

```yaml
model_list:
  # ۱. مدل اصلی ابری (زمانی که اینترنت یا تانل برقرار است)
  - model_name: smart-coder
    litellm_params:
      model: anthropic/claude-3-7-sonnet-20250219
      api_key: "YOUR_API_KEY"
      timeout: 5 # اگر در ۵ ثانیه جواب نداد یعنی اینترنت قطع شده است!

  # ۲. مدل پشتیبان ۱۰۰٪ آفلاین روی سیستم شخصی (Fallback)
  - model_name: local-coder-fallback
    litellm_params:
      model: ollama/qwen2.5-coder:14b
      api_base: http://localhost:11434

router_settings:
  fallbacks: [{"smart-coder": ["local-coder-fallback"]}]
  num_retries: 1
```

اکنون در Cline و n8n، فقط نام مدل `smart-coder` را وارد می‌کنید؛ سیستم شما در هر شرایطی (اینترنت آزاد، اینترنت ملی، یا قطعی کامل و مطلق) بدون توقف به کار خود ادامه می‌دهد!

---

# بخش پنجم: چک‌لیست نهایی آماده‌سازی (همین امروز اجرا کنید)

قبل از اینکه اینترنت خود را برای شروع دوره قطع کنید یا اختلالی رخ دهد، این ۵ مورد را روی سیستم خود تیک بزنید:

1. [ ] **موتورهای هوش مصنوعی آفلاین:** نصب `Ollama` و دانلود مدل‌های `qwen2.5-coder`، `deepseek-r1` و `nomic-embed-text`.
2. [ ] **محیط Vibe Coding آفلاین:** نصب افزونه‌های `Cline` و `Continue` در VS Code + ساخت پروژه قالب جامع با `pnpm` برای کش شدن تمام پکیج‌های React/Next.js/Tailwind در هارد.
3. [ ] **موتور تصویر و صوت آفلاین:** دانلود نسخه Portable نرم‌افزار `ComfyUI` به همراه وزن مدل `Flux.1` (یا `SDXL`) در پوشه مدل‌ها.
4. [ ] **پشته اتوماسیون آفلاین:** اجرای دستور `docker pull` و `docker save` برای ایمیج‌های `n8nio/n8n`، `postgres` و `qdrant` و بالا آوردن `docker-compose.yml` بالا.
5. [ ] **مستندات آفلاین:** نصب نرم‌افزار **Zeal** (`https://zealdocs.org/`) و دانلود Docsetهای `React`, `Next.js`, `Tailwind_CSS`, `TypeScript`, `Python_3`, `FastAPI`, `Docker` و `PostgreSQL` تا در زمان کدنویسی آفلاین، تمام رفرنس‌ها را در کسری از ثانیه روی سیستم خود جستجو کنید.