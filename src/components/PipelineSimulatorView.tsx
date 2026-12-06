import React, { useState, useEffect, useRef } from 'react';
import { Play, RotateCcw, Download, CheckCircle2, Trash2, Wifi, ShieldCheck } from 'lucide-react';
import { COURSES_CATALOG, GIT_REPOSITORIES, DIRECT_FILES_AND_INSTALLERS } from '../data/catalogData';
import {
  ScriptCustomConfig,
  generateMegaMultiMegabytePythonScript,
} from '../utils/scriptGenerator';

interface PipelineSimulatorViewProps {
  config: ScriptCustomConfig;
  onChangeConfig: (cfg: ScriptCustomConfig) => void;
}

const MAIN_MENU_OPTIONS = [
  {
    id: 1,
    title: 'گزینه ۱: حالت تست (نمونه ۱ تا ۲ مگابایتی)',
    subtitle: '۱۲ ثانیه اول ویدیوها با کیفیت پایین + ۸ خط اول زیرنویس و دوبله فارسی',
    details:
      'برای تست سلامت کل پایپلاین با مصرف فقط ۱۰۰ تا ۲۰۰ مگابایت؛ تمام فایل‌های ایجادشده را در test_mode_manifest.json ثبت می‌کند.',
  },
  {
    id: 2,
    title: 'گزینه ۲: اجرای کامل همه‌چیز (۵۷ ویدیو + مخزن بقا آفلاین)',
    subtitle: 'دانلود کامل ۵۷ ویدیو (480p/720p)، زیرنویس، ترجمه SubFlow AI، دوبله WSOLA و تمام مدل‌ها',
    details:
      'دانلود کامل ۳۶ ویدیوی نقشه راه + ۲۱ ویدیوی مایکروسافت، ۱۲ مخزن گیت، ۶۲ پکیج پایتون (Wheels)، کتاب‌های PDF، دیتاست‌ها و ۵ مدل GGUF.',
  },
  {
    id: 3,
    title: 'گزینه ۳: پاکسازی یک‌جای فایل‌های تست',
    subtitle: 'حذف ایمن تمام فایل‌ها و پوشه‌های تست گزینه ۱ بدون دست زدن به فایل‌های اصلی',
    details:
      'مانیفست test_mode_manifest.json و پوشه‌های موقت _dub_cache را می‌خواند و تمام فایل‌های تست را یک‌جا پاک می‌کند.',
  },
  {
    id: 4,
    title: 'گزینه ۴: حالت ویژه ویدیوها و ترجمه (بدون مدل‌های سنگین)',
    subtitle: 'فقط ویدیوها، زیرنویس، دوبله فارسی و ترجمه کتاب‌ها + لینک مستقیم برای گوشی',
    details:
      'دانلود مدل‌های سنگین GGUF، نصبی‌ها و Wheels را رد کرده و لینک مستقیم آن‌ها را در PHONE_DIRECT_DOWNLOAD_LINKS.txt می‌گذارد (افزونه‌های VSIX را هم خودکار رد می‌کند).',
  },
  {
    id: 5,
    title: 'گزینه ۵: ترمیم هوشمند و ادغام آفلاین فایل‌ها',
    subtitle: 'بررسی موارد جاافتاده، حذف فایل‌های خراب، تکمیل صوت و ادغام در ready/video_XX/',
    details:
      'اسکن کامل هر ۵۷ درس، حذف خودکار قطعات صوتی خراب (<100B) یا فایل‌های ناقص، دریافت بخش‌های جاافتاده و ادغام نهایی صدا و تصویر با حذف قطعات موقت.',
  },
];

