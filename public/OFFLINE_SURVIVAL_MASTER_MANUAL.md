# کتاب مرجع جامع و خودآموز بقا در قطعی اینترنت (۱۰۰٪ آفلاین - از صفر مطلق تا تخصص کامل)
## OFFLINE SURVIVAL MASTER MANUAL (v6.0 - ZERO-ASSUMPTION FIRST-PRINCIPLES EDITION)

این راهنما با این فرض نوشته شده است که شما از قبل هیچ اطلاعی از مسیر پوشه‌ها، نام فایل‌ها، نحوه کار با خط فرمان، یا ترتیب مطالعه ندارید، اما می‌خواهید همه‌چیز را به صورت **ریشه‌ای، عمیق، مفهومی (از اصول اولیه / First Principles) و همراه با انجام عملی روی لپ‌تاپ خودتان** یاد بگیرید و در زمان قطعی کامل اینترنت، ۱۰۰٪ بی‌نیاز از شبکه باشید.

---

## فصل اول: نقشه کلان هارد دیسک شما — چه چیزهایی دارید و هر کدام دقیقاً کجاست؟

کل مجموعه علمی و عملی شما شامل **۵ اکوسیستم آموزشی کامل** است که تمام ویدیوهای آن‌ها دارای **زیرنویس فارسی** و **فایل صوتی دوبله فارسی استودیویی (Farsi Dub Studio v5.5)** هستند:

### ۱. مجموعه اول: دانشگاه هاروارد (`Harvard CS50 Complete Offline Ecosystem`)
- **مسیر روی هارد:** `J:\cs50_project` (یا `D:\cs50_project`)
- **محتوا:** ۱۱ دوره کامل علوم کامپیوتر دانشگاه هاروارد:
  - `cs50_x`: دوره مادر و بنیادی علوم کامپیوتر هاروارد (۱۱ هفته: از صفر مطلق، باینری، زبان C، حافظه و اشاره‌گرها، ساختمان داده‌ها، الگوریتم‌ها، پایتون، SQL و وب)
  - `cs50\01_CS50P_Python`: دوره جامع برنامه‌نویسی پایتون هاروارد (۱۰ هفته)
  - `cs50\02_CS50W_Web_Programming`: برنامه‌نویسی وب با پایتون (Django) و جاوا اسکریپت (۹ هفته)
  - `cs50\03_CS50SQL_Databases`: مهندسی پایگاه‌های داده و زبان SQL (۷ هفته)
  - `cs50\04_CS50AI_Artificial_Intelligence`: مبانی هوش مصنوعی با پایتون (۷ هفته)
  - `cs50\05_CS50Cybersecurity`: امنیت سایبری هاروارد (۵ هفته)
  - `cs50\06_CS50G_Game_Development`: مهندسی ساخت بازی‌های کامپیوتری با Lua و C#/Unity (۱۲ هفته)
  - `cs50\07_CS50M_Mobile_App_React_Native`: ساخت اپلیکیشن موبایل با React Native (۱۳ جلسه)
  - `cs50\08_CS50B_Business_Professionals`: علوم کامپیوتر برای مدیران و معماران سیستم (۶ هفته)
  - `cs50\09_CS50T_Technology`: درک عمیق سخت‌افزار، اینترنت، مالتی‌مدیا و تکنولوژی (۶ هفته)
  - `cs50\10_CS50_R_Data_Science`: تحلیل داده و آمار با زبان R (۷ هفته)
- **محل ذخیره ویدیو و دوبله فارسی در هر درس CS50:**
  - داخل پوشه هر دوره -> `Videos\video_01` تا `Videos\video_XX`
  - فایل ویدیو: `video_00.mp4` | فایل صوت دوبله فارسی: `sub_00_en_tarjome_dubbed.wav`
  - جزوات و سورس‌کدهای تمرین هر هفته: داخل پوشه `materyals\week_00` تا `week_XX`

