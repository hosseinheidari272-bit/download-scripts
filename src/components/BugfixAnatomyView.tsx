import React from 'react';
import { BUGFIX_ANATOMY, API_KEYS, TRANSLATION_MODELS, SUPERVISOR_MODELS, AI_STUDIO_URLS } from '../data/catalogData';

export const BugfixAnatomyView: React.FC = () => {
  return (
    <div className="space-y-6">
      {/* AI Manager & Dual Chrome AI Studio Summary */}
      <section className="border border-slate-800 bg-slate-900/70 rounded-xl p-6 space-y-4">
        <h2 className="text-lg font-bold text-white">
          معماری مدیریت هوشمند هوش مصنوعی (۳ کلید API + ۲ پنجره کروم Google AI Studio)
        </h2>
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-4 text-xs">
          <div className="p-4 bg-slate-950 border border-slate-800 rounded-lg space-y-2">
            <div className="font-semibold text-blue-400">۱. چرخش خودکار ۳ کلید API</div>
            <div className="space-y-1 font-mono text-slate-300" dir="ltr">
              {API_KEYS.map((key, i) => (
                <div key={i} className="truncate">
                  Key #{i + 1}: {key}
                </div>
              ))}
            </div>
            <p className="text-slate-400">
              مدل‌های ترجمه: {TRANSLATION_MODELS.join(' · ')}
            </p>
          </div>

          <div className="p-4 bg-slate-950 border border-slate-800 rounded-lg space-y-2">
            <div className="font-semibold text-emerald-400">
              ۲. پنجره اول کروم (مترجم و ناظر)
            </div>
            <div className="font-mono text-slate-200 break-all" dir="ltr">
              {AI_STUDIO_URLS.translatorWindow}
            </div>
            <p className="text-slate-400 leading-relaxed">
              وقتی سهمیه کلیدهای API تمام شود، به طور خودکار برای ترجمه دسته‌های ۳۵تایی زیرنویس و کتاب‌ها فعال می‌شود (همراه با ارسال Escape جهت بستن پنجره خطای ۵۲۰).
            </p>
          </div>

          <div className="p-4 bg-slate-950 border border-slate-800 rounded-lg space-y-2">
            <div className="font-semibold text-amber-400">
              ۳. پنجره دوم کروم (پزشک کد Argon 4)
            </div>
            <div className="font-mono text-slate-200 break-all" dir="ltr">
              {AI_STUDIO_URLS.codeDoctorWindow}
            </div>
            <p className="text-slate-400 leading-relaxed">
              استفاده انحصاری از مدل‌های {SUPERVISOR_MODELS.join(' / ')} برای آپلود مستقیم فایل اسکریپت (بدون کپی در کلیپ‌بورد) و دریافت کد کامل و خلاصه‌نشده جهت اصلاح خودکار.
            </p>
          </div>
        </div>
      </section>

      {/* 8 Bugfixes Grid */}
      <section className="space-y-4">
        <h2 className="text-lg font-bold text-white">
          کالبدشکافی کامل ۸ خطای فنی رفع‌شده در کد اسکریپت
        </h2>
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-5">
          {BUGFIX_ANATOMY.map((bug) => (
            <article
              key={bug.id}
              className="border border-slate-800 bg-slate-900/70 rounded-xl p-5 flex flex-col justify-between space-y-4"
            >
              <div className="space-y-2.5">
                <div className="flex items-center justify-between gap-2 text-xs text-slate-400 font-mono tabular-nums">
                  <span>BUGFIX #{bug.id}</span>
                  <span className="truncate max-w-xs text-amber-300" dir="ltr">
                    {bug.errorSignature}
                  </span>
                </div>
                <h3 className="text-base font-bold text-white">{bug.title}</h3>
                <div className="text-xs text-slate-300 leading-relaxed">
                  <strong className="text-slate-100">مشکل چه بود؟ </strong>
                  {bug.problem}
                </div>
                <div className="text-xs text-emerald-300 leading-relaxed">
                  <strong className="text-emerald-200">راه‌حل اعمال‌شده در اسکریپت: </strong>
                  {bug.solution}
                </div>
              </div>

              <pre
                dir="ltr"
                className="p-3 bg-slate-950 border border-slate-800 rounded-lg font-mono text-xs text-slate-200 overflow-x-auto"
              >
                <code>{bug.codeSnippet}</code>
              </pre>
            </article>
          ))}
        </div>
      </section>
    </div>
  );
};
