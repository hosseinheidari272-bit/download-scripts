import React, { useState, useMemo } from 'react';
import { Search, Copy, Check, ExternalLink } from 'lucide-react';
import {
  COURSES_CATALOG,
  GIT_REPOSITORIES,
  DIRECT_FILES_AND_INSTALLERS,
  OFFLINE_PYTHON_PACKAGES,
  PRETRAINED_CACHED_MODELS,
  PROJECT_PATHS,
} from '../data/catalogData';

type CatalogSection = 'videos_57' | 'git_12' | 'direct_files' | 'python_62' | 'paths_19';

export const CatalogBrowserView: React.FC = () => {
  const [activeSubTab, setActiveSubTab] = useState<CatalogSection>('videos_57');
  const [videoFilter, setVideoFilter] = useState<'all' | 'roadmap' | 'ms_genai'>('all');
  const [searchTerm, setSearchTerm] = useState('');
  const [copiedId, setCopiedId] = useState<string | null>(null);

  const filteredVideos = useMemo(() => {
    return COURSES_CATALOG.filter((v) => {
      if (videoFilter !== 'all' && v.category !== videoFilter) return false;
      if (!searchTerm.trim()) return true;
      const q = searchTerm.toLowerCase();
      return (
        v.title.toLowerCase().includes(q) ||
        v.persianTitle.toLowerCase().includes(q) ||
        v.phaseOrSection.toLowerCase().includes(q) ||
        v.urlOrQuery.toLowerCase().includes(q)
      );
    });
  }, [videoFilter, searchTerm]);

  const handleCopyText = async (key: string, text: string) => {
    try {
      await navigator.clipboard.writeText(text);
      setCopiedId(key);
      setTimeout(() => setCopiedId(null), 1800);
    } catch {
      // ignore clipboard errors
    }
  };

  return (
    <div className="space-y-6">
      {/* Sub-Navigation & Search */}
      <div className="border border-slate-800 bg-slate-900/70 rounded-xl p-5 flex flex-col lg:flex-row lg:items-center lg:justify-between gap-4">
        <div className="flex flex-wrap items-center gap-1.5 p-1 bg-slate-950 rounded-lg border border-slate-800">
          <button
            type="button"
            onClick={() => setActiveSubTab('videos_57')}
            className={`px-3 py-1.5 text-xs font-medium rounded-md transition-colors cursor-pointer whitespace-nowrap shrink-0 ${
              activeSubTab === 'videos_57'
                ? 'bg-blue-600 text-white'
                : 'text-slate-400 hover:text-slate-200'
            }`}
          >
            ۵۷ ویدیوی آموزشی (۳۶ + ۲۱)
          </button>
          <button
            type="button"
            onClick={() => setActiveSubTab('direct_files')}
            className={`px-3 py-1.5 text-xs font-medium rounded-md transition-colors cursor-pointer whitespace-nowrap shrink-0 ${
              activeSubTab === 'direct_files'
                ? 'bg-blue-600 text-white'
                : 'text-slate-400 hover:text-slate-200'
            }`}
          >
            مدل‌های GGUF، کتاب‌ها و نصبی‌ها ({DIRECT_FILES_AND_INSTALLERS.length})
          </button>
          <button
            type="button"
            onClick={() => setActiveSubTab('git_12')}
            className={`px-3 py-1.5 text-xs font-medium rounded-md transition-colors cursor-pointer whitespace-nowrap shrink-0 ${
              activeSubTab === 'git_12'
                ? 'bg-blue-600 text-white'
                : 'text-slate-400 hover:text-slate-200'
            }`}
          >
            ۱۲ مخزن گیت‌هاب
          </button>
          <button
            type="button"
            onClick={() => setActiveSubTab('python_62')}
            className={`px-3 py-1.5 text-xs font-medium rounded-md transition-colors cursor-pointer whitespace-nowrap shrink-0 ${
              activeSubTab === 'python_62'
                ? 'bg-blue-600 text-white'
                : 'text-slate-400 hover:text-slate-200'
            }`}
          >
            ۶۵ پکیج پایتون (Wheels)
          </button>
          <button
            type="button"
            onClick={() => setActiveSubTab('paths_19')}
            className={`px-3 py-1.5 text-xs font-medium rounded-md transition-colors cursor-pointer whitespace-nowrap shrink-0 ${
              activeSubTab === 'paths_19'
                ? 'bg-blue-600 text-white'
                : 'text-slate-400 hover:text-slate-200'
            }`}
          >
            مسیرهای D:\ai_project
          </button>
        </div>

        <div className="relative w-full lg:w-80">
          <Search className="w-3.5 h-3.5 text-slate-500 absolute right-3 top-1/2 -translate-y-1/2 pointer-events-none" />
          <input
            type="text"
            aria-label="جستجو در کاتالوگ دوره"
            placeholder="جستجوی عنوان ویدیو، فاز، مدل یا لینک..."
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
            className="w-full pr-9 pl-3 py-1.5 bg-slate-950 border border-slate-800 rounded-lg text-xs text-slate-200 placeholder:text-slate-500 focus:outline-none focus:border-blue-500"
          />
        </div>
      </div>

      {/* 1. 57 Videos Table */}
      {activeSubTab === 'videos_57' && (
        <div className="border border-slate-800 bg-slate-900/70 rounded-xl overflow-hidden">
          <div className="p-4 border-b border-slate-800 flex flex-wrap items-center justify-between gap-3">
            <div className="flex items-center gap-1.5">
              <button
                type="button"
                onClick={() => setVideoFilter('all')}
                className={`px-3 py-1 text-xs rounded-md transition-colors cursor-pointer whitespace-nowrap ${
                  videoFilter === 'all'
                    ? 'bg-slate-800 text-white font-semibold'
                    : 'text-slate-400 hover:text-white'
                }`}
              >
                همه ۵۷ ویدیو
              </button>
              <button
                type="button"
                onClick={() => setVideoFilter('roadmap')}
                className={`px-3 py-1 text-xs rounded-md transition-colors cursor-pointer whitespace-nowrap ${
                  videoFilter === 'roadmap'
                    ? 'bg-slate-800 text-white font-semibold'
                    : 'text-slate-400 hover:text-white'
                }`}
              >
                نقشه راه جامع AI (۳۶ ویدیو در ۹ فاز)
              </button>
              <button
                type="button"
                onClick={() => setVideoFilter('ms_genai')}
                className={`px-3 py-1 text-xs rounded-md transition-colors cursor-pointer whitespace-nowrap ${
                  videoFilter === 'ms_genai'
                    ? 'bg-slate-800 text-white font-semibold'
                    : 'text-slate-400 hover:text-white'
                }`}
              >
                دوره ۲۱ درس Generative AI مایکروسافت (۲۱ ویدیو)
              </button>
            </div>
            <span className="text-xs text-slate-400 font-mono tabular-nums">
              تعداد نتایج: {filteredVideos.length} از 57
            </span>
          </div>

          <div className="overflow-x-auto">
            <table className="w-full text-right border-collapse text-xs">
              <thead>
                <tr className="border-b border-slate-800 bg-slate-950/80 text-slate-400">
                  <th className="py-3 px-4 font-medium w-16">#</th>
                  <th className="py-3 px-4 font-medium">فاز / پوشه مقصد</th>
                  <th className="py-3 px-4 font-medium">شناسه فایل</th>
                  <th className="py-3 px-4 font-medium">عنوان اصلی و فارسی درس</th>
                  <th className="py-3 px-4 font-medium">لینک یوتیوب / کوئری yt-dlp</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-800/70">
                {filteredVideos.map((vid) => (
                  <tr key={vid.globalIndex} className="hover:bg-slate-800/40">
                    <td className="py-3 px-4 font-mono text-slate-400 tabular-nums">
                      {vid.globalIndex}/57
                    </td>
                    <td className="py-3 px-4 font-mono text-blue-300" dir="ltr">
                      {vid.phaseOrSection}
                    </td>
                    <td className="py-3 px-4 font-mono text-emerald-400" dir="ltr">
                      {vid.id}
                    </td>
                    <td className="py-3 px-4">
                      <div className="font-semibold text-slate-100" dir="ltr">
                        {vid.title}
                      </div>
                      <div className="text-slate-400 mt-0.5">{vid.persianTitle}</div>
                    </td>
                    <td className="py-3 px-4 font-mono" dir="ltr">
                      <div className="flex items-center gap-2">
                        <span className="text-slate-300 truncate max-w-xs">{vid.urlOrQuery}</span>
                        <button
                          type="button"
                          aria-label={`کپی لینک ${vid.title}`}
                          onClick={() => handleCopyText(`vid-${vid.globalIndex}`, vid.urlOrQuery)}
                          className="p-1.5 rounded bg-slate-800 hover:bg-slate-700 text-slate-300 shrink-0 cursor-pointer"
                        >
                          {copiedId === `vid-${vid.globalIndex}` ? (
                            <Check className="w-3.5 h-3.5 text-emerald-400" />
                          ) : (
                            <Copy className="w-3.5 h-3.5" />
                          )}
                        </button>
                      </div>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}

      {/* 2. Direct Files, Books, GGUF Models, Installers, Datasets */}
      {activeSubTab === 'direct_files' && (
        <div className="space-y-4">
          <div className="border border-slate-800 bg-slate-900/70 rounded-xl overflow-hidden">
            <div className="overflow-x-auto">
              <table className="w-full text-right border-collapse text-xs">
                <thead>
                  <tr className="border-b border-slate-800 bg-slate-950/80 text-slate-400">
                    <th className="py-3 px-4 font-medium">نام فایل</th>
                    <th className="py-3 px-4 font-medium">دسته‌بندی</th>
                    <th className="py-3 px-4 font-medium">حجم تقریبی</th>
                    <th className="py-3 px-4 font-medium">رفتار در گزینه ۴</th>
                    <th className="py-3 px-4 font-medium">لینک مستقیم دانلود</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/70">
                  {DIRECT_FILES_AND_INSTALLERS.map((item) => (
                    <tr key={item.name} className="hover:bg-slate-800/40">
                      <td className="py-3 px-4 font-mono text-slate-100" dir="ltr">
                        {item.name}
                      </td>
                      <td className="py-3 px-4 font-mono text-blue-300">{item.category}</td>
                      <td className="py-3 px-4 font-mono text-slate-300 tabular-nums" dir="ltr">
                        {item.sizeEstimate}
                      </td>
                      <td className="py-3 px-4 text-slate-300">
                        {item.skipBecauseVsCodeInstalled
                          ? 'رد خودکار (VS Code نصب است)'
                          : item.skipInMode4
                          ? 'ذخیره در PHONE_DIRECT_DOWNLOAD_LINKS.txt'
                          : 'دانلود و ترجمه در سیستم'}
                      </td>
                      <td className="py-3 px-4 font-mono" dir="ltr">
                        <div className="flex items-center gap-2">
                          <a
                            href={item.url}
                            target="_blank"
                            rel="noreferrer"
                            className="text-blue-400 hover:underline truncate max-w-sm flex items-center gap-1"
                          >
                            <span className="truncate">{item.url}</span>
                            <ExternalLink className="w-3 h-3 shrink-0" />
                          </a>
                          <button
                            type="button"
                            aria-label={`کپی لینک ${item.name}`}
                            onClick={() => handleCopyText(item.name, item.url)}
                            className="p-1.5 rounded bg-slate-800 hover:bg-slate-700 text-slate-300 shrink-0 cursor-pointer"
                          >
                            {copiedId === item.name ? (
                              <Check className="w-3.5 h-3.5 text-emerald-400" />
                            ) : (
                              <Copy className="w-3.5 h-3.5" />
                            )}
                          </button>
                        </div>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>

          <div className="border border-slate-800 bg-slate-900/70 rounded-xl p-4 text-xs text-slate-300 space-y-1">
            <div className="font-semibold text-white">
              مدل‌های Pretrained کش‌شده در Torchvision و HuggingFace:
            </div>
            <div className="font-mono text-slate-400" dir="ltr">
              Torchvision: {PRETRAINED_CACHED_MODELS.torchvision.join(', ')} · HuggingFace:{' '}
              {PRETRAINED_CACHED_MODELS.huggingface.join(', ')}
            </div>
          </div>
        </div>
      )}

      {/* 3. 12 Git Repositories */}
      {activeSubTab === 'git_12' && (
        <div className="border border-slate-800 bg-slate-900/70 rounded-xl overflow-hidden">
          <table className="w-full text-right border-collapse text-xs">
            <thead>
              <tr className="border-b border-slate-800 bg-slate-950/80 text-slate-400">
                <th className="py-3 px-4 font-medium">نام پوشه در 02_git_repositories</th>
                <th className="py-3 px-4 font-medium">توضیحات</th>
                <th className="py-3 px-4 font-medium">آدرس گیت‌هاب</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-800/70">
              {GIT_REPOSITORIES.map((repo) => (
                <tr key={repo.id} className="hover:bg-slate-800/40">
                  <td className="py-3 px-4 font-mono text-emerald-400" dir="ltr">
                    {repo.name}
                  </td>
                  <td className="py-3 px-4 text-slate-300">{repo.descriptionFa}</td>
                  <td className="py-3 px-4 font-mono" dir="ltr">
                    <div className="flex items-center gap-2">
                      <a
                        href={repo.url}
                        target="_blank"
                        rel="noreferrer"
                        className="text-blue-400 hover:underline truncate max-w-xs"
                      >
                        {repo.url}
                      </a>
                      <button
                        type="button"
                        aria-label={`کپی آدرس مخزن ${repo.name}`}
                        onClick={() => handleCopyText(repo.id, repo.url)}
                        className="p-1.5 rounded bg-slate-800 hover:bg-slate-700 text-slate-300 shrink-0 cursor-pointer"
                      >
                        {copiedId === repo.id ? (
                          <Check className="w-3.5 h-3.5 text-emerald-400" />
                        ) : (
                          <Copy className="w-3.5 h-3.5" />
                        )}
                      </button>
                    </div>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}

      {/* 4. 62 Offline Python Packages */}
      {activeSubTab === 'python_62' && (
        <div className="border border-slate-800 bg-slate-900/70 rounded-xl p-6 space-y-4">
          <div className="flex items-center justify-between">
            <h3 className="text-sm font-bold text-white">
              لیست کامل ۶۲ پکیج پایتون آفلاین (ذخیره در 01_python_wheels)
            </h3>
            <button
              type="button"
              onClick={() =>
                handleCopyText(
                  'pip-all',
                  `pip download -d "D:\\ai_project\\00_Offline_Survival_Vault\\01_python_wheels" ${OFFLINE_PYTHON_PACKAGES.join(' ')}`
                )
              }
              className="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-xs text-slate-200 rounded-lg cursor-pointer"
            >
              {copiedId === 'pip-all' ? 'دستور pip download کپی شد ✓' : 'کپی دستور یک‌جای pip download'}
            </button>
          </div>
          <div className="grid grid-cols-2 sm:grid-cols-4 md:grid-cols-6 gap-2.5" dir="ltr">
            {OFFLINE_PYTHON_PACKAGES.map((pkg) => (
              <div
                key={pkg}
                className="px-3 py-2 bg-slate-950 border border-slate-800 rounded-lg font-mono text-xs text-slate-200 truncate"
              >
                {pkg}
              </div>
            ))}
          </div>
        </div>
      )}

      {/* 5. Project Paths */}
      {activeSubTab === 'paths_19' && (
        <div className="border border-slate-800 bg-slate-900/70 rounded-xl overflow-hidden">
          <table className="w-full text-right border-collapse text-xs">
            <thead>
              <tr className="border-b border-slate-800 bg-slate-950/80 text-slate-400">
                <th className="py-3 px-4 font-medium">نام ثابت در اسکریپت</th>
                <th className="py-3 px-4 font-medium">مسیر کامل در ویندوز</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-800/70">
              {Object.entries(PROJECT_PATHS).map(([k, v]) => (
                <tr key={k} className="hover:bg-slate-800/40">
                  <td className="py-3 px-4 font-mono text-blue-400" dir="ltr">
                    {k}
                  </td>
                  <td className="py-3 px-4 font-mono text-slate-200" dir="ltr">
                    {v}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
};
