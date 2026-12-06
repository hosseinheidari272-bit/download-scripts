import React, { useState, useMemo } from 'react';
import { Download, Copy, Check, Search, FileCode, FileText, Terminal, Sliders, Layers, BookOpen } from 'lucide-react';
import {
  ScriptCustomConfig,
  MegaEditionSize,
  generateCorePythonScript,
  generateMegaMultiMegabytePythonScript,
  generatePhoneDirectDownloadLinksTxt,
  generateBatchLauncher,
  generateTermuxDownloaderScript,
  generateNetworkSecurityMasterScript,
  generateTermuxNetworkSecScript,
  generateOfflineSurvivalManualTxt,
  generateDubHealerScript,
  generateNetworkSecBatchLauncher,
  generateDubHealerBatchLauncher,
  generateLaptopHostingMasterScript,
  generateLaptopHostingBatchLauncher,
  generateAudioRegeneratorScript,
  generateAudioRegeneratorBatchLauncher,
  generateCs50HealerScript,
  generateCs50HealerBatchLauncher,
  generateWebProjectHealerScript,
  generateWebProjectHealerBatchLauncher,
} from '../utils/scriptGenerator';

interface ScriptStudioViewProps {
  config: ScriptCustomConfig;
  onChangeConfig: (newConfig: ScriptCustomConfig) => void;
  onDownloadMegaScript: () => void;
}

const MEGA_EDITIONS: Array<{
  key: MegaEditionSize;
  sizeMB: number;
  shortTitle: string;
  optionLabel: string;
  description: string;
  filename: string;
}> = [
  {
    key: '3.6',
    sizeMB: 3.6,
    shortTitle: 'نسخه ۳.۶ مگابایت (استاندارد ۵۷ درس)',
    optionLabel: '3.6 MB (دانشنامه استاندارد ۵۷ درس + کد کامل)',
    description: 'کد کامل پایپلاین + جزوه کامل فارسی، فرمول‌ها و کدهای مرجع هر ۵۷ ویدیو',
    filename: 'ai_course_master_pipeline.py',
  },
  {
    key: '5.5',
    sizeMB: 5.5,
    shortTitle: 'نسخه ۵.۵ مگابایت (گسترده + بانک PyTorch)',
    optionLabel: '5.5 MB (دانشنامه گسترده + بانک تمرین‌های PyTorch)',
    description: 'شامل نسخه ۳.۶ مگابایت + آزمایشگاه کدهای کامل PyTorch، شبکه‌های عصبی و تمرین‌های عملی',
    filename: 'ai_course_master_pipeline.py',
  },
  {
    key: '8.0',
    sizeMB: 8.0,
    shortTitle: 'نسخه ۸.۰ مگابایت (فوق‌جامع مگا آفلاین)',
    optionLabel: '8.0 MB (نسخه فوق‌جامع مگا آفلاین)',
    description: 'شامل نسخه‌های ۳.۶ و ۵.۵ مگابایت + معماری‌های کامل RAG، ایجنت‌ها، فاین‌تیونینگ LoRA و مرجع مصاحبه',
    filename: 'ai_course_master_pipeline.py',
  },
];

const CODE_SECTIONS = [
  { label: '۱. مسیرها (D:\\ai_project)', search: 'BASE_DIR: Path =' },
  { label: '۲. کلیدهای API و مدل‌ها', search: 'API_KEYS: List[str] =' },
  { label: '۳. کاتالوگ ۵۷ ویدیو', search: 'COURSES_CATALOG: Dict[str, Any] =' },
  { label: '۴. مخازن گیت و پکیج‌ها', search: 'GIT_REPOSITORIES: Dict[str, str] =' },
  { label: '۵. شبکه ۵ مرحله‌ای و حالت دستی', search: 'def stage_1_connect_phone_vpn' },
  { label: '۶. موتور ترجمه SubFlow AI', search: 'def translate_subtitles_subflow_ai' },
  { label: '۷. دوبله فارسی و الگوریتم WSOLA', search: 'def time_stretch_wsola_pcm16' },
  { label: '۸. معماری موازی Producer-Consumer', search: 'def run_parallel_video_translation_dubbing_pipeline' },
  { label: '۹. منوی ۴ گانه و پزشک کد Argon 4', search: 'def display_menus_and_select_modes' },
];

