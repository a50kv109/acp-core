import React from 'react';
import { useTranslation } from 'react-i18next';
import LanguageSwitcher from './components/LanguageSwitcher';

export default function App() {
  const { t } = useTranslation();
  return (
    <div className="w-full h-full bg-[#0d1117] text-[#c9d1d9] flex flex-col font-sans overflow-hidden">
      <nav className="h-16 border-b border-[#30363d] bg-[#161b22] flex items-center justify-between px-8 shrink-0">
        <div className="flex items-center gap-3">
          <svg height="32" viewBox="0 0 16 16" width="32" className="fill-white opacity-90">
            <path d="M8 0c4.42 0 8 3.58 8 8a8.013 8.013 0 0 1-5.45 7.59c-.4.08-.55-.17-.55-.38 0-.27.01-1.13.01-2.2 0-.75-.25-1.23-.54-1.48 1.78-.2 3.65-.88 3.65-3.95 0-.88-.31-1.59-.82-2.15.08-.2.36-1.02-.08-2.12 0 0-.67-.22-2.2.82-.64-.18-1.32-.27-2-.27-.68 0-1.36.09-2 .27-1.53-1.03-2.2-.82-2.2-.82-.44 1.1-.16 1.92-.08 2.12-.51.56-.82 1.28-.82 2.15 0 3.06 1.86 3.75 3.64 3.95-.23.2-.44.55-.51 1.07-.46.21-1.61.55-2.33-.66-.15-.24-.6-.83-1.23-.82-.67.01-.27.38.01.53.34.19.73.9.82 1.13.16.45.68 1.31 2.69.94 0 .67.01 1.3.01 1.49 0 .21-.15.45-.55.38A7.995 7.995 0 0 1 0 8c0-4.42 3.58-8 8-8Z"></path>
          </svg>
          <div className="flex items-center gap-1 text-xl font-semibold">
            <span className="text-[#58a6ff] hover:underline cursor-pointer">a50kv109</span>
            <span className="text-[#8b949e]">/</span>
            <span className="text-white">acp-core</span>
            <span className="ml-2 text-xs border border-[#30363d] rounded-full px-2 py-0.5 text-[#8b949e] font-normal">{t('public')}</span>
          </div>
        </div>
        <div className="flex items-center gap-4 text-sm font-medium">
          <LanguageSwitcher />
          <div className="flex border border-[#30363d] rounded-md overflow-hidden bg-[#21262d]">
            <button className="px-3 py-1 border-r border-[#30363d] hover:bg-[#30363d] cursor-pointer">Star</button>
            <span className="px-3 py-1">1.2k</span>
          </div>
          <div className="flex border border-[#30363d] rounded-md overflow-hidden bg-[#21262d]">
            <button className="px-3 py-1 border-r border-[#30363d] hover:bg-[#30363d] cursor-pointer">Fork</button>
            <span className="px-3 py-1">142</span>
          </div>
        </div>
      </nav>
      <main className="flex-grow flex p-6 gap-6 overflow-hidden">
        <div className="flex-grow flex flex-col gap-6 overflow-hidden">
          <div className="bg-[#0d1117] border border-[#30363d] rounded-xl p-8 flex flex-col h-full overflow-hidden shadow-2xl ring-1 ring-white/5">
            <div className="mb-8 border-b border-[#30363d] pb-6 shrink-0">
              <h1 className="text-4xl font-extrabold text-white mb-3 tracking-tight">{t('title')}</h1>
              <p className="text-xl text-[#8b949e] leading-relaxed">{t('description')}</p>
              <div className="flex gap-3 mt-6">
                <span className="bg-[#238636]/10 text-[#2ea043] border border-[#238636]/30 px-3 py-1 rounded-full text-xs font-mono uppercase tracking-wider">Safety Grade</span>
                <span className="bg-[#1f6feb]/10 text-[#58a6ff] border border-[#1f6feb]/30 px-3 py-1 rounded-full text-xs font-mono uppercase tracking-wider">Zero-Learning</span>
                <span className="bg-[#8b949e]/10 text-[#8b949e] border border-[#8b949e]/30 px-3 py-1 rounded-full text-xs font-mono uppercase tracking-wider">Deterministic</span>
              </div>
            </div>
            <div className="flex-grow overflow-hidden grid grid-cols-2 gap-8">
              <div className="flex flex-col gap-4">
                <h2 className="text-lg font-semibold text-white border-b border-[#30363d] pb-2">Architecture</h2>
                <div className="bg-[#161b22] border border-[#30363d] p-4 rounded-lg flex flex-col gap-4 h-[220px]">
                  <div className="flex justify-between items-center bg-[#0d1117] p-3 border border-[#30363d] rounded text-xs font-mono text-[#79c0ff]">Telemetry In [Normalized]</div>
                  <div className="flex justify-center">
                    <svg className="text-[#30363d]" width="24" height="24" fill="none" stroke="currentColor">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M19 14l-7 7m0 0l-7-7m7 7V3"></path>
                    </svg>
                  </div>
                  <div className="bg-[#3fb950]/10 p-3 border border-[#3fb950]/40 rounded text-center text-sm font-bold text-[#3fb950]">ACP-CORE (Reflex Runtime)</div>
                  <div className="flex justify-center">
                    <svg className="text-[#30363d]" width="24" height="24" fill="none" stroke="currentColor">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M19 14l-7 7m0 0l-7-7m7 7V3"></path>
                    </svg>
                  </div>
                  <div className="flex justify-between items-center bg-[#0d1117] p-3 border border-[#30363d] rounded text-xs font-mono text-[#ffa657]">Bounded Safety Report</div>
                </div>
                <p className="text-sm text-[#8b949e] italic">Evaluates telemetry against fixed engineering bounds. No planning. No learning. Pure reflex.</p>
              </div>
              <div className="flex flex-col gap-4">
                <h2 className="text-lg font-semibold text-white border-b border-[#30363d] pb-2">Integration Example</h2>
                <div className="bg-[#161b22] border border-[#30363d] rounded-lg p-4 font-mono text-sm leading-relaxed h-[220px] overflow-hidden text-[#d2a8ff]">
                  <span className="text-[#ff7b72]">from</span> src.core.reflex <span className="text-[#ff7b72]">import</span> ReflexEngine, EngineeringState<br/><br/>
                  <span className="text-[#8b949e]"># Initialize SDK</span><br/>
                  engine = ReflexEngine()<br/><br/>
                  <span className="text-[#8b949e]"># External Supervisor Logic</span><br/>
                  state = EngineeringState(effort=<span className="text-[#79c0ff]">0.8</span>, velocity=<span className="text-[#79c0ff]">1.1</span>, wear=<span className="text-[#79c0ff]">0.4</span>, stability=<span className="text-[#79c0ff]">0.9</span>)<br/>
                  report = engine.evaluate(state)<br/><br/>
                  <span className="text-[#ff7b72]">if</span> report[<span className="text-[#a5d6ff]">'decision'</span>] == <span className="text-[#a5d6ff]">'THROTTLE'</span>:<br/>
                  &nbsp;&nbsp;&nbsp;&nbsp;supervisor.throttle_system()
                </div>
                <button className="bg-[#21262d] border border-[#30363d] text-[#c9d1d9] py-2 rounded-md text-sm font-semibold hover:bg-[#30363d] cursor-pointer transition-colors">View Quick Start Guide</button>
              </div>
            </div>
          </div>
        </div>
        <aside className="w-80 flex flex-col gap-6 shrink-0 overflow-y-auto">
          <div className="flex flex-col gap-4">
            <h3 className="text-sm font-semibold text-white">About</h3>
            <p className="text-sm text-[#8b949e] leading-snug">Deterministic Engineering Reflex Runtime for mission-critical diagnostics. Not an application. An engineering SDK for localized safety logic.</p>
          </div>
          <div className="flex flex-col gap-3">
            <div className="flex items-center gap-2 text-sm text-[#8b949e]">
              <svg className="w-4 h-4" fill="currentColor" viewBox="0 0 16 16">
                <path d="M10.604 1.027a7.25 7.25 0 0 1 0 13.946 1 1 0 0 1-1.208-1.208 5.25 5.25 0 0 0 0-11.53 1 1 0 0 1 1.208-1.208zM13.5 8a5.485 5.485 0 0 1-2.012 4.258 1 1 0 1 1-1.288-1.53 3.485 3.485 0 0 0 0-5.456 1 1 0 1 1 1.288-1.53A5.485 5.485 0 0 1 13.5 8z"></path>
              </svg>
              <span className="hover:text-[#58a6ff] cursor-pointer transition-colors">Engineering SDK</span>
            </div>
            <div className="flex items-center gap-2 text-sm text-[#8b949e]">
              <svg className="w-4 h-4" fill="currentColor" viewBox="0 0 16 16">
                <path d="M11 2a3 3 0 1 1-6 0 3 3 0 0 1 6 0zM1.5 15h13a.5.5 0 0 0 0-1H1.5a.5.5 0 0 0 0 1z"></path>
              </svg>
              <span className="hover:text-[#58a6ff] cursor-pointer transition-colors">MIT License</span>
            </div>
          </div>
          <div className="border-t border-[#30363d] pt-4">
            <h3 className="text-sm font-semibold text-white mb-3">Releases</h3>
            <div className="flex items-center gap-2">
              <span className="bg-[#238636] text-white text-[10px] font-bold px-2 py-0.5 rounded-full">v1.0.0-stable</span>
              <span className="text-xs text-[#8b949e]">Today</span>
            </div>
            <p className="text-xs text-[#8b949e] mt-2">+ Frozen Core Reflex Engine release</p>
          </div>
          <div className="border-t border-[#30363d] pt-4">
            <h3 className="text-sm font-semibold text-white mb-3">Languages</h3>
            <div className="flex h-2 rounded-full overflow-hidden bg-[#30363d] mb-3">
              <div className="bg-[#3572A5]" style={{ width: '100%' }}></div>
            </div>
            <div className="grid grid-cols-2 gap-y-2">
              <div className="flex items-center gap-2 text-xs">
                <span className="w-2 h-2 rounded-full bg-[#3572A5]"></span>
                <span className="text-white font-medium">Python</span>
                <span className="text-[#8b949e]">100%</span>
              </div>
            </div>
          </div>
        </aside>
      </main>
      <footer className="h-12 border-t border-[#30363d] bg-[#0d1117] flex items-center justify-center px-8 text-xs text-[#8b949e] gap-6 shrink-0">
        <span>&copy; 2026 ACP-Core Technical Committee</span>
        <a href="#" className="hover:text-[#58a6ff] transition-colors">Documentation</a>
        <a href="#" className="hover:text-[#58a6ff] transition-colors">Security Policy</a>
        <a href="#" className="hover:text-[#58a6ff] transition-colors">Safety Standards</a>
      </footer>
    </div>
  );
}
