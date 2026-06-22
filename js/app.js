/**
 * Shared app utilities — navigation, data loading, UI helpers
 *
 * @typedef {Object} Sutra
 * @property {number} number - Sutra number within the pada (e.g. 1 for 1.1)
 * @property {string} sanskrit - Original text in Devanagari script
 * @property {string} transliteration - IAST transliteration
 * @property {string} translation - English translation
 * @property {string} explanation - Plain-language explanation
 * @property {string|null|undefined} [audio] - Relative path to chanting audio, or null/omitted if unavailable
 * @property {string} [keyCommentary] - Optional deeper commentary for key sutras
 */

const YSGApp = (function () {
  const NAV_ITEMS = [
    { href: 'index.html', label: 'Home', id: 'home' },
    { href: 'padas.html', label: 'Padas', id: 'padas' },
    { href: 'concepts.html', label: 'Concepts', id: 'concepts' },
    { href: 'glossary.html', label: 'Glossary', id: 'glossary' },
    { href: 'study.html', label: 'Study Tools', id: 'study' },
    { href: 'about.html', label: 'About', id: 'about' },
  ];

  function getBasePath() {
    const path = window.location.pathname;
    const depth = (path.match(/\//g) || []).length - 1;
    if (path.includes('/padas/') || path.endsWith('/padas')) return '../';
    return '';
  }

  function resolvePath(relative) {
    return getBasePath() + relative;
  }

  async function loadJSON(path) {
    const res = await fetch(resolvePath(path));
    if (!res.ok) throw new Error(`Failed to load ${path}`);
    return res.json();
  }

  function renderHeader(activeId) {
    const base = getBasePath();
    const navLinks = NAV_ITEMS.map(
      (item) =>
        `<a href="${base}${item.href}" class="nav-link px-3 py-2 rounded-lg text-sm font-medium transition-colors ${
          item.id === activeId
            ? 'bg-sage/20 text-earth dark:text-sand'
            : 'text-muted hover:text-earth dark:hover:text-sand hover:bg-sand/50 dark:hover:bg-earth-light/10'
        }" ${item.id === activeId ? 'aria-current="page"' : ''}>${item.label}</a>`
    ).join('');

    return `
      <a href="#main-content" class="skip-link">Skip to main content</a>
      <header class="sticky top-0 z-50 backdrop-blur-md bg-cream/90 dark:bg-sand-dark/95 border-b border-sage/20">
        <div class="max-w-5xl mx-auto px-4 sm:px-6">
          <div class="flex items-center justify-between h-16">
            <a href="${base}index.html" class="flex items-center gap-2 group" aria-label="Yoga Sutras Guide — Home">
              <svg class="w-8 h-8 text-sage group-hover:text-sage-dark transition-colors" viewBox="0 0 32 32" fill="none" aria-hidden="true">
                <ellipse cx="16" cy="16" rx="4" ry="10" stroke="currentColor" stroke-width="1.5" transform="rotate(0 16 16)"/>
                <ellipse cx="16" cy="16" rx="4" ry="10" stroke="currentColor" stroke-width="1.5" transform="rotate(45 16 16)"/>
                <ellipse cx="16" cy="16" rx="4" ry="10" stroke="currentColor" stroke-width="1.5" transform="rotate(90 16 16)"/>
                <ellipse cx="16" cy="16" rx="4" ry="10" stroke="currentColor" stroke-width="1.5" transform="rotate(135 16 16)"/>
                <circle cx="16" cy="16" r="2" fill="currentColor"/>
              </svg>
              <span class="font-semibold text-earth dark:text-sand hidden sm:inline">Yoga Sutras Guide</span>
            </a>
            <nav class="hidden md:flex items-center gap-1" aria-label="Main navigation">
              ${navLinks}
            </nav>
            <div class="flex items-center gap-2">
              <button id="search-open" class="p-2 rounded-lg text-muted hover:text-earth dark:hover:text-sand hover:bg-sand/50 dark:hover:bg-earth-light/10 transition-colors" aria-label="Open search">
                <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"/></svg>
              </button>
              <button id="theme-toggle" class="p-2 rounded-lg text-muted hover:text-earth dark:hover:text-sand hover:bg-sand/50 dark:hover:bg-earth-light/10 transition-colors" aria-label="Toggle dark mode">
                <svg class="w-5 h-5 dark:hidden" fill="none" stroke="currentColor" viewBox="0 0 24 24" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20.354 15.354A9 9 0 018.646 3.646 9.003 9.003 0 0012 21a9.003 9.003 0 008.354-5.646z"/></svg>
                <svg class="w-5 h-5 hidden dark:block" fill="none" stroke="currentColor" viewBox="0 0 24 24" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 3v1m0 16v1m9-9h-1M4 12H3m15.364 6.364l-.707-.707M6.343 6.343l-.707-.707m12.728 0l-.707.707M6.343 17.657l-.707.707M16 12a4 4 0 11-8 0 4 4 0 018 0z"/></svg>
                <span id="theme-toggle-label" class="sr-only">Dark mode</span>
              </button>
              <button id="mobile-menu-btn" class="md:hidden p-2 rounded-lg text-muted hover:text-earth dark:hover:text-sand" aria-label="Open menu" aria-expanded="false" aria-controls="mobile-menu">
                <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16"/></svg>
              </button>
            </div>
          </div>
          <nav id="mobile-menu" class="md:hidden mobile-menu-closed transition-all duration-300 pb-4" aria-label="Mobile navigation">
            <div class="flex flex-col gap-1">${navLinks}</div>
          </nav>
        </div>
      </header>`;
  }

  function renderFooter() {
    const base = getBasePath();
    return `
      <footer class="border-t border-sage/20 bg-sand/30 dark:bg-earth-light/5 mt-auto">
        <div class="max-w-5xl mx-auto px-4 sm:px-6 py-10">
          <div class="grid sm:grid-cols-3 gap-8">
            <div>
              <p class="font-semibold text-earth dark:text-sand mb-2">Yoga Sutras Guide</p>
              <p class="text-sm text-muted">A practical companion for studying Patanjali's foundational text on yoga philosophy and meditation.</p>
            </div>
            <div>
              <p class="font-semibold text-earth dark:text-sand mb-2">Explore</p>
              <ul class="text-sm text-muted space-y-1">
                <li><a href="${base}padas.html" class="hover:text-sage transition-colors">Four Padas</a></li>
                <li><a href="${base}concepts.html" class="hover:text-sage transition-colors">Core Concepts</a></li>
                <li><a href="${base}glossary.html" class="hover:text-sage transition-colors">Glossary</a></li>
                <li><a href="${base}study.html" class="hover:text-sage transition-colors">Study Tools</a></li>
              </ul>
            </div>
            <div>
              <p class="font-semibold text-earth dark:text-sand mb-2">Resources</p>
              <ul class="text-sm text-muted space-y-1">
                <li><a href="${base}about.html" class="hover:text-sage transition-colors">About & Sources</a></li>
              </ul>
            </div>
          </div>
          <p class="text-xs text-muted mt-8 text-center">Translations adapted from public-domain sources. See About page for credits.</p>
        </div>
      </footer>`;
  }

  function renderSearchModal() {
    return `
      <div id="search-modal" class="fixed inset-0 z-[100] hidden" role="dialog" aria-modal="true" aria-label="Search sutras">
        <div id="search-backdrop" class="absolute inset-0 bg-earth/40 dark:bg-black/60 backdrop-blur-sm"></div>
        <div class="relative max-w-xl mx-auto mt-20 px-4">
          <div class="bg-cream dark:bg-sand-dark rounded-2xl shadow-2xl border border-sage/20 overflow-hidden">
            <div class="flex items-center gap-3 px-4 py-3 border-b border-sage/20">
              <svg class="w-5 h-5 text-muted flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"/></svg>
              <input id="search-input" type="search" placeholder="Search sutras, concepts, glossary…" class="flex-1 bg-transparent outline-none text-earth dark:text-sand placeholder:text-muted" autocomplete="off" aria-label="Search">
              <kbd class="hidden sm:inline text-xs text-muted bg-sand dark:bg-earth-light/20 px-2 py-0.5 rounded">Esc</kbd>
            </div>
            <div id="search-results" class="max-h-96 overflow-y-auto p-2" role="listbox"></div>
          </div>
        </div>
      </div>`;
  }

  function initLayout(activeId) {
    const headerEl = document.getElementById('site-header');
    const footerEl = document.getElementById('site-footer');
    const modalEl = document.getElementById('search-modal-container');

    if (headerEl) headerEl.innerHTML = renderHeader(activeId);
    if (footerEl) footerEl.innerHTML = renderFooter();
    if (modalEl) modalEl.innerHTML = renderSearchModal();

    initMobileMenu();
    if (window.YSGSearch) window.YSGSearch.init();
  }

  function initMobileMenu() {
    const btn = document.getElementById('mobile-menu-btn');
    const menu = document.getElementById('mobile-menu');
    if (!btn || !menu) return;

    btn.addEventListener('click', () => {
      const open = menu.classList.contains('mobile-menu-open');
      menu.classList.toggle('mobile-menu-open', !open);
      menu.classList.toggle('mobile-menu-closed', open);
      btn.setAttribute('aria-expanded', String(!open));
    });
  }

  function formatSutraId(padaId, sutraNum) {
    return `${padaId}.${sutraNum}`;
  }

  function highlightText(text, query) {
    if (!query || !text) return text;
    const escaped = query.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
    const re = new RegExp(`(${escaped})`, 'gi');
    return text.replace(re, '<mark class="search-highlight">$1</mark>');
  }

  function escapeHtml(str) {
    const div = document.createElement('div');
    div.textContent = str;
    return div.innerHTML;
  }

  /**
   * Render structured sutra explanation (supports **Section:** markdown labels).
   * @param {string} text
   * @returns {string}
   */
  function formatExplanation(text) {
    if (!text) return '';
    const escaped = escapeHtml(text);
    const withLabels = escaped.replace(/\*\*(Literal Meaning|Deeper Intent|Practical Application|Contemplative Insight):\*\*/g, '<strong class="text-earth dark:text-sand">$1:</strong>');
    const paragraphs = withLabels.split(/\n\n+/).filter(Boolean);
    return paragraphs.map((p) => `<p class="mb-3 last:mb-0">${p}</p>`).join('');
  }

  /**
   * Render audio player when a sutra has an audio path; otherwise render nothing.
   * @param {Sutra} sutra
   * @returns {string}
   */
  function renderSutraAudio(sutra) {
    const audioPath = sutra?.audio;
    const hasAudio = typeof audioPath === 'string' && audioPath.trim().length > 0;

    if (!hasAudio) return '';

    const src = resolvePath(audioPath.trim());
    return `
        <div class="sutra-audio mt-4 rounded-xl border border-sage/20 bg-sage/5 px-4 py-3">
          <div class="flex items-center gap-2 mb-2">
            <svg class="w-4 h-4 text-sage flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24" aria-hidden="true">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15.536 8.464a5 5 0 010 7.072M12 6v12m0 0l-3-3m3 3l3-3M5.586 15H4a1 1 0 01-1-1v-4a1 1 0 011-1h1.586l4.707-4.707C10.923 3.663 12 4.109 12 5v14c0 .891-1.077 1.337-1.707.707L5.586 15z"/>
            </svg>
            <span class="text-xs font-semibold uppercase tracking-wide text-sage">Audio Chanting</span>
          </div>
          <audio controls preload="none" class="sutra-audio-player w-full" aria-label="Sanskrit chanting for this sutra">
            <source src="${escapeHtml(src)}" type="audio/mpeg">
            <source src="${escapeHtml(src)}" type="audio/ogg">
            Your browser does not support audio playback.
          </audio>
        </div>`;
  }

  return {
    NAV_ITEMS,
    getBasePath,
    resolvePath,
    loadJSON,
    initLayout,
    formatSutraId,
    highlightText,
    escapeHtml,
    formatExplanation,
    renderSutraAudio,
  };
})();