### ۲. مجموعه دوم: دوره تسلط کامل بر لپ‌تاپ، CMD (`cd`)، PowerShell، داکر و آنلاین کردن سایت
- **مسیر روی هارد:** `D:\laptop_hosting_project`
- **محتوا:** ۳۶ درس عمیق و کاربردی در ۷ فاز + کتاب مرجع فارسی «چرا و چطور؟» برای تک‌تک دروس:
  - `Phase_01`: معماری ویندوز، درایوها، مسیرهای مطلق و نسبی، متغیر `PATH`، پسوند فایل‌ها و Task Manager
  - `Phase_02`: تسلط کامل بر `cd` و `cd /d`، مدیریت فایل با `robocopy`، عیب‌یابی پورت با `netstat` و `taskkill`، لوله‌کشی `2>&1` و نوشتن اسکریپت‌های `.bat`
  - `Phase_03`: لوله‌کشی آبجکت‌ها در PowerShell، درایوهای مجازی `Env:` و `Cert:`، تست پورت با `Test-NetConnection`، باز کردن فایروال و اسکریپت‌های `.ps1`
  - `Phase_04`: نحوه کارکرد وب‌سرور و پورت‌های 80/443، نصب Nginx و Caddy روی لپ‌تاپ، دور زدن CGNAT اینترنت خانگی/سیم‌کارت با Cloudflare Tunnel و پایداری ۲۴ ساعته با PM2/NSSM
  - `Phase_05`: اجاره سرور مجازی VPS، اتصال با SSH و انتقال فایل با `scp`، دستورات لینوکس، اتصال دامنه و DNS، و دریافت گواهی رایگان HTTPS با Let's Encrypt
  - `Phase_06`: مبانی سرور لینوکس با جادی، تفاوت سرور ایران و خارج، مفهوم کانتینر در برابر VM، `Image/Container/Volume`، `docker-compose.yml`، شبکه داکر و راز آدرس `http://host.docker.internal:8765` و `extra_hosts` در لینوکس
  - `Phase_07`: معماری میکروسرویس `n8n` + `scraper` + `ai_bridge.py`، تفاوت Polling `getUpdates` با Webhook، حذف Timeout و چرخش کلید/مدل، جلوگیری از تکرار با `projects_db.json`، سرویس ۲۴ ساعته `systemd` و زمان‌بندی `crontab -e`
- **محل کتاب دایره‌المعارف فارسی «چرا و چطور؟»:**
  - `D:\laptop_hosting_project\00_Vault\03_Why_And_How_Reference_Guides\MASTER_WHY_AND_HOW_ENCYCLOPEDIA_FA.md`

### ۳. مجموعه سوم: دوره ۳۰ قدمی طراحی و مهندسی سایت از ریشه (`Web Development First-Principles`)
- **مسیر روی هارد:** `J:\web_project` (یا `D:\web_project`)
- **محتوا:** ۳۰ گام متوالی (`Step_01` تا `Step_30`) از صفر مطلق تا مهندسی فول‌استک و معماری سیستم:
  - **فرانت‌اند پایه و مدرن:** `Step_01_HTML_CSS_Responsive`, `Step_02_JavaScript`, `Step_03_Git_GitHub`, `Step_05_TailwindCSS`, `Step_06_React`, `Step_07_TypeScript`, `Step_08_Nextjs`
  - **طراحی رابط کاربری و گرافیک سه‌بعدی:** `Step_10_UI_UX_Figma_Lunacy`, `Step_11_Web_Design_Principles`, `Step_12_Threejs_WebGL`
  - **مهندسی بک‌اند و دیتابیس:** `Step_13_Nodejs`, `Step_14_Expressjs`, `Step_15_PostgreSQL`, `Step_16_MongoDB`, `Step_17_Prisma_ORM`, `Step_23_WebSockets_SocketIO`, `Step_24_Redis_Caching`
  - **امنیت، تست، دوآپس و پرفورمنس:** `Step_09_AI_Workflow`, `Step_18_Auth_Security`, `Step_19_Testing`, `Step_20_Docker`, `Step_21_Linux_CLI`, `Step_22_CI_CD_GitHub_Actions`, `Step_25_Web_Performance`, `Step_26_Technical_SEO`, `Step_30_Specialization_Production`
  - **اکوسیستم وردپرس و کدنویسی اختصاصی قالب/افزونه:** `Step_04_WordPress_Basics`, `Step_27_WordPress_Theme_Development`, `Step_28_WordPress_Plugin_Development`, `Step_29_WooCommerce_Elementor`