const NETWORK_SUBMENU_OPTIONS = [
  {
    id: 1,
    title: 'حالت ۱: اتصال هوشمند خودکار ۵ مرحله‌ای (ADB + PdaNet+ + Proton VPN)',
    description:
      '۱. روشن کردن JumpJumpVPN (یا Psiphon به عنوان پلن B) روی گوشی، بستن تبلیغ ۱۰ ثانیه‌ای با KEYCODE_BACK و Pull-to-Refresh · ۲. روشن کردن تترینگ USB در PdaNet+ و بررسی tun0 · ۳. بستن وضعیت گیرکرده Proton VPN · ۴. اتصال PdaNetPC.exe در System Tray · ۵. اتصال مجدد Proton VPN لپ‌تاپ.',
  },
  {
    id: 2,
    title: 'حالت ۲: اتصال دستی توسط کاربر (بدون هیچ‌گونه دستکاری شبکه)',
    description:
      'تنظیم SKIP_AUTOMATED_NETWORK = True در ابتدای تمام توابع شبکه و حلقه مانیتورینگ ۲۰ ثانیه‌ای؛ اسکریپت مطلقاً به گوشی، ADB، PdaNet یا Proton VPN دست نمی‌زند و در صورت قطع اینترنت فقط صبر می‌کند تا کاربر وصل کند.',
  },
];