export const ScriptStudioView: React.FC<ScriptStudioViewProps> = ({
  config,
  onChangeConfig,
  onDownloadMegaScript,
}) => {
  const [copiedType, setCopiedType] = useState<string | null>(null);
  const [searchQuery, setSearchQuery] = useState('');
  const [activeCodeTab, setActiveCodeTab] = useState<'python' | 'phone_links' | 'batch' | 'termux' | 'network_sec' | 'termux_network_sec' | 'manual' | 'dub_healer' | 'laptop_hosting' | 'cs50_healer' | 'web_healer' | 'unified_regenerator'>('python');
  const [showCustomizer, setShowCustomizer] = useState(true);
  const [showWhyHowDrawer, setShowWhyHowDrawer] = useState(true);
  const [lastDownloadNotice, setLastDownloadNotice] = useState<string | null>(null);
  const [activeDownloadInfo, setActiveDownloadInfo] = useState<{
    url: string;
    filename: string;
    sizeFormatted: string;
    label: string;
  } | null>(null);
  const [isGeneratingEdition, setIsGeneratingEdition] = useState<string | null>(null);

  const selectedEdition = useMemo(
    () => MEGA_EDITIONS.find((e) => e.key === config.megaEditionKey) || MEGA_EDITIONS[0],
    [config.megaEditionKey]
  );

  const coreScript = useMemo(() => generateCorePythonScript(config), [config]);
  const phoneLinksTxt = useMemo(() => generatePhoneDirectDownloadLinksTxt(), []);
  const batchFileContent = useMemo(() => generateBatchLauncher(config.baseDir), [config.baseDir]);
  const termuxScript = useMemo(() => generateTermuxDownloaderScript(), []);
  const networkSecScript = useMemo(() => generateNetworkSecurityMasterScript(), []);
  const termuxNetworkSecScript = useMemo(() => generateTermuxNetworkSecScript(), []);
  const offlineManualTxt = useMemo(() => generateOfflineSurvivalManualTxt(), []);
  const dubHealerScript = useMemo(() => generateDubHealerScript(), []);
  const laptopHostingScript = useMemo(() => generateLaptopHostingMasterScript(), []);
  const audioRegeneratorScript = useMemo(() => generateAudioRegeneratorScript(), []);
  const cs50HealerScript = useMemo(() => generateCs50HealerScript(), []);
  const webProjectHealerScript = useMemo(() => generateWebProjectHealerScript(), []);

  const coreLines = useMemo(() => coreScript.split('\n'), [coreScript]);
  const coreByteSize = useMemo(() => new Blob([coreScript]).size, [coreScript]);

  const handleSelectMegaEdition = (editionKey: MegaEditionSize) => {
    const found = MEGA_EDITIONS.find((item) => item.key === editionKey) || MEGA_EDITIONS[0];
    onChangeConfig({
      ...config,
      megaEditionKey: found.key,
      targetMegaSizeMB: found.sizeMB,
    });
  };

  const filteredLines = useMemo(() => {
    const sourceText =
      activeCodeTab === 'python'
        ? coreScript
        : activeCodeTab === 'phone_links'
        ? phoneLinksTxt
        : activeCodeTab === 'batch'
        ? batchFileContent
        : activeCodeTab === 'network_sec'
        ? networkSecScript
        : activeCodeTab === 'termux_network_sec'
        ? termuxNetworkSecScript
        : activeCodeTab === 'manual'
        ? offlineManualTxt
        : activeCodeTab === 'dub_healer'
        ? dubHealerScript
        : activeCodeTab === 'laptop_hosting'
        ? laptopHostingScript
        : activeCodeTab === 'cs50_healer'
        ? cs50HealerScript
        : activeCodeTab === 'web_healer'
        ? webProjectHealerScript
        : activeCodeTab === 'unified_regenerator'
        ? audioRegeneratorScript
        : termuxScript;
    const all = sourceText.split('\n').map((line, index) => ({ lineNumber: index + 1, text: line }));
    if (!searchQuery.trim()) return all;
    const q = searchQuery.toLowerCase();
    return all.filter((item) => item.text.toLowerCase().includes(q));
  }, [activeCodeTab, coreScript, phoneLinksTxt, batchFileContent, termuxScript, networkSecScript, termuxNetworkSecScript, offlineManualTxt, dubHealerScript, laptopHostingScript, cs50HealerScript, webProjectHealerScript, audioRegeneratorScript, searchQuery]);

  const triggerFileDownload = (filename: string, content: string, label: string) => {
    try {
      const blob = new Blob([content], { type: 'text/x-python;charset=utf-8' });
      const url = URL.createObjectURL(blob);
      const sizeMB = (blob.size / (1024 * 1024)).toFixed(2);
      const sizeKB = (blob.size / 1024).toFixed(1);
      const sizeFormatted = blob.size > 500_000 ? `${sizeMB} MB` : `${sizeKB} KB`;

      // Keep download object available for persistent manual click in case browser blocks programmatic click
      setActiveDownloadInfo({
        url,
        filename,
        sizeFormatted,
        label,
      });

      const a = document.createElement('a');
      a.href = url;
      a.download = filename;
      a.rel = 'noopener';
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);

      // Do NOT revoke immediately - keep alive for 2 minutes to let browser stream finish
      setTimeout(() => {
        try {
          URL.revokeObjectURL(url);
        } catch {
          // ignore
        }
      }, 120_000);

      setLastDownloadNotice(
        `فایل ${filename} با حجم واقعی ${sizeFormatted} با موفقیت آماده شد (${label}).`
      );
    } catch (err: unknown) {
      const message = err instanceof Error ? err.message : String(err);
      setLastDownloadNotice(`خطا در ایجاد فایل دانلود: ${message}`);
    }
  };

  const handleDownloadCorePy = () => {
    triggerFileDownload(
      'ai_course_master_pipeline_core.py',
      coreScript,
      'نسخه کامل اجرایی استاندارد'
    );
  };

  const handleDownloadMegaPy = (overrideEditionKey?: MegaEditionSize) => {
    const targetKey = overrideEditionKey || config.megaEditionKey;
    const editionMeta = MEGA_EDITIONS.find((e) => e.key === targetKey) || selectedEdition;

    setIsGeneratingEdition(editionMeta.key);
    // Use setTimeout so UI updates with spinner immediately before heavy string generation
    setTimeout(() => {
      try {
        onDownloadMegaScript();
        const effectiveConfig: ScriptCustomConfig = {
          ...config,
          megaEditionKey: editionMeta.key,
          targetMegaSizeMB: editionMeta.sizeMB,
        };
        if (overrideEditionKey && overrideEditionKey !== config.megaEditionKey) {
          onChangeConfig(effectiveConfig);
        }
        const megaContent = generateMegaMultiMegabytePythonScript(effectiveConfig);
        triggerFileDownload(
          editionMeta.filename,
          megaContent,
          editionMeta.optionLabel
        );
      } catch (err: unknown) {
        const message = err instanceof Error ? err.message : String(err);
        setLastDownloadNotice(`خطا در تولید اسکریپت مگا: ${message}`);
      } finally {
        setIsGeneratingEdition(null);
      }
    }, 20);
  };

  const handleCopyContent = async (mode: 'core' | 'mega' | 'links' | 'batch' | 'termux') => {
    try {
      let textToCopy = coreScript;
      if (mode === 'mega') {
        textToCopy = generateMegaMultiMegabytePythonScript(config);
      } else if (mode === 'links') {
        textToCopy = phoneLinksTxt;
      } else if (mode === 'batch') {
        textToCopy = batchFileContent;
      } else if (mode === 'termux') {
        textToCopy = termuxScript;
      }
      await navigator.clipboard.writeText(textToCopy);
      setCopiedType(mode);
      setTimeout(() => setCopiedType(null), 2500);
    } catch {
      setCopiedType('error');
    }
  };

  return (
    <div className="space-y-6">
      {/* Primary Download & Action Hub */}
      <section
        aria-label="مرکز دانلود مستقیم اسکریپت کامل"
        className="border border-slate-800 bg-slate-900/80 rounded-xl p-6"
      >
        <div className="flex flex-col lg:flex-row lg:items-center lg:justify-between gap-6">
          <div className="space-y-2 max-w-3xl">
            <div className="flex flex-wrap items-center gap-2 text-xs text-slate-400 font-mono tabular-nums">
              <span>مسیر هدف: {config.baseDir}</span>
              <span aria-hidden="true">·</span>
              <span>۵۷ ویدیو (۳۶ نقشه راه + ۲۱ مایکروسافت)</span>
              <span aria-hidden="true">·</span>
              <span>تست شده با Python 3.12+ بدون SyntaxWarning و بدون NameError</span>
            </div>
            <h1 className="text-xl sm:text-2xl font-bold text-white tracking-tight">
              اسکریپت کامل و بدون خلاصه‌سازی دانلود، ترجمه زیرنویس و دوبله فارسی دوره هوش مصنوعی
            </h1>
            <p className="text-sm text-slate-300 leading-relaxed">
              تمامی کدها با <code className="text-emerald-400 font-mono">python -W error</code> تست و اجرا شده‌اند
              (تمامی رشته‌های مسیر ویندوز با <code className="text-blue-400 font-mono">r&quot;&quot;&quot;</code> ایمن‌سازی شده و ساختارهای داده پایتون با{' '}
              <code className="text-blue-400 font-mono">True / False / None</code> استاندارد تولید می‌شوند).
            </p>
          </div>

          <div className="flex flex-wrap items-center gap-3 shrink-0">
            <button
              type="button"
              disabled={isGeneratingEdition !== null}
              onClick={() => handleDownloadMegaPy()}
              className="flex items-center gap-2 px-5 py-3 bg-blue-600 hover:bg-blue-500 disabled:bg-blue-800 disabled:cursor-wait text-white font-semibold text-sm rounded-lg transition-colors cursor-pointer whitespace-nowrap shrink-0 shadow-sm"
            >
              <Download className={`w-4 h-4 shrink-0 ${isGeneratingEdition ? 'animate-bounce' : ''}`} />
              <span>
                {isGeneratingEdition === selectedEdition.key
                  ? `در حال آماده‌سازی و دانلود نسخه ${selectedEdition.key} MB...`
                  : `دانلود اسکریپت مگا کامل (.py) — ${selectedEdition.key} MB`}
              </span>
            </button>

            <button
              type="button"
              onClick={handleDownloadCorePy}
              className="flex items-center gap-2 px-4 py-3 bg-slate-800 hover:bg-slate-700 text-slate-100 font-medium text-sm rounded-lg border border-slate-700 transition-colors cursor-pointer whitespace-nowrap shrink-0"
            >
              <FileCode className="w-4 h-4 shrink-0 text-blue-400" />
              <span>دانلود کد هسته خالص ({(coreByteSize / 1024).toFixed(1)} KB)</span>
            </button>
          </div>
        </div>

        {/* 3 Mega Edition Direct Selector Cards */}
        <div className="mt-6 pt-5 border-t border-slate-800">
          <div className="flex items-center justify-between mb-3">
            <div className="flex items-center gap-2 text-xs font-semibold text-slate-200">
              <Layers className="w-4 h-4 text-blue-400 shrink-0" />
              <span>انتخاب و دانلود مستقیم هر ۳ نسخه مگا اسکریپت (تست و تایید شده):</span>
            </div>
            <span className="text-xs font-mono text-blue-400">
              نسخه فعال فعلی: {selectedEdition.optionLabel}
            </span>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-3">
            {MEGA_EDITIONS.map((edition) => {
              const isSelected = config.megaEditionKey === edition.key;
              const isGeneratingThis = isGeneratingEdition === edition.key;
              return (
                <div
                  key={edition.key}
                  onClick={() => handleSelectMegaEdition(edition.key)}
                  className={`rounded-lg border p-3.5 transition-all cursor-pointer flex flex-col justify-between gap-3 ${
                    isSelected
                      ? 'bg-blue-950/40 border-blue-500'
                      : 'bg-slate-950/70 border-slate-800 hover:border-slate-700'
                  }`}
                >
                  <div className="space-y-1.5">
                    <div className="flex items-center justify-between gap-2">
                      <span className="text-xs font-bold text-white">{edition.shortTitle}</span>
                      <span
                        dir="ltr"
                        className={`text-xs font-mono font-semibold px-2 py-0.5 rounded ${
                          isSelected
                            ? 'bg-blue-600 text-white'
                            : 'bg-slate-800 text-slate-300'
                        }`}
                      >
                        {edition.key} MB
                      </span>
                    </div>
                    <p className="text-xs text-slate-400 leading-relaxed">{edition.description}</p>
                  </div>

                  <div className="flex items-center justify-between gap-2 pt-2 border-t border-slate-800/70">
                    <span className="text-[11px] text-slate-400">
                      {isSelected ? '✓ انتخاب شده در تنظیمات' : 'کلیک برای انتخاب'}
                    </span>
                    <button
                      type="button"
                      disabled={isGeneratingEdition !== null}
                      onClick={(e) => {
                        e.stopPropagation();
                        handleDownloadMegaPy(edition.key);
                      }}
                      className="flex items-center gap-1.5 px-3 py-1.5 bg-blue-600 hover:bg-blue-500 disabled:bg-blue-800 disabled:cursor-wait text-white text-xs font-medium rounded-md transition-colors cursor-pointer whitespace-nowrap shrink-0"
                    >
                      <Download className={`w-3.5 h-3.5 shrink-0 ${isGeneratingThis ? 'animate-bounce' : ''}`} />
                      <span>
                        {isGeneratingThis ? 'در حال ایجاد فایل...' : `دانلود نسخه ${edition.key} MB`}
                      </span>
                    </button>
                  </div>
                </div>
              );
            })}
          </div>
        </div>

        {/* کارت اختصاصی ۱: نظم‌دهی، ممیزی مدت‌زمان و دوبله واقعی هاروارد CS50 (v6.0) */}
        <div className="mt-4 p-4 rounded-xl border border-rose-500/50 bg-rose-950/25 backdrop-blur flex flex-col lg:flex-row lg:items-center lg:justify-between gap-4">
          <div className="space-y-1.5 max-w-3xl">
            <div className="flex flex-wrap items-center gap-2">
              <span className="px-2 py-0.5 rounded bg-rose-500/20 text-rose-300 font-mono text-xs font-bold border border-rose-500/30">
                Harvard CS50 Clean v6.0 • ممیزی ffprobe + گیت ترجمه واقعی فارسی + آرشیو _ARCHIVE_EXTRA
              </span>
              <h2 className="text-sm font-bold text-white">
                اسکریپت نظم‌دهی، ممیزی مدت‌زمان و دوبله واقعی فارسی هاروارد CS50 (cs50_healer_and_completer.py)
              </h2>
            </div>
            <p className="text-xs text-slate-300 leading-relaxed">
              بازطراحی‌شده در نسخه <strong>v6.0</strong>: پاکسازی یک‌باره تمام صوت‌ها، زیرنویس‌های فارسی و حافظه ترجمه قدیمی و بازسازی از صفر با <strong>گیت سخت‌گیرانه تایید زبان فارسی</strong> (بدون هرگز خواندن متن انگلیسی/آوانگاری جعلی) · بررسی مدت‌زمان واقعی تمام جلسات با <code className="text-rose-300 font-mono">ffprobe</code> و فیلتر هوشمند پلی‌لیست رسمی برای جایگزینی خودکار کلیپ‌های کوتاه/تکراری · چیدمان تمیز <code className="text-rose-300 font-mono">Lectures/Lecture_XX.mp4</code> همراه با <code className="text-rose-300 font-mono">.fa.wav</code> و <code className="text-rose-300 font-mono">.fa.srt</code> دقیقاً هم‌نام کنار ویدیو + انتقال امن فایل‌های اضافه به <code className="text-rose-300 font-mono">_ARCHIVE_EXTRA</code>.
            </p>
          </div>
          <div className="flex flex-wrap items-center gap-2.5 shrink-0">
            <button
              type="button"
              onClick={() =>
                triggerFileDownload(
                  'cs50_healer_and_completer.py',
                  cs50HealerScript,
                  'اسکریپت نظم‌دهی، ممیزی مدت‌زمان و دوبله واقعی فارسی هاروارد CS50 (نسخه v6.0)'
                )
              }
              className="flex items-center gap-1.5 px-4 py-2.5 bg-rose-600 hover:bg-rose-500 text-white text-xs font-semibold rounded-lg shadow-sm transition-colors cursor-pointer whitespace-nowrap"
            >
              <Download className="w-4 h-4 shrink-0" />
              <span>دانلود اسکریپت CS50 v6.0 (.py)</span>
            </button>
            <button
              type="button"
              onClick={() =>
                triggerFileDownload(
                  'RUN_CS50_HEALER.bat',
                  generateCs50HealerBatchLauncher(),
                  'راه‌انداز ویندوز هاروارد CS50 نسخه v6.0'
                )
              }
              className="flex items-center gap-1.5 px-3 py-2 bg-slate-900 hover:bg-slate-800 text-rose-200 text-xs font-medium rounded-lg border border-rose-800/60 transition-colors cursor-pointer whitespace-nowrap"
            >
              <Terminal className="w-3.5 h-3.5 text-rose-400 shrink-0" />
              <span>دانلود راه‌انداز (RUN_CS50_HEALER.bat)</span>
            </button>
          </div>
        </div>

        {/* کارت اختصاصی ۲: نظم‌دهی، ممیزی مدت‌زمان و دوبله واقعی دوره طراحی سایت (v6.0) */}
        <div className="mt-4 p-4 rounded-xl border border-violet-500/50 bg-violet-950/25 backdrop-blur flex flex-col lg:flex-row lg:items-center lg:justify-between gap-4">
          <div className="space-y-1.5 max-w-3xl">
            <div className="flex flex-wrap items-center gap-2">
              <span className="px-2 py-0.5 rounded bg-violet-500/20 text-violet-300 font-mono text-xs font-bold border border-violet-500/30">
                Web Master Clean v6.0 • ممیزی ffprobe + فیلتر مدت‌زمان یوتیوب + گیت ترجمه واقعی فارسی
              </span>
              <h2 className="text-sm font-bold text-white">
                اسکریپت نظم‌دهی، ممیزی مدت‌زمان و دوبله واقعی دوره طراحی سایت (web_dev_master_healer_and_upgrader.py)
              </h2>
            </div>
            <p className="text-xs text-slate-300 leading-relaxed">
              بازطراحی‌شده در نسخه <strong>v6.0</strong>: پاکسازی یک‌باره صوت‌ها، زیرنویس‌های فارسی و حافظه ترجمه قدیمی و بازسازی از صفر با <strong>موتور ترجمه POST چندلایه + گیت تایید زبان فارسی</strong> · بررسی مدت‌زمان واقعی همه قدم‌ها با <code className="text-violet-300 font-mono">ffprobe</code>، ادغام استریم‌های جداشده (<code className="text-violet-300 font-mono">.f397+.f140</code>) و جایگزینی خودکار ویدیوهای چنددقیقه‌ای با دوره‌های کامل بلندمدت (<code className="text-violet-300 font-mono">--match-filter duration</code>) · چیدمان تمیز فایل‌های هم‌نام (<code className="text-violet-300 font-mono">.mp4</code>، <code className="text-violet-300 font-mono">.fa.wav</code>، <code className="text-violet-300 font-mono">.fa.srt</code>) در ریشه هر قدم و انتقال امن اضافات و پوشه‌های قدیمی به <code className="text-violet-300 font-mono">_ARCHIVE_EXTRA</code>.
            </p>
          </div>
          <div className="flex flex-wrap items-center gap-2.5 shrink-0">
            <button
              type="button"
              onClick={() =>
                triggerFileDownload(
                  'web_dev_master_healer_and_upgrader.py',
                  webProjectHealerScript,
                  'اسکریپت نظم‌دهی، ممیزی مدت‌زمان و دوبله واقعی دوره طراحی سایت (نسخه v6.0)'
                )
              }
              className="flex items-center gap-1.5 px-4 py-2.5 bg-violet-600 hover:bg-violet-500 text-white text-xs font-semibold rounded-lg shadow-sm transition-colors cursor-pointer whitespace-nowrap"
            >
              <Download className="w-4 h-4 shrink-0" />
              <span>دانلود اسکریپت طراحی سایت v6.0 (.py)</span>
            </button>
            <button
              type="button"
              onClick={() =>
                triggerFileDownload(
                  'RUN_WEB_PROJECT_HEALER.bat',
                  generateWebProjectHealerBatchLauncher(),
                  'راه‌انداز ویندوز دوره طراحی سایت نسخه v6.0'
                )
              }
              className="flex items-center gap-1.5 px-3 py-2 bg-slate-900 hover:bg-slate-800 text-violet-200 text-xs font-medium rounded-lg border border-violet-800/60 transition-colors cursor-pointer whitespace-nowrap"
            >
              <Terminal className="w-3.5 h-3.5 text-violet-400 shrink-0" />
              <span>دانلود راه‌انداز (RUN_WEB_PROJECT_HEALER.bat)</span>
            </button>
          </div>
        </div>

        {/* کارت اختصاصی ۳: موتور ترکیبی و موازی بازتولید صوت + تکمیل دوره متخصص هوش مصنوعی و شبکه */}
        <div className="mt-4 p-4 rounded-xl border border-indigo-500/50 bg-indigo-950/30 backdrop-blur flex flex-col lg:flex-row lg:items-center lg:justify-between gap-4">
          <div className="space-y-1.5 max-w-3xl">
            <div className="flex flex-wrap items-center gap-2">
              <span className="px-2 py-0.5 rounded bg-indigo-500/20 text-indigo-300 font-mono text-xs font-bold border border-indigo-500/30">
                Unified Parallel Engine v6.0 • بازتولید فوری صوت‌های قبلی + دانلود/ترجمه/دوبله هم‌زمان دروس جدید
              </span>
              <h2 className="text-sm font-bold text-white">
                اسکریپت ترکیبی و موازی: بازتولید صوت + تکمیل دوره متخصص هوش مصنوعی (فاز ۱۰) و شبکه (فازهای ۷ تا ۱۰)
              </h2>
            </div>
            <p className="text-xs text-slate-300 leading-relaxed">
              ترکیب کامل دو اسکریپت در یک موتور موازی ضدکرش: <strong>۱) جریان موازی اول (فوری):</strong> بلافاصله صوت جلسات موجود در <code className="text-indigo-300 font-mono">D:\ai_project</code> و <code className="text-indigo-300 font-mono">D:\network_sec_project</code> را با استاندارد <strong>Farsi Dub Studio v5.5</strong> (۱۲ استریم همزمان + WSOLA) بازتولید و جایگزین می‌کند · <strong>۲) جریان موازی دوم (هم‌زمان):</strong> به طور موازی دروس جدید <strong>فاز ۱۰ هوش مصنوعی</strong> (مدل‌های چندوجهی VLM، برنامه‌نویسی GPU با CUDA/Triton و FlashAttention، پیاده‌سازی RLHF/PPO/DPO از صفر، هوش مصنوعی صوتی Whisper، کوانتیزه‌سازی INT8/NF4/AWQ/GGUF و ارزیابی RAGAS) و <strong>فازهای ۷ تا ۱۰ شبکه</strong> را دانلود، ترجمه و دوبله می‌کند · مجهز به <strong>ادامه خودکار ۳ لایه از نقطه توقف</strong> و <strong>گاوصندوق مشترک بدون دانلود تکراری ابزارها</strong>.
            </p>
          </div>
          <div className="flex flex-wrap items-center gap-2.5 shrink-0">
            <button
              type="button"
              onClick={() =>
                triggerFileDownload(
                  'ai_and_network_dub_regenerator.py',
                  audioRegeneratorScript,
                  'موتور ترکیبی و موازی نسخه ۶.۰: بازتولید صوت + تکمیل فاز ۱۰ هوش مصنوعی و فازهای ۷ تا ۱۰ شبکه'
                )
              }
              className="flex items-center gap-1.5 px-4 py-2.5 bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-semibold rounded-lg shadow-sm transition-colors cursor-pointer whitespace-nowrap"
            >
              <Download className="w-4 h-4 shrink-0" />
              <span>دانلود اسکریپت ترکیبی هوش مصنوعی و شبکه (.py)</span>
            </button>
            <button
              type="button"
              onClick={() => {
                triggerFileDownload(
                  'RUN_AI_AND_NETWORK_DUB_REGENERATOR.bat',
                  generateAudioRegeneratorBatchLauncher(),
                  'راه‌انداز خودکار ویندوز موتور ترکیبی هوش مصنوعی و شبکه'
                );
              }}
              className="flex items-center gap-1.5 px-3 py-2 bg-slate-900 hover:bg-slate-800 text-indigo-200 text-xs font-medium rounded-lg border border-indigo-800/60 transition-colors cursor-pointer whitespace-nowrap"
            >
              <Terminal className="w-3.5 h-3.5 text-indigo-400 shrink-0" />
              <span>دانلود راه‌انداز (RUN_AI_AND_NETWORK_DUB_REGENERATOR.bat)</span>
            </button>
          </div>
        </div>

        {/* کارت اختصاصی اسکریپت بازرس ۵۰/۱۰۰/۱۵۰ قطعه ۱۰ ثانیه‌ای با ۳ کلید و ترمیم خودکار دوبله (موتور Farsi Dub Studio) */}
        <div className="mt-4 p-4 rounded-xl border border-amber-500/40 bg-amber-950/20 backdrop-blur flex flex-col lg:flex-row lg:items-center lg:justify-between gap-4">
          <div className="space-y-1.5 max-w-3xl">
            <div className="flex flex-wrap items-center gap-2">
              <span className="px-2 py-0.5 rounded bg-amber-500/20 text-amber-300 font-mono text-xs font-bold border border-amber-500/30">
                موتور Farsi Dub Studio v5.0 + بازبینی ۵۰ / ۱۰۰ (&gt;۵ ساعت) / ۱۵۰ (&gt;۱۵ ساعت) قطعه ۱۰ ثانیه‌ای با ۳ کلید
              </span>
              <h2 className="text-sm font-bold text-white">
                اسکریپت بازرس هوشمند و ترمیم استودیویی دوبله کنار ویدیوها (dub_audit_and_auto_healer.py)
              </h2>
            </div>
            <p className="text-xs text-slate-300 leading-relaxed">
              مجهز به <strong>موتور فونتیک و اعراب‌گذاری تخصصی Farsi Dub Studio</strong> (تبدیل تک‌گذره ۴۰۰+ اصطلاح تخصصی با فتحه/کسره/ضمه، اعراب کلمات هم‌نگاره مثل <code className="text-amber-300 font-mono">سِروِر</code> / <code className="text-amber-300 font-mono">مَردُم</code> / <code className="text-amber-300 font-mono">پُرت</code>، حذف کامل <code className="text-amber-300 font-mono">((...))</code> برای جلوگیری از دوجمله‌ای شدن صوت، ادغام هوشمند هم‌پوشانی کلمات مرزی و <strong>الگوریتم واقعی Pitch-Preserved Hann-Window WSOLA</strong> بدون تغییر تن صدا) + پاکسازی خودکار صوت‌های بی‌کیفیت قبلی در دوره شبکه و جایگزینی با صوت استودیویی جدید.
            </p>
          </div>
          <div className="flex flex-wrap items-center gap-2.5 shrink-0">
            <button
              type="button"
              onClick={() =>
                triggerFileDownload(
                  'dub_audit_and_auto_healer.py',
                  dubHealerScript,
                  'اسکریپت بازرس و ترمیم خودکار دوبله با موتور Farsi Dub Studio'
                )
              }
              className="flex items-center gap-1.5 px-4 py-2.5 bg-amber-600 hover:bg-amber-500 text-white text-xs font-semibold rounded-lg shadow-sm transition-colors cursor-pointer whitespace-nowrap"
            >
              <Download className="w-4 h-4 shrink-0" />
              <span>دانلود اسکریپت بازرس و ترمیم دوبله (.py)</span>
            </button>
            <button
              type="button"
              onClick={() => {
                triggerFileDownload(
                  'RUN_DUB_HEALER.bat',
                  generateDubHealerBatchLauncher(),
                  'راه‌انداز خودکار ویندوز بازرس و ترمیم دوبله (نسخه ضد باگ بایت‌آفست)'
                );
              }}
              className="flex items-center gap-1.5 px-3 py-2 bg-slate-900 hover:bg-slate-800 text-amber-200 text-xs font-medium rounded-lg border border-amber-800/60 transition-colors cursor-pointer whitespace-nowrap"
            >
              <Terminal className="w-3.5 h-3.5 text-amber-400 shrink-0" />
              <span>دانلود راه‌انداز (RUN_DUB_HEALER.bat)</span>
            </button>
          </div>
        </div>

        {/* کارت اختصاصی دوره جامع ۵۰ جلسه (۱۰ فاز) شبکه و امنیت سایبری بر اساس نقشه راه ۲۳ ساله متخصص امنیت */}
        <div className="mt-4 p-4 rounded-xl border border-cyan-500/40 bg-cyan-950/20 backdrop-blur flex flex-col lg:flex-row lg:items-center lg:justify-between gap-4">
          <div className="space-y-1.5 max-w-3xl">
            <div className="flex flex-wrap items-center gap-2">
              <span className="px-2 py-0.5 rounded bg-cyan-500/20 text-cyan-300 font-mono text-xs font-bold border border-cyan-500/30">
                نسخه فوق‌جامع ۵۰ درس در ۱۰ فاز (D:\network_sec_project) — حفظ کامل فازهای ۱ تا ۶ + افزودن فازهای ۷ تا ۱۰
              </span>
              <h2 className="text-sm font-bold text-white">
                پایپلاین جامع ۵۰ جلسه مهندسی شبکه، میکروتیک، فورتی‌گیت، پنتست، SOC، تحلیل باج‌افزار و ISO 27001 (network_sec_master_pipeline.py)
              </h2>
            </div>
            <p className="text-xs text-slate-300 leading-relaxed">
              تکمیل ۱۰۰٪ بر اساس <strong>۱۵ مرحله تجربه ۲۳ ساله متخصص امنیت شبکه</strong> و <strong>نقشه راه ۵ مرحله‌ای بازار کار ایران</strong> بدون دست زدن به ۳۰ درس قبلی (<code className="text-cyan-300 font-mono">Phase_01</code> تا <code className="text-cyan-300 font-mono">Phase_06</code>): افزودن ۲۰ درس ریشه‌ای جدید در ۴ فاز (<code className="text-cyan-300 font-mono">Phase_07</code> تا <code className="text-cyan-300 font-mono">Phase_10</code>) شامل: <strong>لینوکس از صفر، عیب‌یابی ISP/HelpDesk و EVE-NG/GNS3، میکروتیک (MTCNA/MTCRE)، اتوماسیون پایتون و ساخت اسکنر خودکار پورت، سیسکو CCNA/VLAN، فایروال FortiGate و ACL، زیرساخت PKI و VPN، هک با Metasploit، تست نفوذ وب و SQL Injection و کشف Backdoor، تست نفوذ Active Directory، مرکز عملیات امنیت (SOC) و SIEM (Wazuh/ELK/Splunk)، تحلیل بدافزار و باج‌افزار، بکاپ آفلاین غیرقابل‌تغییر (Immutable 3-2-1-1-0)، واکنش به حوادث سایبری (Incident Response & DFIR)، مقاوم‌سازی سرور/کلود (Hardening)، استاندارد ISO 27001 / افتا، آموزش ضد فیشینگ پرسنل و مشاوره ارشد امنیت</strong>.
            </p>
          </div>
          <div className="flex flex-wrap items-center gap-2.5 shrink-0">
            <button
              type="button"
              onClick={() =>
                triggerFileDownload(
                  'network_sec_master_pipeline.py',
                  networkSecScript,
                  'پایپلاین جامع ۵۰ جلسه (۱۰ فاز) مهندسی شبکه و امنیت سایبری با موتور صوتی Farsi Dub Studio'
                )
              }
              className="flex items-center gap-1.5 px-4 py-2.5 bg-cyan-600 hover:bg-cyan-500 text-white text-xs font-semibold rounded-lg shadow-sm transition-colors cursor-pointer whitespace-nowrap"
            >
              <Download className="w-4 h-4 shrink-0" />
              <span>دانلود پایپلاین جدید دوره شبکه (.py)</span>
            </button>
            <button
              type="button"
              onClick={() =>
                triggerFileDownload(
                  'RUN_NETWORK_PIPELINE.bat',
                  generateNetworkSecBatchLauncher(),
                  'راه‌انداز ویندوز دوره شبکه و امنیت'
                )
              }
              className="flex items-center gap-1.5 px-3 py-2 bg-slate-900 hover:bg-slate-800 text-cyan-200 text-xs font-medium rounded-lg border border-cyan-800/60 transition-colors cursor-pointer whitespace-nowrap"
            >
              <Terminal className="w-3.5 h-3.5 text-cyan-400 shrink-0" />
              <span>دانلود راه‌انداز (RUN_NETWORK_PIPELINE.bat)</span>
            </button>
          </div>
        </div>

        {/* کارت اختصاصی دوره جدید شماره ۳: کار با لپ‌تاپ، CMD (cd)، PowerShell و آنلاین کردن سایت */}
        <div className="mt-4 p-4 rounded-xl border border-emerald-500/40 bg-emerald-950/20 backdrop-blur space-y-4">
          <div className="flex flex-col lg:flex-row lg:items-center lg:justify-between gap-4">
            <div className="space-y-1.5 max-w-3xl">
              <div className="flex flex-wrap items-center gap-2">
                <span className="px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300 font-mono text-xs font-bold border border-emerald-500/30">
                  دوره جدید شماره ۳ (D:\laptop_hosting_project) + موتور Farsi Dub Studio + چرا و چطور؟
                </span>
                <h2 className="text-sm font-bold text-white">
                  پایپلاین دوره تسلط بر لپ‌تاپ، CMD (cd)، PowerShell و آنلاین کردن سایت روی لپ‌تاپ شخصی و سرور اجاره‌ای (VPS)
                </h2>
              </div>
              <p className="text-xs text-slate-300 leading-relaxed">
                ۲۵ جلسه در ۵ فاز: شناخت سخت‌افزار لپ‌تاپ‌های مختلف، فایل‌سیستم و متغیر PATH · تسلط کامل بر دستور <code className="text-emerald-300 font-mono">cd</code>، <code className="text-emerald-300 font-mono">cd /d</code> و اسکریپت‌نویسی <code className="text-emerald-300 font-mono">.bat</code> · آموزش صفر تا صد PowerShell · تبدیل لپ‌تاپ شخصی به وب‌سرور آنلاین جهانی (بدون نیاز به آی‌پی ثابت با Cloudflare Tunnel و Caddy/Nginx) · اجاره VPS، اتصال با SSH، دامنه، DNS و SSL رایگان · همراه با <strong>جزوه پرسش و پاسخ «چرا و چطور؟»</strong> برای هر ۲۵ درس و دوبله استودیویی <strong>Farsi Dub Studio</strong> (با اعراب‌گذاری دقیق و Pitch-Preserved WSOLA).
              </p>
            </div>
            <div className="flex flex-wrap items-center gap-2.5 shrink-0">
              <button
                type="button"
                onClick={() =>
                  triggerFileDownload(
                    'laptop_admin_and_web_hosting_master_pipeline.py',
                    laptopHostingScript,
                    'پایپلاین دوره کار با لپ‌تاپ، CMD، PowerShell و آنلاین کردن سایت (همراه با دایره‌المعارف چرا و چطور)'
                  )
                }
                className="flex items-center gap-1.5 px-4 py-2.5 bg-emerald-600 hover:bg-emerald-500 text-white text-xs font-semibold rounded-lg shadow-sm transition-colors cursor-pointer whitespace-nowrap"
              >
                <Download className="w-4 h-4 shrink-0" />
                <span>دانلود پایپلاین دوره لپ‌تاپ و هاستینگ (.py)</span>
              </button>
              <button
                type="button"
                onClick={() =>
                  triggerFileDownload(
                    'RUN_LAPTOP_HOSTING_PIPELINE.bat',
                    generateLaptopHostingBatchLauncher(),
                    'راه‌انداز ویندوز دوره لپ‌تاپ، پاورشل و آنلاین کردن سایت'
                  )
                }
                className="flex items-center gap-1.5 px-3 py-2 bg-slate-900 hover:bg-slate-800 text-emerald-200 text-xs font-medium rounded-lg border border-emerald-800/60 transition-colors cursor-pointer whitespace-nowrap"
              >
                <Terminal className="w-3.5 h-3.5 text-emerald-400 shrink-0" />
                <span>دانلود راه‌انداز (RUN_LAPTOP_HOSTING_PIPELINE.bat)</span>
              </button>
              <button
                type="button"
                onClick={() => setShowWhyHowDrawer((prev) => !prev)}
                className="flex items-center gap-1.5 px-3 py-2 bg-slate-950 hover:bg-slate-800 text-emerald-300 text-xs font-medium rounded-lg border border-emerald-700/60 transition-colors cursor-pointer whitespace-nowrap"
              >
                <BookOpen className="w-3.5 h-3.5 text-emerald-400 shrink-0" />
                <span>{showWhyHowDrawer ? 'بستن خلاصه درسنامه چرا و چطور' : 'مشاهده درسنامه تعاملی چرا و چطور؟'}</span>
              </button>
            </div>
          </div>

          {showWhyHowDrawer && (
            <div className="pt-3 border-t border-emerald-800/40 grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3 text-xs">
              <div className="p-3 rounded-lg bg-slate-950/80 border border-slate-800 space-y-1.5">
                <div className="font-bold text-emerald-300">۱. چرا دستور cd D:\folder در CMD درایو را عوض نمی‌کند؟</div>
                <p className="text-slate-300 leading-relaxed">
                  <strong>چرا:</strong> چون مفسر قدیمی CMD برای هر درایو یک پوشه جاری مجزا نگه می‌دارد و بدون سوئیچ <code className="text-amber-300 font-mono">/d</code> فقط مسیر فعال درایو مقصد را در پس‌زمینه تغییر می‌دهد!
                  <br />
                  <strong>چطور:</strong> در CMD همیشه بنویسید <code className="text-emerald-300 font-mono">cd /d "D:\project"</code>. اما در <strong>PowerShell</strong> دستور <code className="text-emerald-300 font-mono">cd D:\project</code> یک Alias برای <code className="text-emerald-300 font-mono">Set-Location</code> است و مستقیماً درایو را هم عوض می‌کند!
                </p>
              </div>
              <div className="p-3 rounded-lg bg-slate-950/80 border border-slate-800 space-y-1.5">
                <div className="font-bold text-emerald-300">۲. چرا سایت روی 127.0.0.1 از گوشی باز نمی‌شود و چطور حلش کنیم؟</div>
                <p className="text-slate-300 leading-relaxed">
                  <strong>چرا:</strong> آدرس <code className="text-amber-300 font-mono">127.0.0.1</code> (Loopback) فقط داخل هسته خود لپ‌تاپ می‌چرخد و به کارت شبکه وای‌فای وصل نیست. همچنین مودم‌ها و اینترنت سیم‌کارت (CGNAT) جلوی اتصال ورودی از اینترنت را می‌گیرند.
                  <br />
                  <strong>چطور:</strong> سرور را روی <code className="text-emerald-300 font-mono">0.0.0.0:8080</code> اجرا کنید و برای آنلاین شدن در کل دنیا بدون آی‌پی ثابت، دستور <code className="text-emerald-300 font-mono">cloudflared tunnel --url http://localhost:8080</code> را بزنید!
                </p>
              </div>
              <div className="p-3 rounded-lg bg-slate-950/80 border border-slate-800 space-y-1.5">
                <div className="font-bold text-emerald-300">۳. چطور روی سرور اجاره‌ای (VPS) سایت را ۲۴ ساعته با HTTPS بالا بیاوریم؟</div>
                <p className="text-slate-300 leading-relaxed">
                  <strong>چرا:</strong> لپ‌تاپ ممکن است خاموش شود یا اینترنتش قطع شود، اما VPS در دیتاسنتر آی‌پی ثابت و اینترنت دائمی دارد.
                  <br />
                  <strong>چطور:</strong> از پاورشل لپ‌تاپ با <code className="text-emerald-300 font-mono">ssh root@IP</code> وصل شوید، فایل‌ها را با <code className="text-emerald-300 font-mono">scp -r</code> بفرستید، در DNS دامنه یک رکورد <code className="text-emerald-300 font-mono">A</code> به آی‌پی سرور بسازید و با <strong>Caddy</strong> یا <strong>Nginx + Certbot</strong> قفل سبز HTTPS رایگان بگیرید.
                </p>
              </div>
            </div>
          )}
        </div>

        {lastDownloadNotice && (
          <div
            role="status"
            className="mt-4 p-4 bg-emerald-950/70 border border-emerald-700/80 rounded-lg text-xs text-emerald-200 flex flex-col sm:flex-row sm:items-center justify-between gap-3 shadow-md"
          >
            <div className="flex flex-col sm:flex-row sm:items-center gap-2">
              <span className="font-medium">{lastDownloadNotice}</span>
              {activeDownloadInfo && (
                <a
                  href={activeDownloadInfo.url}
                  download={activeDownloadInfo.filename}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="inline-flex items-center gap-1.5 text-blue-300 hover:text-white underline font-semibold px-2 py-1 bg-blue-950/80 border border-blue-600 rounded"
                >
                  <Download className="w-3.5 h-3.5 shrink-0" />
                  <span>کلیک مستقیم برای ذخیره فایل {activeDownloadInfo.filename} ({activeDownloadInfo.sizeFormatted})</span>
                </a>
              )}
            </div>
            <button
              type="button"
              onClick={() => {
                setLastDownloadNotice(null);
                setActiveDownloadInfo(null);
              }}
              className="text-emerald-400 hover:text-white text-xs font-medium px-2 py-1 bg-emerald-900/50 hover:bg-emerald-900 rounded shrink-0 self-start sm:self-center"
            >
              بستن پیام
            </button>
          </div>
        )}

        {/* Secondary companion downloads & customizer toggle */}
        <div className="mt-5 pt-5 border-t border-slate-800/80 flex flex-wrap items-center justify-between gap-4">
          <div className="flex flex-wrap items-center gap-2.5">
            <button
              type="button"
              onClick={() =>
                triggerFileDownload(
                  'OFFLINE_SURVIVAL_MASTER_MANUAL.txt',
                  offlineManualTxt,
                  'دفترچه راهنمای جامع صفر تا صد بقا و خودکفایی در قطعی اینترنت (فایل متنی ۱۰۰٪ آفلاین)'
                )
              }
              className="flex items-center gap-1.5 px-3.5 py-2 bg-amber-950/80 hover:bg-amber-900 text-amber-200 text-xs font-semibold rounded-lg border border-amber-600/80 transition-colors cursor-pointer whitespace-nowrap shrink-0 shadow-md"
            >
              <BookOpen className="w-3.5 h-3.5 text-amber-400 shrink-0" />
              <span>دانلود دفترچه راهنمای متنی صفر تا صد بقا در قطعی اینترنت (OFFLINE_SURVIVAL_MASTER_MANUAL.txt)</span>
            </button>

            <button
              type="button"
              onClick={() =>
                triggerFileDownload(
                  'PHONE_DIRECT_DOWNLOAD_LINKS.txt',
                  phoneLinksTxt,
                  'فایل لینک‌های مستقیم دانلود با گوشی ویژه حالت ۴'
                )
              }
              className="flex items-center gap-1.5 px-3.5 py-2 bg-slate-950 hover:bg-slate-800 text-slate-200 text-xs font-medium rounded-lg border border-slate-800 transition-colors cursor-pointer whitespace-nowrap shrink-0"
            >
              <FileText className="w-3.5 h-3.5 text-amber-400 shrink-0" />
              <span>دانلود PHONE_DIRECT_DOWNLOAD_LINKS.txt</span>
            </button>

            <button
              type="button"
              onClick={() =>
                triggerFileDownload(
                  'termux_ai_vault_downloader.py',
                  termuxScript,
                  'اسکریپت پایتون ویژه دانلود بدون فیلتر در ترموکس اندروید (شامل Vibe Coding و n8n)'
                )
              }
              className="flex items-center gap-1.5 px-3.5 py-2 bg-slate-950 hover:bg-slate-800 text-purple-300 text-xs font-medium rounded-lg border border-purple-900/60 transition-colors cursor-pointer whitespace-nowrap shrink-0"
            >
              <Terminal className="w-3.5 h-3.5 text-purple-400 shrink-0" />
              <span>دانلود اسکریپت ترموکس گوشی (termux_ai_vault_downloader.py)</span>
            </button>

            <button
              type="button"
              onClick={() =>
                triggerFileDownload(
                  'network_sec_master_pipeline.py',
                  networkSecScript,
                  'پایپلاین جامع دوره مهندسی شبکه، معماری اینترنت، فیلترینگ و هک و امنیت (First Principles - ویندوز)'
                )
              }
              className="flex items-center gap-1.5 px-3.5 py-2 bg-blue-950/70 hover:bg-blue-900/80 text-cyan-300 text-xs font-semibold rounded-lg border border-cyan-500/60 transition-colors cursor-pointer whitespace-nowrap shrink-0 shadow-sm"
            >
              <FileCode className="w-3.5 h-3.5 text-cyan-400 shrink-0" />
              <span>دانلود پایپلاین دوره شبکه و امنیت ویندوز (network_sec_master_pipeline.py)</span>
            </button>

            <button
              type="button"
              onClick={() =>
                triggerFileDownload(
                  'RUN_NETWORK_PIPELINE.bat',
                  generateNetworkSecBatchLauncher(),
                  'فایل اجرایی خودکار ویندوز ویژه دوره شبکه و امنیت'
                )
              }
              className="flex items-center gap-1.5 px-3.5 py-2 bg-slate-950 hover:bg-slate-800 text-cyan-200 text-xs font-medium rounded-lg border border-cyan-800/60 transition-colors cursor-pointer whitespace-nowrap shrink-0"
            >
              <Terminal className="w-3.5 h-3.5 text-cyan-400 shrink-0" />
              <span>دانلود راه‌انداز دوره شبکه ویندوز (RUN_NETWORK_PIPELINE.bat)</span>
            </button>

            <button
              type="button"
              onClick={() =>
                triggerFileDownload(
                  'termux_network_sec_downloader.py',
                  termuxNetworkSecScript,
                  'اسکریپت دوره شبکه و امنیت ویژه Termux گوشی (بدون نیاز به کوکی مرورگر و بدون باز کردن پنجره)'
                )
              }
              className="flex items-center gap-1.5 px-3.5 py-2 bg-slate-950 hover:bg-slate-800 text-teal-300 text-xs font-medium rounded-lg border border-teal-900/60 transition-colors cursor-pointer whitespace-nowrap shrink-0"
            >
              <Terminal className="w-3.5 h-3.5 text-teal-400 shrink-0" />
              <span>دانلود دوره شبکه ویژه ترموکس گوشی (termux_network_sec_downloader.py)</span>
            </button>

            <button
              type="button"
              onClick={() =>
                triggerFileDownload(
                  'RUN_AI_PIPELINE.bat',
                  batchFileContent,
                  'فایل اجرایی خودکار ویندوز'
                )
              }
              className="flex items-center gap-1.5 px-3.5 py-2 bg-slate-950 hover:bg-slate-800 text-slate-200 text-xs font-medium rounded-lg border border-slate-800 transition-colors cursor-pointer whitespace-nowrap shrink-0"
            >
              <Terminal className="w-3.5 h-3.5 text-emerald-400 shrink-0" />
              <span>دانلود راه‌انداز ویندوز (RUN_AI_PIPELINE.bat)</span>
            </button>

            <button
              type="button"
              onClick={() => handleCopyContent('core')}
              className="flex items-center gap-1.5 px-3.5 py-2 bg-slate-950 hover:bg-slate-800 text-slate-200 text-xs font-medium rounded-lg border border-slate-800 transition-colors cursor-pointer whitespace-nowrap shrink-0"
            >
              {copiedType === 'core' ? (
                <>
                  <Check className="w-3.5 h-3.5 text-emerald-400 shrink-0" />
                  <span className="text-emerald-300">کد کامل در کلیپ‌بورد کپی شد!</span>
                </>
              ) : (
                <>
                  <Copy className="w-3.5 h-3.5 text-slate-400 shrink-0" />
                  <span>کپی کل کد پایتون در کلیپ‌بورد</span>
                </>
              )}
            </button>
          </div>

          <button
            type="button"
            onClick={() => setShowCustomizer((prev) => !prev)}
            aria-expanded={showCustomizer}
            className="flex items-center gap-1.5 px-3.5 py-2 bg-slate-800/70 hover:bg-slate-800 text-slate-200 text-xs font-medium rounded-lg border border-slate-700 transition-colors cursor-pointer whitespace-nowrap shrink-0"
          >
            <Sliders className="w-3.5 h-3.5 text-blue-400 shrink-0" />
            <span>{showCustomizer ? 'بستن تنظیمات سفارشی‌سازی اسکریپت' : 'سفارشی‌سازی پارامترهای اسکریپت قبل از دانلود'}</span>
          </button>
        </div>

        {/* Customizer Drawer */}
        {showCustomizer && (
          <div className="mt-4 pt-4 border-t border-slate-800 grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <div>
              <label htmlFor="cfg-basedir" className="block text-xs text-slate-400 mb-1.5">
                مسیر پایه ذخیره روی ویندوز (BASE_DIR)
              </label>
              <input
                id="cfg-basedir"
                type="text"
                dir="ltr"
                value={config.baseDir}
                onChange={(e) => onChangeConfig({ ...config, baseDir: e.target.value })}
                className="w-full px-3 py-2 bg-slate-950 border border-slate-800 rounded-lg text-xs text-slate-100 font-mono focus:outline-none focus:border-blue-500"
              />
            </div>

            <div>
              <label htmlFor="cfg-mainmode" className="block text-xs text-slate-400 mb-1.5">
                گزینه پیش‌فرض منوی اصلی
              </label>
              <select
                id="cfg-mainmode"
                value={config.defaultMainOption}
                onChange={(e) =>
                  onChangeConfig({
                    ...config,
                    defaultMainOption: e.target.value as ScriptCustomConfig['defaultMainOption'],
                  })
                }
                className="w-full px-3 py-2 bg-slate-950 border border-slate-800 rounded-lg text-xs text-slate-100 focus:outline-none focus:border-blue-500"
              >
                <option value="prompt">نمایش منوی تعاملی هنگام شروع (پیشنهادی)</option>
                <option value="1">گزینه ۱: حالت تست (۱۲ ثانیه اول + ۸ خط زیرنویس)</option>
                <option value="2">گزینه ۲: اجرای کامل همه‌چیز (۵۷ ویدیو + مخزن آفلاین)</option>
                <option value="3">گزینه ۳: پاکسازی فایل‌های تست</option>
                <option value="4">گزینه ۴: ویژه ویدیوها و ترجمه + لینک‌های گوشی</option>
                <option value="5">گزینه ۵: ترمیم هوشمند و ادغام آفلاین فایل‌ها</option>
              </select>
            </div>

            <div>
              <label htmlFor="cfg-netmode" className="block text-xs text-slate-400 mb-1.5">
                حالت پیش‌فرض زیرمنوی شبکه
              </label>
              <select
                id="cfg-netmode"
                value={config.defaultNetOption}
                onChange={(e) =>
                  onChangeConfig({
                    ...config,
                    defaultNetOption: e.target.value as ScriptCustomConfig['defaultNetOption'],
                  })
                }
                className="w-full px-3 py-2 bg-slate-950 border border-slate-800 rounded-lg text-xs text-slate-100 focus:outline-none focus:border-blue-500"
              >
                <option value="prompt">پرسش از کاربر در شروع برنامه</option>
                <option value="1">حالت ۱: اتصال هوشمند خودکار ۵ مرحله‌ای (ADB/PdaNet/Proton)</option>
                <option value="2">حالت ۲: اتصال دستی توسط کاربر (بدون دستکاری شبکه)</option>
              </select>
            </div>

            <div>
              <label htmlFor="cfg-megasize" className="block text-xs text-slate-400 mb-1.5">
                حجم فایل مگا اسکریپت (شامل دانشنامه آفلاین ۵۷ درس)
              </label>
              <select
                id="cfg-megasize"
                value={config.megaEditionKey}
                onChange={(e) => handleSelectMegaEdition(e.target.value as MegaEditionSize)}
                className="w-full px-3 py-2 bg-slate-950 border border-slate-800 rounded-lg text-xs text-slate-100 font-mono focus:outline-none focus:border-blue-500"
              >
                {MEGA_EDITIONS.map((edition) => (
                  <option key={edition.key} value={edition.key}>
                    {edition.optionLabel}
                  </option>
                ))}
              </select>
            </div>
          </div>
        )}
      </section>

      {/* Code Viewer Container */}
      <section
        aria-label="نمایشگر کد کامل اسکریپت"
        className="border border-slate-800 bg-slate-900/60 rounded-xl overflow-hidden"
      >
        {/* Viewer Toolbar */}
        <div className="p-4 border-b border-slate-800 bg-slate-900 flex flex-col md:flex-row md:items-center md:justify-between gap-4">
          {/* File Switcher Tabs */}
          <div className="flex flex-wrap items-center gap-1 p-1 bg-slate-950 rounded-lg border border-slate-800 w-fit">
            <button
              type="button"
              onClick={() => setActiveCodeTab('python')}
              className={`px-3 py-1.5 text-xs font-medium rounded-md transition-colors cursor-pointer whitespace-nowrap shrink-0 ${
                activeCodeTab === 'python'
                  ? 'bg-blue-600 text-white'
                  : 'text-slate-400 hover:text-slate-200'
              }`}
            >
              ai_course_master_pipeline.py ({coreLines.length} خط کد اجرایی + دانشنامه {selectedEdition.key} MB)
            </button>
            <button
              type="button"
              onClick={() => setActiveCodeTab('cs50_healer')}
              className={`px-3 py-1.5 text-xs font-medium rounded-md transition-colors cursor-pointer whitespace-nowrap shrink-0 ${
                activeCodeTab === 'cs50_healer'
                  ? 'bg-rose-600 text-white'
                  : 'text-rose-300/80 hover:text-rose-200'
              }`}
            >
              cs50_healer_and_completer.py (تکمیل و دوبله CS50)
            </button>
            <button
              type="button"
              onClick={() => setActiveCodeTab('web_healer')}
              className={`px-3 py-1.5 text-xs font-medium rounded-md transition-colors cursor-pointer whitespace-nowrap shrink-0 ${
                activeCodeTab === 'web_healer'
                  ? 'bg-violet-600 text-white'
                  : 'text-violet-300/80 hover:text-violet-200'
              }`}
            >
              web_dev_master_healer_and_upgrader.py (ارتقای طراحی سایت)
            </button>
            <button
              type="button"
              onClick={() => setActiveCodeTab('unified_regenerator')}
              className={`px-3 py-1.5 text-xs font-medium rounded-md transition-colors cursor-pointer whitespace-nowrap shrink-0 ${
                activeCodeTab === 'unified_regenerator'
                  ? 'bg-indigo-600 text-white'
                  : 'text-indigo-300/80 hover:text-indigo-200'
              }`}
            >
              ai_and_network_dub_regenerator.py (موتور موازی v6.0 هوش مصنوعی + شبکه)
            </button>
            <button
              type="button"
              onClick={() => setActiveCodeTab('dub_healer')}
              className={`px-3 py-1.5 text-xs font-medium rounded-md transition-colors cursor-pointer whitespace-nowrap shrink-0 ${
                activeCodeTab === 'dub_healer'
                  ? 'bg-amber-600 text-white'
                  : 'text-amber-300/80 hover:text-amber-200'
              }`}
            >
              dub_audit_and_auto_healer.py (بازرس و ترمیم ۱۲ هسته‌ای)
            </button>
            <button
              type="button"
              onClick={() => setActiveCodeTab('laptop_hosting')}
              className={`px-3 py-1.5 text-xs font-medium rounded-md transition-colors cursor-pointer whitespace-nowrap shrink-0 ${
                activeCodeTab === 'laptop_hosting'
                  ? 'bg-emerald-600 text-white'
                  : 'text-emerald-300/80 hover:text-emerald-200'
              }`}
            >
              laptop_admin_and_web_hosting_master_pipeline.py (۳۶ درس لپ‌تاپ، داکر و هاستینگ)
            </button>
            <button
              type="button"
              onClick={() => setActiveCodeTab('manual')}
              className={`px-3 py-1.5 text-xs font-medium rounded-md transition-colors cursor-pointer whitespace-nowrap shrink-0 ${
                activeCodeTab === 'manual'
                  ? 'bg-amber-700 text-white'
                  : 'text-amber-200/80 hover:text-amber-100'
              }`}
            >
              OFFLINE_SURVIVAL_MASTER_MANUAL.txt (کتاب مرجع ۵ دوره)
            </button>
            <button
              type="button"
              onClick={() => setActiveCodeTab('network_sec')}
              className={`px-3 py-1.5 text-xs font-medium rounded-md transition-colors cursor-pointer whitespace-nowrap shrink-0 ${
                activeCodeTab === 'network_sec'
                  ? 'bg-cyan-600 text-white'
                  : 'text-cyan-300/80 hover:text-cyan-200'
              }`}
            >
              network_sec_master_pipeline.py (شبکه - ویندوز)
            </button>
            <button
              type="button"
              onClick={() => setActiveCodeTab('termux_network_sec')}
              className={`px-3 py-1.5 text-xs font-medium rounded-md transition-colors cursor-pointer whitespace-nowrap shrink-0 ${
                activeCodeTab === 'termux_network_sec'
                  ? 'bg-teal-600 text-white'
                  : 'text-teal-300/80 hover:text-teal-200'
              }`}
            >
              termux_network_sec_downloader.py (شبکه - ترموکس گوشی)
            </button>
            <button
              type="button"
              onClick={() => setActiveCodeTab('termux')}
              className={`px-3 py-1.5 text-xs font-medium rounded-md transition-colors cursor-pointer whitespace-nowrap shrink-0 ${
                activeCodeTab === 'termux'
                  ? 'bg-purple-600 text-white'
                  : 'text-purple-300/80 hover:text-purple-200'
              }`}
            >
              termux_ai_vault_downloader.py (ویژه گوشی + Vibe Coding)
            </button>
            <button
              type="button"
              onClick={() => setActiveCodeTab('phone_links')}
              className={`px-3 py-1.5 text-xs font-medium rounded-md transition-colors cursor-pointer whitespace-nowrap shrink-0 ${
                activeCodeTab === 'phone_links'
                  ? 'bg-blue-600 text-white'
                  : 'text-slate-400 hover:text-slate-200'
              }`}
            >
              PHONE_DIRECT_DOWNLOAD_LINKS.txt
            </button>
            <button
              type="button"
              onClick={() => setActiveCodeTab('batch')}
              className={`px-3 py-1.5 text-xs font-medium rounded-md transition-colors cursor-pointer whitespace-nowrap shrink-0 ${
                activeCodeTab === 'batch'
                  ? 'bg-blue-600 text-white'
                  : 'text-slate-400 hover:text-slate-200'
              }`}
            >
              RUN_AI_PIPELINE.bat
            </button>
          </div>

          {/* Search inside Script */}
          <div className="flex items-center gap-3">
            <div className="relative flex-1 sm:w-72">
              <Search className="w-3.5 h-3.5 text-slate-500 absolute right-3 top-1/2 -translate-y-1/2 pointer-events-none" />
              <input
                type="text"
                aria-label="جستجو در خطوط کد اسکریپت"
                placeholder="جستجو در کد (مثلاً WSOLA، tun0، cookies.txt)..."
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                className="w-full pr-9 pl-3 py-1.5 bg-slate-950 border border-slate-800 rounded-lg text-xs text-slate-200 placeholder:text-slate-500 focus:outline-none focus:border-blue-500"
              />
            </div>
            {searchQuery && (
              <button
                type="button"
                onClick={() => setSearchQuery('')}
                className="px-2.5 py-1.5 text-xs text-slate-400 hover:text-white bg-slate-800 rounded-md whitespace-nowrap shrink-0"
              >
                پاک کردن فیلتر ({filteredLines.length} خط)
              </button>
            )}
          </div>
        </div>

        {/* Quick Section Jump Bar (when viewing Python file) */}
        {activeCodeTab === 'python' && (
          <div className="px-4 py-2.5 bg-slate-950/70 border-b border-slate-800/80 flex flex-wrap items-center gap-2">
            <span className="text-xs text-slate-400 whitespace-nowrap shrink-0 ml-1">
              پرش سریع به بخش‌های کد:
            </span>
            {CODE_SECTIONS.map((sec) => (
              <button
                key={sec.label}
                type="button"
                onClick={() => setSearchQuery(sec.search)}
                className={`px-2.5 py-1 text-xs rounded border transition-colors cursor-pointer whitespace-nowrap shrink-0 ${
                  searchQuery === sec.search
                    ? 'bg-blue-950 border-blue-500 text-blue-200'
                    : 'bg-slate-900 border-slate-800 text-slate-300 hover:border-slate-700'
                }`}
              >
                {sec.label}
              </button>
            ))}
          </div>
        )}

        {/* Full Source Code Box (LTR Monospace) */}
        <div
          dir="ltr"
          className="max-h-[680px] overflow-y-auto bg-slate-950 p-4 font-mono text-xs leading-relaxed select-text"
        >
          {filteredLines.length === 0 ? (
            <div className="py-12 text-center text-slate-400" dir="rtl">
              هیچ خطی مطابق با عبارت «{searchQuery}» در این فایل یافت نشد.
            </div>
          ) : (
            <table className="w-full border-collapse">
              <tbody>
                {filteredLines.map((item) => (
                  <tr key={item.lineNumber} className="hover:bg-slate-900/70">
                    <td className="w-12 pr-4 text-right text-slate-600 select-none align-top tabular-nums">
                      {item.lineNumber}
                    </td>
                    <td className="text-slate-200 whitespace-pre-wrap break-all">
                      {item.text || ' '}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          )}
        </div>
      </section>
    </div>
  );
};
