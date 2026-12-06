import React, { useState } from 'react';
import {
  ShieldCheck,
  WifiOff,
  Globe,
  HardDrive,
  Copy,
  Check,
  Server,
  Download,
  AlertTriangle,
  Zap,
  Terminal,
  Cpu,
  Layers,
  ExternalLink,
} from 'lucide-react';

export const IranResilienceView: React.FC = () => {
  const [copiedKey, setCopiedKey] = useState<string | null>(null);

  const handleCopy = (key: string, text: string) => {
    navigator.clipboard.writeText(text);
    setCopiedKey(key);
    setTimeout(() => setCopiedKey(null), 2500);
  };

  const localServerPy = `python -m http.server 8080 --directory dist`;
  const pipIranMirrorCmd = `pip install -i https://mirror-pypi.runflare.com/simple/ --trusted-host mirror-pypi.runflare.com yt-dlp edge-tts pypdf imageio-ffmpeg`;
  const ghPagesDeployCmd = `npm run build\nnpx gh-pages -d dist`;

  return (
    <div className="space-y-6">
      {/* Header Banner */}
      <section className="border border-emerald-500/30 bg-emerald-950/20 rounded-xl p-6 relative overflow-hidden">
        <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
          <div className="space-y-2 max-w-3xl">
            <div className="inline-flex items-center gap-2 px-2.5 py-1 rounded-md bg-emerald-500/20 text-emerald-400 text-xs font-semibold">
              <ShieldCheck className="w-3.5 h-3.5" />
              <span>معماری بقا در شبکه ملی و استقرار همه‌جانبه (Iran Intranet Proof)</span>
            </div>
            <h1 className="text-xl sm:text-2xl font-bold text-white tracking-tight">
              آمادگی کامل برای قطعی اینترنت بین‌الملل و لود منعطف روی تمام هاست‌ها
            </h1>
            <p className="text-sm text-slate-300 leading-relaxed">
              این برنامه طوری معماری شده که با قطع کامل ارتباط خارجی، فیلترینگ شدید، یا میزبانی روی هاست‌های رایگان و پولی (گیت‌هاب، کلودفلر، سرورهای داخلی لیارا و آروان، یا حتی حافظه فلش بدون اینترنت) ۱۰۰٪ پایدار بماند و بدون خطا اجرا شود.
            </p>
          </div>
          <div className="flex flex-col sm:flex-row gap-2 shrink-0">
            <div className="px-4 py-3 rounded-lg bg-slate-900 border border-slate-800 text-center">
              <div className="text-xs text-slate-400">وابستگی خارجی</div>
              <div className="text-lg font-bold text-emerald-400 font-mono">0 % (خودکفا)</div>
            </div>
            <div className="px-4 py-3 rounded-lg bg-slate-900 border border-slate-800 text-center">
              <div className="text-xs text-slate-400">پشتیبانی هاست</div>
              <div className="text-lg font-bold text-blue-400 font-mono">100 % منعطف</div>
            </div>
          </div>
        </div>
      </section>

      {/* 4 Pillars of National Intranet Resilience */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        {/* Pillar 1 */}
        <div className="border border-slate-800 bg-slate-900/60 rounded-xl p-4 space-y-2">
          <div className="w-8 h-8 rounded-lg bg-blue-500/10 text-blue-400 flex items-center justify-center font-bold">
            <WifiOff className="w-4 h-4" />
          </div>
          <h2 className="text-sm font-semibold text-white">صفر وابستگی به CDN خارجی</h2>
          <p className="text-xs text-slate-400 leading-relaxed">
            گوگل فونتز مسدودشونده حذف شده؛ تایپوگرافی فارسی از فونت‌های سیستم (وزیرمتن، تاهوما، سگوئی) استفاده می‌کند و لود صفحه در ۰ میلی‌ثانیه بدون معطلی DNS انجام می‌شود.
          </p>
        </div>

        {/* Pillar 2 */}
        <div className="border border-slate-800 bg-slate-900/60 rounded-xl p-4 space-y-2">
          <div className="w-8 h-8 rounded-lg bg-emerald-500/10 text-emerald-400 flex items-center justify-center font-bold">
            <HardDrive className="w-4 h-4" />
          </div>
          <h2 className="text-sm font-semibold text-white">مسیردهی نسبی برای تمام هاست‌ها</h2>
          <p className="text-xs text-slate-400 leading-relaxed">
            با تنظیم <code className="text-emerald-300 font-mono">base: './'</code> در Vite، برنامه هم در ریشه دامنه، هم در ساب‌دایرکتوری‌های GitHub Pages و هم در پوشه‌های لوکال بدون ارور ۴۰۴ لود می‌شود.
          </p>
        </div>

        {/* Pillar 3 */}
        <div className="border border-slate-800 bg-slate-900/60 rounded-xl p-4 space-y-2">
          <div className="w-8 h-8 rounded-lg bg-amber-500/10 text-amber-400 flex items-center justify-center font-bold">
            <Cpu className="w-4 h-4" />
          </div>
          <h2 className="text-sm font-semibold text-white">کش آفلاین PWA و سرویس‌ورکر</h2>
          <p className="text-xs text-slate-400 leading-relaxed">
            با یک بار باز شدن سایت در مرورگر، تمام کدهای سازنده اسکریپت‌ها در CacheStorage ذخیره می‌شوند و حتی در زمان قطع کامل کابل شبکه بدون اینترنت کار می‌کنند.
          </p>
        </div>

        {/* Pillar 4 */}
        <div className="border border-slate-800 bg-slate-900/60 rounded-xl p-4 space-y-2">
          <div className="w-8 h-8 rounded-lg bg-purple-500/10 text-purple-400 flex items-center justify-center font-bold">
            <Zap className="w-4 h-4" />
          </div>
          <h2 className="text-sm font-semibold text-white">ضد مسدودی بات و میرور پایتون</h2>
          <p className="text-xs text-slate-400 leading-relaxed">
            شبیه‌سازی کلاینت‌های Android/iOS در yt-dlp برای عبور از خطای بات در آی‌پی‌های VPN، همراه با سوئیچ خودکار به میرورهای پایتون داخلی ایران (Runflare).
          </p>
        </div>
      </div>

      {/* Deployment Matrix: GitHub, Domestic Hosts, Local Offline */}
      <section className="border border-slate-800 bg-slate-900/60 rounded-xl p-6 space-y-6">
        <div>
          <h2 className="text-base font-bold text-white flex items-center gap-2">
            <Server className="w-4 h-4 text-blue-400" />
            <span>راهنمای استقرار روی انواع هاست‌های رایگان، پولی و سرورهای داخلی ایران</span>
          </h2>
          <p className="text-xs text-slate-400 mt-1">
            چرا گیت‌هاب دردسر شد و چگونه با تنظیمات جدید روی هر پلتفرمی با ۱ کلیک کار می‌کند:
          </p>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-4">
          {/* Card 1: GitHub Pages & Free Hosts */}
          <div className="border border-slate-800 bg-slate-950/60 rounded-lg p-4 space-y-3 flex flex-col justify-between">
            <div className="space-y-2">
              <div className="flex items-center justify-between">
                <span className="text-xs font-bold text-blue-400">هاست‌های رایگان بین‌المللی</span>
                <span className="text-[11px] px-2 py-0.5 rounded bg-blue-500/10 text-blue-300">GitHub Pages / Vercel</span>
              </div>
              <h3 className="text-sm font-semibold text-white">رفع کامل دردسرهای GitHub Pages</h3>
              <p className="text-xs text-slate-300 leading-relaxed">
                علت دردسر در گیت‌هاب این بود که گیت‌هاب پروژه را در مسیر فرعی مانند <code className="text-amber-300 font-mono">/repo-name/</code> قرار می‌داد و مرورگر فایل‌های <code className="text-red-300 font-mono">/assets/</code> را در روت سرور جستجو می‌کرد و ارور ۴۰۴ می‌داد.
              </p>
              <div className="p-2.5 rounded bg-slate-900 text-xs font-mono text-emerald-300 border border-slate-800">
                base: './' → تمام فایل‌ها به صورت نسبی لود می‌شوند.
              </div>
            </div>
            <div className="pt-2">
              <button
                type="button"
                onClick={() => handleCopy('gh', ghPagesDeployCmd)}
                className="w-full flex items-center justify-center gap-2 px-3 py-2 text-xs font-semibold rounded bg-slate-800 hover:bg-slate-700 text-slate-200 transition-colors cursor-pointer"
              >
                {copiedKey === 'gh' ? <Check className="w-3.5 h-3.5 text-emerald-400" /> : <Copy className="w-3.5 h-3.5" />}
                <span>کپی دستور بیلد و دیپلوی گیت‌هاب</span>
              </button>
            </div>
          </div>

          {/* Card 2: Iranian Domestic Hosts */}
          <div className="border border-slate-800 bg-slate-950/60 rounded-lg p-4 space-y-3 flex flex-col justify-between">
            <div className="space-y-2">
              <div className="flex items-center justify-between">
                <span className="text-xs font-bold text-emerald-400">هاست‌های داخلی ایران</span>
                <span className="text-[11px] px-2 py-0.5 rounded bg-emerald-500/10 text-emerald-300">ابر آروان / لیارا / پارس‌پک</span>
              </div>
              <h3 className="text-sm font-semibold text-white">سازگاری با شبکه ملی (اینترنت داخلی)</h3>
              <p className="text-xs text-slate-300 leading-relaxed">
                با آپلود محتویات پوشه <code className="text-emerald-300 font-mono">dist</code> روی باکت ذخیره‌سازی ابری آروان (Object Storage) یا هاست استاتیک لیارا، سایت با ترافیک نیم‌بها و بدون نیاز به فیلترشکن حتی در قطعی کامل نت بین‌الملل باز می‌شود.
              </p>
              <div className="p-2.5 rounded bg-slate-900 text-xs font-mono text-slate-300 border border-slate-800">
                بدون اتصال به سرورهای خارج / CDN تحریم‌شده
              </div>
            </div>
            <div className="pt-2">
              <button
                type="button"
                onClick={() => handleCopy('pip', pipIranMirrorCmd)}
                className="w-full flex items-center justify-center gap-2 px-3 py-2 text-xs font-semibold rounded bg-slate-800 hover:bg-slate-700 text-slate-200 transition-colors cursor-pointer"
              >
                {copiedKey === 'pip' ? <Check className="w-3.5 h-3.5 text-emerald-400" /> : <Copy className="w-3.5 h-3.5" />}
                <span>کپی دستور میرور پایتون ایران</span>
              </button>
            </div>
          </div>

          {/* Card 3: Completely Offline / Portable USB */}
          <div className="border border-slate-800 bg-slate-950/60 rounded-lg p-4 space-y-3 flex flex-col justify-between">
            <div className="space-y-2">
              <div className="flex items-center justify-between">
                <span className="text-xs font-bold text-purple-400">حالت فوق‌امن آفلاین</span>
                <span className="text-[11px] px-2 py-0.5 rounded bg-purple-500/10 text-purple-300">فلش‌مموری / Local LAN</span>
              </div>
              <h3 className="text-sm font-semibold text-white">اجرا روی کامپیوتر فاقد اینترنت</h3>
              <p className="text-xs text-slate-300 leading-relaxed">
                می‌توانید پوشه <code className="text-emerald-300 font-mono">dist</code> را در یک فلش‌مموری کپی کرده و در هر سیستمی با یک دستور پایتون محلی اجرا کنید. تولید اسکریپت‌های چند مگابایتی در کلاینت مرورگر صورت می‌گیرد.
              </p>
              <div className="p-2.5 rounded bg-slate-900 text-xs font-mono text-amber-300 border border-slate-800">
                {localServerPy}
              </div>
            </div>
            <div className="pt-2">
              <button
                type="button"
                onClick={() => handleCopy('local', localServerPy)}
                className="w-full flex items-center justify-center gap-2 px-3 py-2 text-xs font-semibold rounded bg-slate-800 hover:bg-slate-700 text-slate-200 transition-colors cursor-pointer"
              >
                {copiedKey === 'local' ? <Check className="w-3.5 h-3.5 text-emerald-400" /> : <Copy className="w-3.5 h-3.5" />}
                <span>کپی دستور اجرای لوکال آفلاین</span>
              </button>
            </div>
          </div>
        </div>
      </section>

      {/* Solutions Table for Real-World Roadblocks */}
      <section className="border border-slate-800 bg-slate-900/60 rounded-xl p-6 space-y-4">
        <h2 className="text-base font-bold text-white flex items-center gap-2">
          <Zap className="w-4 h-4 text-amber-400" />
          <span>جدول راهکارهای تعبیه‌شده برای عبور از موانع شبکه و محدودیت‌ها</span>
        </h2>
        <div className="overflow-x-auto">
          <table className="w-full text-xs text-right border-collapse">
            <thead>
              <tr className="border-b border-slate-800 text-slate-400 bg-slate-950/40">
                <th className="p-3 font-semibold">محدودیت یا خطای رایج</th>
                <th className="p-3 font-semibold">دلیل در شرایط شبکه ایران</th>
                <th className="p-3 font-semibold">راهکار تعبیه‌شده در این نسخه</th>
                <th className="p-3 font-semibold">نتیجه اجرایی</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-800/60 text-slate-300">
              <tr>
                <td className="p-3 font-medium text-white">خطای بات یوتیوب (Sign in bot)</td>
                <td className="p-3 text-slate-400">آی‌پی سرورهای دیتاسنتر و VPN توسط یوتیوب محدود می‌شود</td>
                <td className="p-3 text-emerald-400 font-mono">--extractor-args youtube:player_client=android,ios,mweb</td>
                <td className="p-3 text-slate-300">عبور کامل بدون نیاز به لاگین دستی</td>
              </tr>
              <tr>
                <td className="p-3 font-medium text-white">ارور ۴۰۴ صفحه سفید در گیت‌هاب</td>
                <td className="p-3 text-slate-400">لود فایل‌ها از ریشه مطلق به جای زیرپوشه ریپازیتوری</td>
                <td className="p-3 text-emerald-400 font-mono">base: './' در تنظیمات Vite</td>
                <td className="p-3 text-slate-300">لود ۱۰۰٪ صحیح روی هر هاست و زیرپوشه</td>
              </tr>
              <tr>
                <td className="p-3 font-medium text-white">تایم‌اوت نصب پکیج‌های پایتون (Pip)</td>
                <td className="p-3 text-slate-400">کندی شدید یا فیلتر بودن PyPI بین‌المللی</td>
                <td className="p-3 text-emerald-400 font-mono">سوئیچ خودکار به میرور Runflare ایران</td>
                <td className="p-3 text-slate-300">نصب در چند ثانیه بدون قطعی</td>
              </tr>
              <tr>
                <td className="p-3 font-medium text-white">لود نشدن فونت‌ها و فونت بدقواره</td>
                <td className="p-3 text-slate-400">مسدود بودن fonts.googleapis.com در شبکه ملی</td>
                <td className="p-3 text-emerald-400">لود غیرمسدودکننده با فال‌بک کامل وزیرمتن و فونت‌های ویندوز</td>
                <td className="p-3 text-slate-300">رندر فوری بدون لکنت و ظاهر فارسی تمیز</td>
              </tr>
              <tr>
                <td className="p-3 font-medium text-white">افت ناگهانی ارتباط در حین دوبله</td>
                <td className="p-3 text-slate-400">نوسانات مداوم اتصال و قطع فیلترشکن</td>
                <td className="p-3 text-emerald-400">تفکیک مراحل، الگوریتم آفلاین WSOLA و ذخیره قطعات</td>
                <td className="p-3 text-slate-300">امکان ادامه بدون از دست رفتن فایل‌های قبلی</td>
              </tr>
            </tbody>
          </table>
        </div>
      </section>
    </div>
  );
};