- **محل ذخیره ویدیو و دوبله فارسی در هر قدم طراحی سایت:**
  - داخل پوشه هر قدم -> پوشه `play\video` (فایل `.mp4` + فایل `*_dubbed.wav` + زیرنویس فارسی در `play\tarjome`)

### ۴. مجموعه چهارم: دوره جامع مهندسی شبکه، امنیت سایبری و معماری پروتکل‌های ضد فیلترینگ
- **مسیر روی هارد:** `D:\network_sec_project`
- **محتوا:** ۱۰ فاز کامل (`Phase_01` تا `Phase_10`) شامل مبانی شبکه، Wireshark، لینوکس و پایتون شبکه، تست نفوذ، رمزنگاری، پروتکل‌های تانلینگ (Xray/VLESS/Sing-Box/WireGuard/Hysteria2)، مسیریابی پیشرفته BGP/OSPF/MPLS، فایروال هسته لینوکس `nftables`، امنیت Active Directory/Kerberos و مرکز عملیات امنیت (SOC/SIEM/Suricata/Zeek).

### ۵. مجموعه پنجم: دوره جامع متخصص هوش مصنوعی (`Master AI Specialist Ecosystem`)
- **مسیر روی هارد:** `D:\ai_project`
- **محتوا:** ۱۰ فاز تخصصی (`Phase_01` تا `Phase_10` شامل پایتون، ریاضیات 3Blue1Brown، تحلیل داده، یادگیری ماشین CS229، پای‌تورچ، ساخت GPT از صفر با کارپاتی، RAG و LoRA/QLoRA، ایجنت‌ها و MCP، مدل‌های استدلال‌گر DeepSeek-R1/GRPO، و **فاز ۱۰ تخصصی**: مدل‌های چندوجهی بینایی-زبان VLM، هسته‌های CUDA/Triton و FlashAttention، هم‌راستاسازی RLHF/DPO از صفر، هوش مصنوعی صوتی Whisper، کوانتیزه‌سازی INT8/NF4/AWQ/GGUF و ارزیابی/امنیت با RAGAS) + دوره ۲۱ درس مایکروسافت (`2_Microsoft_GenAI_21_Lessons`).

---

## فصل دوم: گاوصندوق مرکزی ابزارهای مشترک (`Zero-Duplication Central Offline Vault`)

برای اینکه هیچ نرم‌افزار، مفسر پایتون، کتابخانه یا مدل هوش مصنوعی دو بار دانلود نشود و هارد شما پر از فایل‌های تکراری نگردد، **یک گاوصندوق مرکزی اصلی** در مسیر زیر قرار دارد که تمام ۵ دوره از آن استفاده می‌کنند:

- **آدرس گاوصندوق مرکزی اصلی:** `D:\ai_project\00_Offline_Survival_Vault`
  - `01_python_wheels`: بیش از ۲۵۰ فایل `.whl` شامل تمامی پکیج‌های پایتون (`torch`, `transformers`, `fastapi`, `uvicorn`, `django`, `pytest`, `numpy`, `pandas`, `scikit-learn`, `langchain`, `langgraph`, `chromadb`, `faiss-cpu` و غیره)
  - `02_git_repositories`: سورس‌کد مخازن مرجع (`karpathy_nanoGPT`, `karpathy_micrograd`, `pytorch_deep_learning_bourke`, `microsoft_generative_ai_21_lessons`, `langgraph`, `vllm`, `deepseek_r1`)
  - `03_software_installers`: نصاب‌های پایه (`python-3.11.9-amd64.exe`, `Git-2.44.0-64-bit.exe`, `OllamaSetup.exe`, `zeal-0.9.1-portable-windows-x64.zip`)
  - `06_offline_datasets`: دیتاست‌های استاندارد تمرین (`california_housing.csv`, `iris_dataset.csv`, `titanic_train.csv`, `tiny_shakespeare.txt`)
  - `07_pretrained_models_and_gguf`: مدل‌های زبانی بزرگ آفلاین (`Qwen2.5-Coder-7B`, `DeepSeek-R1-Distill-Qwen-7B`, `Llama-3.1-8B`, `nomic-embed-text`)
