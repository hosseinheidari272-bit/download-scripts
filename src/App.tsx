/**
 * @license
 * SPDX-License-Identifier: Apache-2.0
 */

import React, { useState } from 'react';
import { Download } from 'lucide-react';
import {
  DEFAULT_SCRIPT_CONFIG,
  ScriptCustomConfig,
  generateMegaMultiMegabytePythonScript,
} from './utils/scriptGenerator';
import { ScriptStudioView } from './components/ScriptStudioView';
import { PipelineSimulatorView } from './components/PipelineSimulatorView';
import { CatalogBrowserView } from './components/CatalogBrowserView';
import { BugfixAnatomyView } from './components/BugfixAnatomyView';
import { IranResilienceView } from './components/IranResilienceView';

type MainTab = 'script_studio' | 'simulator_4mode' | 'catalog_57' | 'bugfixes_8' | 'iran_resilience';

export default function App() {
  const [activeTab, setActiveTab] = useState<MainTab>('script_studio');
  const [config, setConfig] = useState<ScriptCustomConfig>(DEFAULT_SCRIPT_CONFIG);
  const [downloadCount, setDownloadCount] = useState<number>(0);

  const handleHeaderDownloadMegaScript = () => {
    try {
      const megaPy = generateMegaMultiMegabytePythonScript(config);
      const blob = new Blob([megaPy], { type: 'text/x-python;charset=utf-8' });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = 'ai_course_master_pipeline.py';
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
      setDownloadCount((prev) => prev + 1);
    } catch (err) {
      console.error('Failed to download mega script from header:', err);
    }
  };

  return (
    <div className="min-h-screen w-full overflow-x-hidden bg-slate-950 text-slate-100 flex flex-col">
      {/* Strict 3-Zone Top Bar Contract */}
      <header className="flex items-center justify-between gap-3 sm:gap-8 px-4 sm:px-6 py-4 border-b border-slate-800 bg-slate-950/95 sticky top-0 z-30">
        {/* Zone 1: Brand Title (single text element, one line) */}
        <a
          href="#top"
          onClick={(e) => {
            e.preventDefault();
            setActiveTab('script_studio');
          }}
          className="text-sm sm:text-lg font-bold tracking-tight text-white truncate sm:whitespace-nowrap sm:shrink-0"
        >
          پایپلاین جامع هوش مصنوعی D:\ai_project
        </a>

        {/* Zone 2: 4 Single-line Navigation Links */}
        <nav aria-label="ناوبری اصلی" className="hidden md:flex items-center gap-6 text-sm font-medium">
          <button
            type="button"
            onClick={() => setActiveTab('script_studio')}
            className={`transition-colors whitespace-nowrap shrink-0 cursor-pointer pb-0.5 ${
              activeTab === 'script_studio'
                ? 'text-white border-b-2 border-blue-500'
                : 'text-slate-400 hover:text-white'
            }`}
          >
            اسکریپت کامل و دانلود
          </button>
          <button
            type="button"
            onClick={() => setActiveTab('simulator_4mode')}
            className={`transition-colors whitespace-nowrap shrink-0 cursor-pointer pb-0.5 ${
              activeTab === 'simulator_4mode'
                ? 'text-white border-b-2 border-blue-500'
                : 'text-slate-400 hover:text-white'
            }`}
          >
            منوی ۴ گانه و اجرای پایپلاین
          </button>
          <button
            type="button"
            onClick={() => setActiveTab('catalog_57')}
            className={`transition-colors whitespace-nowrap shrink-0 cursor-pointer pb-0.5 ${
              activeTab === 'catalog_57'
                ? 'text-white border-b-2 border-blue-500'
                : 'text-slate-400 hover:text-white'
            }`}
          >
            کاتالوگ ۵۷ ویدیو و مخزن
          </button>
          <button
            type="button"
            onClick={() => setActiveTab('bugfixes_8')}
            className={`transition-colors whitespace-nowrap shrink-0 cursor-pointer pb-0.5 ${
              activeTab === 'bugfixes_8'
                ? 'text-white border-b-2 border-blue-500'
                : 'text-slate-400 hover:text-white'
            }`}
          >
            کالبدشکافی ۸ خطای فنی
          </button>
          <button
            type="button"
            onClick={() => setActiveTab('iran_resilience')}
            className={`transition-colors whitespace-nowrap shrink-0 cursor-pointer pb-0.5 flex items-center gap-1.5 ${
              activeTab === 'iran_resilience'
                ? 'text-emerald-400 border-b-2 border-emerald-500 font-semibold'
                : 'text-emerald-400/80 hover:text-emerald-300'
            }`}
          >
            <span className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse"></span>
            بقا در اینترنت ایران و هاست‌ها
          </button>
        </nav>

        {/* Zone 3: 1 Primary Action Button */}
        <div className="flex items-center gap-3 shrink-0">
          <button
            type="button"
            onClick={handleHeaderDownloadMegaScript}
            className="flex items-center gap-2 px-4 py-2 text-xs font-semibold text-white bg-blue-600 rounded-lg hover:bg-blue-500 transition-colors whitespace-nowrap shrink-0 cursor-pointer"
          >
            <Download className="w-3.5 h-3.5 shrink-0" />
            <span>
              دانلود مستقیم اسکریپت (.py)
              {downloadCount > 0 ? ` (${downloadCount})` : ''}
            </span>
          </button>
        </div>
      </header>

      {/* Mobile Navigation Bar (visible only on small screens) */}
      <div className="md:hidden flex items-center gap-2 px-4 py-2.5 bg-slate-900 border-b border-slate-800 overflow-x-auto">
        <button
          type="button"
          onClick={() => setActiveTab('script_studio')}
          className={`px-3 py-1.5 text-xs rounded-md whitespace-nowrap shrink-0 ${
            activeTab === 'script_studio' ? 'bg-blue-600 text-white font-semibold' : 'text-slate-300'
          }`}
        >
          اسکریپت کامل و دانلود
        </button>
        <button
          type="button"
          onClick={() => setActiveTab('simulator_4mode')}
          className={`px-3 py-1.5 text-xs rounded-md whitespace-nowrap shrink-0 ${
            activeTab === 'simulator_4mode' ? 'bg-blue-600 text-white font-semibold' : 'text-slate-300'
          }`}
        >
          منوی ۴ گانه و پایپلاین
        </button>
        <button
          type="button"
          onClick={() => setActiveTab('catalog_57')}
          className={`px-3 py-1.5 text-xs rounded-md whitespace-nowrap shrink-0 ${
            activeTab === 'catalog_57' ? 'bg-blue-600 text-white font-semibold' : 'text-slate-300'
          }`}
        >
          کاتالوگ ۵۷ ویدیو
        </button>
        <button
          type="button"
          onClick={() => setActiveTab('bugfixes_8')}
          className={`px-3 py-1.5 text-xs rounded-md whitespace-nowrap shrink-0 ${
            activeTab === 'bugfixes_8' ? 'bg-blue-600 text-white font-semibold' : 'text-slate-300'
          }`}
        >
          ۸ خطای فنی
        </button>
        <button
          type="button"
          onClick={() => setActiveTab('iran_resilience')}
          className={`px-3 py-1.5 text-xs rounded-md whitespace-nowrap shrink-0 ${
            activeTab === 'iran_resilience' ? 'bg-emerald-600 text-white font-semibold' : 'text-emerald-400'
          }`}
        >
          بقا در اینترنت ایران
        </button>
      </div>

      {/* Main Content Container */}
      <main className="flex-1 max-w-[1380px] w-full mx-auto px-4 sm:px-6 py-6">
        {activeTab === 'script_studio' && (
          <ScriptStudioView
            config={config}
            onChangeConfig={setConfig}
            onDownloadMegaScript={() => setDownloadCount((prev) => prev + 1)}
          />
        )}

        {activeTab === 'simulator_4mode' && (
          <PipelineSimulatorView config={config} onChangeConfig={setConfig} />
        )}

        {activeTab === 'catalog_57' && <CatalogBrowserView />}

        {activeTab === 'bugfixes_8' && <BugfixAnatomyView />}

        {activeTab === 'iran_resilience' && <IranResilienceView />}
      </main>

      {/* Quiet Footer */}
      <footer className="border-t border-slate-900 px-6 py-4 text-xs text-slate-500 flex flex-col sm:flex-row items-center justify-between gap-2">
        <div>
          سیستم خودکار دانلود، ترجمه SubFlow AI و دوبله فارسی دوره هوش مصنوعی (مسیر پیش‌فرض: D:\ai_project)
        </div>
        <div className="font-mono tabular-nums" dir="ltr">
          57 Videos · 12 Git Repos · 65 Python Wheels · fa-IR-FaridNeural 24kHz WSOLA
        </div>
      </footer>
    </div>
  );
}
