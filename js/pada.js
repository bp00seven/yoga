/**
 * Individual Pada sutra list and detail view
 */
(function () {
  let padaMeta = null;
  let padaData = null;
  let padaId = null;

  function getPadaId() {
    const params = new URLSearchParams(window.location.search);
    return parseInt(params.get('id') || '1', 10);
  }

  async function init() {
    padaId = getPadaId();
    if (padaId < 1 || padaId > 4) {
      window.location.href = 'padas.html';
      return;
    }

    try {
      const padasJson = await YSGApp.loadJSON('data/padas.json');
      padaMeta = padasJson.padas.find((p) => p.id === padaId);
      if (!padaMeta) throw new Error('Pada not found');

      document.title = `${padaMeta.englishTitle} — Yoga Sutras Guide`;

      const breadcrumb = document.getElementById('breadcrumb-current');
      if (breadcrumb) breadcrumb.textContent = padaMeta.englishTitle;

      renderHeader();

      if (!padaMeta.available) {
        renderComingSoon();
        return;
      }

      const fileNum = String(padaId).padStart(2, '0');
      padaData = await YSGApp.loadJSON(`data/sutras/pada-${fileNum}.json`);
      renderProgress();
      renderSutras();
      bindFilters();
      scrollToHash();
    } catch (e) {
      document.getElementById('sutras-list').innerHTML =
        '<p class="text-muted">Unable to load this chapter. <a href="padas.html" class="text-sage hover:underline">Return to Padas</a></p>';
    }
  }

  function renderHeader() {
    const header = document.getElementById('pada-header');
    if (!header || !padaMeta) return;

    header.innerHTML = `
      <p class="text-xs font-medium uppercase tracking-wide text-sage mb-2">Pada ${padaMeta.id}</p>
      <h1 class="text-3xl sm:text-4xl font-semibold text-earth dark:text-sand mb-2">${YSGApp.escapeHtml(padaMeta.englishTitle)}</h1>
      <p class="font-sanskrit text-xl text-muted mb-1">${YSGApp.escapeHtml(padaMeta.sanskritTitle)}</p>
      <p class="font-translit text-muted italic mb-4">${YSGApp.escapeHtml(padaMeta.transliterationTitle)}</p>
      <p class="text-muted leading-relaxed max-w-2xl">${YSGApp.escapeHtml(padaMeta.summary)}</p>`;
  }

  function renderComingSoon() {
    const list = document.getElementById('sutras-list');
    const controls = document.getElementById('pada-controls');
    if (controls) controls.classList.add('hidden');
    if (list) {
      list.innerHTML = `
        <div class="text-center py-16 px-6 rounded-2xl border border-sage/20 bg-sand/30 dark:bg-earth-light/5">
          <p class="text-lg text-muted mb-4">This chapter is coming soon.</p>
          <a href="pada.html?id=1" class="inline-flex items-center gap-2 text-sage hover:text-sage-dark font-medium">
            Explore Samadhi Pada (Chapter 1)
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 8l4 4m0 0l-4 4m4-4H3"/></svg>
          </a>
        </div>`;
    }
  }

  function renderProgress() {
    const container = document.getElementById('progress-bar-container');
    const fill = document.getElementById('progress-fill');
    const text = document.getElementById('progress-text');
    if (!container || !padaData) return;

    const pct = YSGStorage.getProgressPercent(padaId, padaData.sutras.length);
    container.classList.remove('hidden');
    fill.style.width = `${pct}%`;
    text.textContent = `${pct}% (${YSGStorage.getProgress(padaId).length}/${padaData.sutras.length})`;
  }

  function renderSutraCard(sutra) {
    const id = YSGApp.formatSutraId(padaId, sutra.number);
    const isKey = padaData.keySutras.includes(sutra.number);
    const isRead = YSGStorage.getProgress(padaId).includes(sutra.number);
    const isBookmarked = YSGStorage.isBookmarked(padaId, sutra.number);

    return `
      <article id="sutra-${sutra.number}" class="sutra-card rounded-xl border border-sage/20 bg-cream dark:bg-sand-dark/50 overflow-hidden ${isKey ? 'key-sutra' : ''} ${isRead ? 'ring-1 ring-sage/20' : ''}" data-sutra-num="${sutra.number}">
        <div class="p-5 sm:p-6">
          <div class="flex items-start justify-between gap-4 mb-4">
            <div class="flex items-center gap-2 flex-wrap">
              <span class="inline-flex items-center justify-center w-10 h-10 rounded-full bg-sage/20 text-sage font-semibold text-sm">${id}</span>
              ${isKey ? '<span class="text-xs font-medium uppercase tracking-wide text-gold px-2 py-0.5 rounded bg-gold/10">Key Sutra</span>' : ''}
              ${isRead ? '<span class="text-xs text-sage">Read</span>' : ''}
            </div>
            <button class="bookmark-btn p-2 rounded-lg hover:bg-sand/50 dark:hover:bg-earth-light/10 transition-colors ${isBookmarked ? 'bookmark-active' : ''}" data-pada="${padaId}" data-sutra="${sutra.number}" aria-label="${isBookmarked ? 'Remove bookmark' : 'Bookmark sutra'}">
              <svg class="w-5 h-5" fill="${isBookmarked ? 'currentColor' : 'none'}" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 5a2 2 0 012-2h10a2 2 0 012 2v16l-7-3.5L5 21V5z"/></svg>
            </button>
          </div>

          <p class="font-sanskrit text-lg sm:text-xl text-earth dark:text-sand mb-2 leading-relaxed">${YSGApp.escapeHtml(sutra.sanskrit)}</p>
          <p class="font-translit text-muted mb-3">${YSGApp.escapeHtml(sutra.transliteration)}</p>
          ${YSGApp.renderSutraAudio(sutra)}
          <blockquote class="text-earth dark:text-sand font-medium mb-3 leading-relaxed border-l-2 border-gold/50 pl-4">"${YSGApp.escapeHtml(sutra.translation)}"</blockquote>
          <div class="sutra-explanation text-muted text-sm leading-relaxed mb-4">${YSGApp.formatExplanation(sutra.explanation)}</div>

          ${sutra.keyCommentary ? `
          <details class="group mt-4 rounded-lg bg-gold/5 border border-gold/20">
            <summary class="cursor-pointer px-4 py-3 text-sm font-semibold text-gold flex items-center gap-2 list-none">
              <svg class="w-4 h-4 transition-transform group-open:rotate-90" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/></svg>
              Deeper Commentary
            </summary>
            <div class="px-4 pb-4 text-sm text-muted leading-relaxed">${YSGApp.escapeHtml(sutra.keyCommentary)}</div>
          </details>` : ''}

          <button class="mark-read-btn mt-4 text-xs text-sage hover:text-sage-dark font-medium transition-colors" data-pada="${padaId}" data-sutra="${sutra.number}">
            ${isRead ? '✓ Marked as read' : 'Mark as read'}
          </button>
        </div>
      </article>`;
  }

  function renderSutras(filter = '') {
    const list = document.getElementById('sutras-list');
    if (!list || !padaData) return;

    const keyOnly = document.getElementById('key-only-filter')?.checked;
    const bookmarksOnly = document.getElementById('bookmarks-only-filter')?.checked;
    const q = filter.toLowerCase();

    let sutras = padaData.sutras;

    if (keyOnly) sutras = sutras.filter((s) => padaData.keySutras.includes(s.number));
    if (bookmarksOnly) sutras = sutras.filter((s) => YSGStorage.isBookmarked(padaId, s.number));
    if (q) {
      sutras = sutras.filter(
        (s) =>
          s.sanskrit.includes(filter) ||
          s.transliteration.toLowerCase().includes(q) ||
          s.translation.toLowerCase().includes(q) ||
          s.explanation.toLowerCase().includes(q) ||
          String(s.number).includes(q)
      );
    }

    if (sutras.length === 0) {
      list.innerHTML = '<p class="text-muted text-center py-8">No sutras match your filters.</p>';
      return;
    }

    list.innerHTML = sutras.map(renderSutraCard).join('');
    bindSutraActions();
  }

  function bindSutraActions() {
    document.querySelectorAll('.bookmark-btn').forEach((btn) => {
      btn.addEventListener('click', () => {
        const p = parseInt(btn.dataset.pada, 10);
        const s = parseInt(btn.dataset.sutra, 10);
        const active = YSGStorage.toggleBookmark(p, s);
        btn.classList.toggle('bookmark-active', active);
        btn.querySelector('svg').setAttribute('fill', active ? 'currentColor' : 'none');
        btn.setAttribute('aria-label', active ? 'Remove bookmark' : 'Bookmark sutra');
      });
    });

    document.querySelectorAll('.mark-read-btn').forEach((btn) => {
      btn.addEventListener('click', () => {
        const p = parseInt(btn.dataset.pada, 10);
        const s = parseInt(btn.dataset.sutra, 10);
        YSGStorage.markRead(p, s);
        btn.textContent = '✓ Marked as read';
        renderProgress();
        const card = btn.closest('article');
        if (card) card.classList.add('ring-1', 'ring-sage/20');
      });
    });
  }

  function bindFilters() {
    const filterInput = document.getElementById('sutra-filter');
    const keyFilter = document.getElementById('key-only-filter');
    const bookmarksFilter = document.getElementById('bookmarks-only-filter');

    const apply = () => renderSutras(filterInput?.value || '');
    if (filterInput) filterInput.addEventListener('input', apply);
    if (keyFilter) keyFilter.addEventListener('change', apply);
    if (bookmarksFilter) bookmarksFilter.addEventListener('change', apply);
  }

  function scrollToHash() {
    const hash = window.location.hash;
    if (!hash) return;
    setTimeout(() => {
      const el = document.querySelector(hash);
      if (el) {
        el.scrollIntoView({ behavior: 'smooth', block: 'start' });
        el.classList.add('ring-2', 'ring-gold/50');
        setTimeout(() => el.classList.remove('ring-2', 'ring-gold/50'), 2000);

        const num = parseInt(hash.replace('#sutra-', ''), 10);
        if (num) YSGStorage.markRead(padaId, num);
      }
    }, 300);
  }

  document.addEventListener('DOMContentLoaded', init);
})();
