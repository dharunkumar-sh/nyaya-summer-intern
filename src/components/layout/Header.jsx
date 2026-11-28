import { Menu, X, Languages, Sun, Moon } from 'lucide-react';
import { useReasoner } from '../../context/ReasonerContext';

export default function Header({
  sidebarOpen,
  setSidebarOpen,
  activeCorpus = null,
}) {
  const reasoner = useReasoner();
  const { corpus, theme = 'light', setTheme, language = 'en', setLanguage } = reasoner || {};
  const currentCorpus = corpus || activeCorpus;

  return (
    <header className="sticky top-0 z-40 w-full bg-[#0a1020] border-b border-slate-800/90 text-white shadow-md select-none">
      <div className="flex items-center justify-between h-16 px-3 sm:px-5 lg:px-6">
        {/* Left: Mobile Toggle + Lotus Logo + Title & Subtitle */}
        <div className="flex items-center gap-2.5 sm:gap-3.5 min-w-0">
          <button
            type="button"
            onClick={() => setSidebarOpen(!sidebarOpen)}
            className="lg:hidden p-2 rounded-lg text-slate-400 hover:text-white hover:bg-slate-800/80 transition-colors focus:outline-none cursor-pointer"
            aria-label="Toggle Navigation"
            aria-expanded={sidebarOpen}
            aria-controls="workspace-sidebar"
          >
            {sidebarOpen ? (
              <X className="w-5 h-5" />
            ) : (
              <Menu className="w-5 h-5" />
            )}
          </button>

          {/* Application Logo */}
          <div className="flex items-center gap-3 min-w-0">
            <div className="p-1 rounded-xl bg-slate-900/90 border border-purple-500/30 shadow-inner flex items-center justify-center shrink-0">
              <img
                src="/logo.png"
                alt="Application Logo"
                className="w-7 h-7 sm:w-8 sm:h-8 object-contain drop-shadow-[0_1px_4px_rgba(168,85,247,0.4)]"
              />
            </div>

            <div className="min-w-0">
              <div className="flex items-center gap-2">
                <h1 className="text-sm sm:text-base md:text-lg font-bold text-slate-100 tracking-tight leading-tight">
                  Tol<span className="text-purple-400">Nyāya</span>
                </h1>
                <span className="hidden xs:inline-block px-1.5 py-0.5 rounded text-[10px] font-semibold bg-purple-500/20 text-purple-300 border border-purple-500/30">
                  v2.6
                </span>
              </div>
              <p className="text-[10px] sm:text-[11px] text-slate-400 font-medium tracking-wide truncate">
                Neuro-Symbolic Reasoner for Classical Tamil Knowledge
              </p>
            </div>
          </div>
        </div>

        {/* Right: Language, Theme, and Corpus Controls */}
        <div className="flex items-center gap-2 sm:gap-3 shrink-0 relative">
          <button type="button" onClick={() => setLanguage?.(language === 'en' ? 'ta' : 'en')} aria-label={language === 'en' ? 'Switch to Tamil' : 'Switch to English'} title={language === 'en' ? 'Switch to Tamil' : 'Switch to English'} className="inline-flex items-center gap-1.5 rounded-lg border border-slate-700 px-2 py-1.5 text-xs text-slate-200 hover:bg-slate-800 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-purple-400 cursor-pointer">
            <Languages className="h-4 w-4" aria-hidden="true" /><span>{language === 'en' ? 'தமிழ்' : 'EN'}</span>
          </button>
          <button type="button" onClick={() => setTheme?.(theme === 'light' ? 'dark' : 'light')} aria-label={`Switch to ${theme === 'light' ? 'dark' : 'light'} theme`} title={`Switch to ${theme === 'light' ? 'dark' : 'light'} theme`} className="inline-flex h-8 w-8 items-center justify-center rounded-lg border border-slate-700 text-slate-200 hover:bg-slate-800 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-purple-400 cursor-pointer">
            {theme === 'light' ? <Moon className="h-4 w-4" aria-hidden="true" /> : <Sun className="h-4 w-4" aria-hidden="true" />}
          </button>
          {currentCorpus && (
            <div className="hidden md:flex items-center gap-2 px-3 py-1.5 rounded-lg bg-slate-900/90 border border-slate-800 text-xs text-slate-300">
              <span className="text-slate-400">Corpus:</span>
              <span className="font-semibold text-purple-300 truncate max-w-32.5 sm:max-w-none">
                {currentCorpus.name}
              </span>
              <span className="text-slate-600">•</span>
              <span className="font-mono text-slate-400 text-[11px]">
                {currentCorpus.formattedCount}
              </span>
            </div>
          )}

        </div>
      </div>
    </header>
  );
}