export const PipelineSimulatorView: React.FC<PipelineSimulatorViewProps> = ({
  config,
  onChangeConfig,
}) => {
  const [selectedMainOption, setSelectedMainOption] = useState<number>(
    config.defaultMainOption === 'prompt' ? 2 : Number(config.defaultMainOption)
  );
  const [selectedNetOption, setSelectedNetOption] = useState<number>(
    config.defaultNetOption === 'prompt' ? 2 : Number(config.defaultNetOption)
  );
  const [isRunning, setIsRunning] = useState(false);
  const [currentVideoIdx, setCurrentVideoIdx] = useState(1);
  const [videoProgressPct, setVideoProgressPct] = useState(0);
  const [workerVideoIdx, setWorkerVideoIdx] = useState(0);
  const [workerStage, setWorkerStage] = useState<string>('آماده دریافت زیرنویس از صف Producer');
  const [logs, setLogs] = useState<string[]>([
    '[آماده] گزینه منوی اصلی و حالت شبکه را انتخاب کنید و دکمه «اجرای پایپلاین» را بزنید.',
  ]);
  const [testManifestCount, setTestManifestCount] = useState(6);
  const timerRef = useRef<number | null>(null);

  const appendLog = (msg: string) => {
    const ts = new Date().toLocaleTimeString('fa-IR', { hour12: false });
    setLogs((prev) => [...prev.slice(-45), `[${ts}] ${msg}`]);
  };

  useEffect(() => {
    return () => {
      if (timerRef.current) window.clearInterval(timerRef.current);
    };
  }, []);

  const handleStartSimulation = () => {
    if (timerRef.current) window.clearInterval(timerRef.current);

    if (selectedMainOption === 3) {
      setIsRunning(false);
      setLogs([
        '[INFO] شروع پاکسازی کامل فایل‌ها و پوشه‌های حالت تست (گزینه ۳)...',
        `[INFO] خواندن فایل D:\\ai_project\\test_mode_manifest.json (${testManifestCount} آیتم ثبت‌شده)...`,
        '[INFO] حذف فایل‌های *_test_sample.mp4، *.fa.srt و پوشه‌های موقت _dub_cache...',
        '[OK] ✓ پاکسازی فایل‌های تست کامل شد: تمام فایل‌های تست بدون دست زدن به فایل‌های اصلی حذف شدند.',
      ]);
      setTestManifestCount(0);
      return;
    }

    setIsRunning(true);
    setCurrentVideoIdx(1);
    setVideoProgressPct(15);
    setWorkerVideoIdx(0);

    const initialLogs: string[] = [
      `[INFO] بررسی دسترسی ادمین ویندوز (elevate_to_admin_if_needed با مدیریت صحیح SystemExit: 0)...`,
      `[INFO] آماده‌سازی دایرکتوری‌های پایه در مسیر ${config.baseDir}...`,
    ];

    if (selectedNetOption === 2) {
      initialLogs.push(
        '[OK] ✓ [حالت ۲: اتصال دستی] SKIP_AUTOMATED_NETWORK = True فعال شد. هیچ دستوری به ADB، PdaNet یا Proton VPN ارسال نمی‌شود.'
      );
    } else {
      initialLogs.push(
        '[INFO] [حالت ۱: اتصال ۵ مرحله‌ای] ۱/۵ روشن کردن JumpJumpVPN در گوشی، مکث ۱۰.۵ ثانیه‌ای تبلیغ + KEYCODE_BACK و بررسی tun0...',
        '[INFO] [حالت ۱: اتصال ۵ مرحله‌ای] ۲/۵ فعال‌سازی USB Tether در PdaNet+ گوشی و تایید برقراری tun0...',
        '[INFO] [حالت ۱: اتصال ۵ مرحله‌ای] ۳/۵ بستن فرآیندهای گیرکرده Proton VPN + ۴/۵ اتصال PdaNetPC در System Tray + ۵/۵ اتصال مجدد Proton VPN...'
      );
    }

    initialLogs.push(
      '[INFO] آپدیت خودکار yt-dlp به آخرین نسخه روز و بارگذاری فایل کوکی D:\\ai_project\\cookies.txt...'
    );

    if (selectedMainOption === 4) {
      initialLogs.push(
        '[OK] ✓ [گزینه ۴: ویژه ویدیو و ترجمه] فایل D:\\ai_project\\PHONE_DIRECT_DOWNLOAD_LINKS.txt ساخته شد (شامل لینک مستقیم ۵ مدل GGUF، نصبی‌ها و ۱۲ مخزن گیت).',
        '[INFO] رد کردن خودکار افزونه‌های VSIX (ms-python, jupyter, ruff, cline) به دلیل نصب بودن VS Code روی سیستم.'
      );
    } else if (selectedMainOption === 1) {
      initialLogs.push(
        '[INFO] [گزینه ۱: حالت تست] دانلود نمونه ۱۲ ثانیه‌ای (*00:00:00-00:00:12) و ۸ خط اول زیرنویس و ثبت در test_mode_manifest.json...'
      );
      setTestManifestCount(12);
    } else {
      initialLogs.push(
        `[INFO] [گزینه ۲: اجرای کامل] دانلود فایل‌های مستقیم با aria2c (-x 16 -s 16)، کلون ۱۲ مخزن گیت و ۶۲ پکیج پایتون...`
      );
    }

    const firstVid = COURSES_CATALOG[0];
    initialLogs.push(
      `[INFO] [1/57 | کل دوره: 1.8%] شروع دانلود با yt-dlp (--concurrent-fragments 8 --sub-lang en --ignore-errors): ${firstVid.id} - ${firstVid.title}`
    );

    setLogs(initialLogs);

    timerRef.current = window.setInterval(() => {
      setVideoProgressPct((prevPct) => {
        if (prevPct < 100) {
          const nextPct = Math.min(100, prevPct + 25);
          return nextPct;
        }
        return 20;
      });

      setCurrentVideoIdx((prevIdx) => {
        const nextIdx = prevIdx < COURSES_CATALOG.length ? prevIdx + 1 : 1;
        const finishedVid = COURSES_CATALOG[prevIdx - 1];
        const currentVid = COURSES_CATALOG[nextIdx - 1];
        setWorkerVideoIdx(prevIdx);
        setWorkerStage(
          `ترجمه SubFlow AI (دسته‌های ۳۵تایی) + دوبله فارسی با صدای فرید (${config.voiceName}) و الگوریتم WSOLA -> ${finishedVid.id}_dubbed_fa.wav`
        );
        appendLog(
          `[OK] ✓ [ورکر پس‌زمینه ${prevIdx}/57] فایل دوبله یکپارچه ${finishedVid.id}_dubbed_fa.wav ساخته شد و پوشه _dub_cache پاک گردید.`
        );
        appendLog(
          `[INFO] [${nextIdx}/57 | کل دوره: ${((nextIdx / 57) * 100).toFixed(1)}%] دانلود موازی ویدیوی بعدی: ${currentVid.title}`
        );
        return nextIdx;
      });
    }, 1800);
  };

  const handleStopSimulation = () => {
    if (timerRef.current) window.clearInterval(timerRef.current);
    setIsRunning(false);
    appendLog('[INFO] شبیه‌سازی متوقف شد. تمام مراحل انجام‌شده در pipeline_checkpoint.json ذخیره گردید.');
  };

  const handleExportConfiguredScript = () => {
    const updatedCfg: ScriptCustomConfig = {
      ...config,
      defaultMainOption: String(selectedMainOption) as ScriptCustomConfig['defaultMainOption'],
      defaultNetOption: String(selectedNetOption) as ScriptCustomConfig['defaultNetOption'],
    };
    onChangeConfig(updatedCfg);
    const megaPy = generateMegaMultiMegabytePythonScript(updatedCfg);
    const blob = new Blob([megaPy], { type: 'text/x-python;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `ai_course_pipeline_mode${selectedMainOption}_net${selectedNetOption}.py`;
    a.rel = 'noopener';
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    setTimeout(() => {
      try {
        URL.revokeObjectURL(url);
      } catch {
        // ignore
      }
    }, 120_000);
    appendLog(
      `[OK] ✓ اسکریپت کامل ازپیش‌تنظیم‌شده روی گزینه ${selectedMainOption} و حالت شبکه ${selectedNetOption} دانلود شد.`
    );
  };

  const activeVideo = COURSES_CATALOG[currentVideoIdx - 1] || COURSES_CATALOG[0];
  const overallCoursePct = ((currentVideoIdx / COURSES_CATALOG.length) * 100).toFixed(1);

  return (
    <div className="space-y-6">
      {/* Clear Clarification Banner about Browser Simulator vs Laptop Execution */}
      <div className="border border-blue-800/60 bg-blue-950/30 rounded-xl px-4 py-3 flex flex-col sm:flex-row sm:items-center justify-between gap-3 text-xs text-slate-200">
        <div className="flex items-center gap-2.5">
          <ShieldCheck className="w-4 h-4 text-blue-400 shrink-0" />
          <span>
            <strong>راهنمای اجرا:</strong> این بخش <strong>شبیه‌ساز زنده محیط مرورگر</strong> برای پیش‌نمایش عملکرد ۴ گزینه و تردهای موازی است. برای ذخیره واقعی ویدیوها و مدل‌ها روی هارد لپ‌تاپ در پوشه{' '}
            <code dir="ltr" className="text-blue-300 font-mono">D:\ai_project</code>، فایل اسکریپت را دانلود کرده و در CMD ویندوز با دستور{' '}
            <code dir="ltr" className="text-emerald-300 font-mono">python ai_course_master_pipeline.py</code> اجرا کنید.
          </span>
        </div>
        <button
          type="button"
          onClick={handleExportConfiguredScript}
          className="flex items-center gap-1.5 px-3 py-1.5 bg-blue-600 hover:bg-blue-500 text-white font-semibold rounded-lg transition-colors cursor-pointer whitespace-nowrap shrink-0"
        >
          <Download className="w-3.5 h-3.5 shrink-0" />
          <span>دانلود اسکریپت آماده اجرا روی لپ‌تاپ (.py)</span>
        </button>
      </div>

      {/* Main 4 Options Selection */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
        <div className="lg:col-span-7 border border-slate-800 bg-slate-900/70 rounded-xl p-6 space-y-4">
          <div className="flex items-center justify-between">
            <h2 className="text-lg font-bold text-white">
              الف) انتخاب یکی از ۴ گزینه اصلی برنامه
            </h2>
            <span className="text-xs text-slate-400 font-mono tabular-nums">
              گزینه انتخاب‌شده: {selectedMainOption} از 4
            </span>
          </div>

          <div className="space-y-3">
            {MAIN_MENU_OPTIONS.map((opt) => {
              const isSelected = selectedMainOption === opt.id;
              return (
                <button
                  key={opt.id}
                  type="button"
                  onClick={() => setSelectedMainOption(opt.id)}
                  className={`w-full text-right p-4 rounded-xl border transition-colors cursor-pointer ${
                    isSelected
                      ? 'bg-blue-950/50 border-blue-500 text-white'
                      : 'bg-slate-950/70 border-slate-800 text-slate-300 hover:border-slate-700'
                  }`}
                >
                  <div className="flex items-center justify-between gap-2">
                    <span className="font-semibold text-sm text-white">{opt.title}</span>
                    <span className="text-xs font-mono text-blue-400 shrink-0">
                      {isSelected ? 'انتخاب شده ✓' : `گزینه ${opt.id}`}
                    </span>
                  </div>
                  <p className="text-xs text-blue-300 mt-1">{opt.subtitle}</p>
                  <p className="text-xs text-slate-400 mt-1.5 leading-relaxed">{opt.details}</p>
                </button>
              );
            })}
          </div>
        </div>

        {/* Network Submenu + Action Controls */}
        <div className="lg:col-span-5 border border-slate-800 bg-slate-900/70 rounded-xl p-6 flex flex-col justify-between space-y-6">
          <div className="space-y-4">
            <div className="flex items-center justify-between">
              <h2 className="text-lg font-bold text-white">
                ب) زیرمنوی نحوه اتصال به اینترنت
              </h2>
              <Wifi className="w-4 h-4 text-blue-400" />
            </div>

            <div className="space-y-3">
              {NETWORK_SUBMENU_OPTIONS.map((net) => {
                const isSelected = selectedNetOption === net.id;
                return (
                  <button
                    key={net.id}
                    type="button"
                    onClick={() => setSelectedNetOption(net.id)}
                    className={`w-full text-right p-4 rounded-xl border transition-colors cursor-pointer ${
                      isSelected
                        ? 'bg-blue-950/50 border-blue-500 text-white'
                        : 'bg-slate-950/70 border-slate-800 text-slate-300 hover:border-slate-700'
                    }`}
                  >
                    <div className="flex items-center justify-between gap-2">
                      <span className="font-semibold text-sm text-white">{net.title}</span>
                      <span className="text-xs font-mono text-blue-400 shrink-0">
                        {isSelected ? 'فعال ✓' : `حالت ${net.id}`}
                      </span>
                    </div>
                    <p className="text-xs text-slate-400 mt-2 leading-relaxed">{net.description}</p>
                  </button>
                );
              })}
            </div>
          </div>

          {/* Execution & Export Controls */}
          <div className="pt-4 border-t border-slate-800 space-y-3">
            <div className="flex flex-wrap items-center gap-3">
              {!isRunning ? (
                <button
                  type="button"
                  onClick={handleStartSimulation}
                  className="flex-1 flex items-center justify-center gap-2 px-4 py-3 bg-blue-600 hover:bg-blue-500 text-white text-sm font-semibold rounded-lg transition-colors cursor-pointer whitespace-nowrap"
                >
                  {selectedMainOption === 3 ? (
                    <>
                      <Trash2 className="w-4 h-4 shrink-0" />
                      <span>اجرای پاکسازی فایل‌های تست (گزینه ۳)</span>
                    </>
                  ) : (
                    <>
                      <Play className="w-4 h-4 shrink-0" />
                      <span>شروع شبیه‌سازی پایپلاین (گزینه {selectedMainOption})</span>
                    </>
                  )}
                </button>
              ) : (
                <button
                  type="button"
                  onClick={handleStopSimulation}
                  className="flex-1 flex items-center justify-center gap-2 px-4 py-3 bg-amber-600 hover:bg-amber-500 text-white text-sm font-semibold rounded-lg transition-colors cursor-pointer whitespace-nowrap"
                >
                  <RotateCcw className="w-4 h-4 shrink-0" />
                  <span>توقف و ذخیره در چک‌پوینت (Resume)</span>
                </button>
              )}

              <button
                type="button"
                onClick={handleExportConfiguredScript}
                className="flex items-center justify-center gap-2 px-4 py-3 bg-slate-800 hover:bg-slate-700 text-slate-100 text-xs font-medium rounded-lg border border-slate-700 transition-colors cursor-pointer whitespace-nowrap shrink-0"
              >
                <Download className="w-4 h-4 text-blue-400 shrink-0" />
                <span>دانلود اسکریپت قفل‌شده روی این حالت</span>
              </button>
            </div>
          </div>
        </div>
      </div>

      {/* Live Producer-Consumer Parallel Monitor & Console */}
      <div className="border border-slate-800 bg-slate-900/70 rounded-xl p-6 space-y-5">
        <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-2">
          <h3 className="text-base font-bold text-white">
            مانیتور زنده معماری موازی (Producer-Consumer) و پیشرفت کل دوره
          </h3>
          <div className="flex flex-wrap items-center gap-2 text-xs text-slate-400 font-mono tabular-nums">
            <span className="whitespace-nowrap">ویدیوی فعلی: [{currentVideoIdx}/57]</span>
            <span aria-hidden="true">·</span>
            <span className="whitespace-nowrap">پیشرفت کل دوره: {overallCoursePct}%</span>
            <span aria-hidden="true">·</span>
            <span className="whitespace-nowrap">مخازن گیت: {GIT_REPOSITORIES.length}</span>
            <span aria-hidden="true">·</span>
            <span className="whitespace-nowrap">فایل‌های مستقیم: {DIRECT_FILES_AND_INSTALLERS.length}</span>
          </div>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {/* Thread 1: Producer (yt-dlp Downloader) */}
          <div className="p-4 rounded-lg bg-slate-950 border border-slate-800 space-y-2.5">
            <div className="flex items-center justify-between gap-2 text-xs">
              <div className="flex flex-wrap items-center gap-1.5">
                <span className="font-semibold text-blue-400 whitespace-nowrap">
                  ترد ۱ (Producer): دانلودر ویدیو و زیرنویس
                </span>
                <code
                  dir="ltr"
                  className="px-1.5 py-0.5 bg-slate-900 border border-slate-800 rounded text-[11px] text-blue-300 font-mono whitespace-nowrap"
                >
                  yt-dlp --concurrent-fragments 8
                </code>
              </div>
              <span dir="ltr" className="font-mono text-slate-200 font-semibold tabular-nums whitespace-nowrap shrink-0">
                {videoProgressPct}%
              </span>
            </div>
            <p className="text-xs text-slate-200 truncate font-mono" dir="ltr">
              [{currentVideoIdx}/57] {activeVideo.phaseOrSection} / {activeVideo.id}: {activeVideo.title}
            </p>
            <div className="w-full h-2 bg-slate-800 rounded-full overflow-hidden">
              <div
                className="h-full bg-blue-500 transition-transform duration-150 origin-right"
                style={{ transform: `scaleX(${videoProgressPct / 100})` }}
              />
            </div>
          </div>

          {/* Thread 2: Consumer (SubFlow AI + WSOLA Dubbing Worker) */}
          <div className="p-4 rounded-lg bg-slate-950 border border-slate-800 space-y-2.5">
            <div className="flex items-center justify-between gap-2 text-xs">
              <span className="font-semibold text-emerald-400">
                ترد ۲ (Consumer Worker): موتور SubFlow AI + دوبله فارسی WSOLA
              </span>
              <span
                dir="ltr"
                className="px-2 py-0.5 bg-emerald-950/60 border border-emerald-800/70 rounded font-mono text-[11px] text-emerald-300 tabular-nums whitespace-nowrap shrink-0"
              >
                {workerVideoIdx > 0 ? `Video ${workerVideoIdx}/57` : 'Ready'}
              </span>
            </div>
            <p className="text-xs text-slate-300 truncate">{workerStage}</p>
            <div className="flex flex-wrap items-center justify-between gap-2 text-xs text-slate-400">
              <div className="flex items-center gap-1.5">
                <CheckCircle2 className="w-3.5 h-3.5 text-emerald-400 shrink-0" />
                <span>خروجی تک‌فایل مستر:</span>
              </div>
              <code
                dir="ltr"
                className="px-1.5 py-0.5 bg-slate-900 border border-slate-800 rounded text-[11px] text-slate-200 font-mono whitespace-nowrap"
              >
                video_{String(workerVideoIdx || 1).padStart(2, '0')}_dubbed_fa.wav (24000Hz Mono 16-bit)
              </code>
            </div>
          </div>
        </div>

        {/* Live Terminal Output */}
        <div
          dir="rtl"
          className="bg-slate-950 border border-slate-800 rounded-lg p-4 h-56 overflow-y-auto font-mono text-xs space-y-1.5 text-slate-300"
        >
          {logs.map((line, idx) => (
            <div
              key={idx}
              className={`leading-relaxed break-words ${
                line.includes('[OK]')
                  ? 'text-emerald-400'
                  : line.includes('[WARN]')
                  ? 'text-amber-300'
                  : 'text-slate-300'
              }`}
            >
              {line}
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};