- **ابزارهای اختصاصی CS50:** `J:\cs50_project\cs50\abzarha` (`w64devkit` کامپایلر C، مرورگر SQLite، محیط آمار R و RStudio، موتور بازی‌سازی LÖVE2D)
- **ابزارهای اختصاصی طراحی سایت:** `J:\web_project\abzarha` (`LunacySetup.exe` جایگزین آفلاین فیگما، `laragon-wamp.exe` سرور وردپرس، `wordpress-fa.zip`, `woocommerce.zip`, `elementor.zip`)

---

## فصل سوم: آموزش پخش هم‌زمان ویدیو (`*.mp4`) + صوت دوبله فارسی (`*.wav`) + زیرنویس فارسی

1. **در نرم‌افزار PotPlayer (پیشنهادی):**
   - کلید `F5` را بزنید -> به بخش `Audio` بروید -> گزینه `Load external audio` را روی `Load all matching audio files in folder` بگذارید.
   - یا پس از باز کردن فایل `.mp4`، فایل صوتی `.wav` کنار آن را با ماوس بکشید و داخل پنجره ویدیو رها کنید (Drag & Drop).
2. **در نرم‌افزار VLC Media Player:**
   - از منوی `Media -> Open Multiple Files` فایل `.mp4` را انتخاب کنید، تیک `Show more options` و سپس `Play another media synchronously` را بزنید و فایل `.wav` دوبله فارسی همان پوشه را اضافه نمایید.

---

## فصل چهارم: ترتیب طلایی مطالعه از روز اول تا تخصص کامل (گام‌به‌گام و مفهومی)

1. **گام اول (هفته ۱ و ۲):** دوره تسلط بر لپ‌تاپ، CMD (`cd`) و PowerShell (`D:\laptop_hosting_project` -> فازهای ۱، ۲ و ۳ + مطالعه کتاب `MASTER_WHY_AND_HOW_ENCYCLOPEDIA_FA.md`).
2. **گام دوم (هفته ۳ تا ۶):** مبانی علوم کامپیوتر، پایتون و SQL دانشگاه هاروارد (`J:\cs50_project` -> ابتدا `cs50_x`، سپس `01_CS50P_Python` و سپس `03_CS50SQL_Databases`).
3. **گام سوم (هفته ۷ تا ۱۲):** دوره وب هاروارد (`02_CS50W_Web_Programming`) و سپس ۳۰ قدم طراحی و مهندسی سایت از ریشه (`J:\web_project\Step_01` تا `Step_30`).
4. **گام چهارم (هفته ۱۳ و ۱۴):** آنلاین کردن سایت روی لپ‌تاپ شخصی، داکر (`Docker Compose` و `host.docker.internal:8765`)، سرویس‌های ۲۴ ساعته `systemd` و سرور اجاره‌ای VPS (`D:\laptop_hosting_project` -> فازهای ۴، ۵، ۶ و ۷).
5. **گام پنجم (هفته ۱۵ تا ۲۰):** امنیت سایبری هاروارد (`05_CS50Cybersecurity`) و سپس ۱۰ فاز کامل مهندسی شبکه، پروتکل‌های تانلینگ و مرکز عملیات امنیت (`D:\network_sec_project\Phase_01` تا `Phase_10`).
6. **گام ششم (هفته ۲۱ تا ۳۲):** مبانی هوش مصنوعی هاروارد (`04_CS50AI`) و سپس ۱۰ فاز کامل متخصص هوش مصنوعی (`D:\ai_project\Phase_01` تا `Phase_10`) به همراه دوره ۲۱ درس مایکروسافت (`2_Microsoft_GenAI_21_Lessons`).
