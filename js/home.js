/**
 * Home page — Sutra of the Day and Padas overview
 */
(function () {
  async function init() {
    await renderSutraOfDay();
    await renderPadasOverview();
    renderContinueReading();
  }

  async function renderSutraOfDay() {
    const container = document.getElementById('sotd-content');
    if (!container) return;

    try {
      const padaData = await YSGApp.loadJSON('data/sutras/pada-01.json');
      const sutras = padaData.sutras;
      if (!sutras.length) return;

      // Rotate by day of year for consistent daily sutra
      const dayOfYear = Math.floor(
        (Date.now() - new Date(new Date().getFullYear(), 0, 0)) / 86400000
      );
      const sutra = sutras[dayOfYear % sutras.length];
      const id = YSGApp.formatSutraId(1, sutra.number);

      container.classList.remove('animate-pulse');
      container.innerHTML = `
        <p class="text-sm font-medium text-gold mb-2">Sutra ${id}</p>
        <p class="font-sanskrit text-xl text-earth dark:text-sand mb-3">${YSGApp.escapeHtml(sutra.sanskrit)}</p>
        <p class="font-translit text-muted mb-4">${YSGApp.escapeHtml(sutra.transliteration)}</p>
        <blockquote class="text-lg text-earth dark:text-sand font-medium mb-4 leading-relaxed">"${YSGApp.escapeHtml(sutra.translation)}"</blockquote>
        <div class="text-muted text-sm leading-relaxed mb-4 line-clamp-4">${YSGApp.formatExplanation(sutra.explanation)}</div>
        <a href="pada.html?id=1#sutra-${sutra.number}" class="inline-flex items-center gap-1 text-sm text-sage hover:text-sage-dark font-medium transition-colors">
          Read full sutra
          <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/></svg>
        </a>`;
    } catch (e) {
      container.innerHTML = '<p class="text-muted">Unable to load sutra of the day.</p>';
    }
  }

  async function renderPadasOverview() {
    const container = document.getElementById('padas-overview');
    if (!container) return;

    try {
      const data = await YSGApp.loadJSON('data/padas.json');
      container.innerHTML = data.padas
        .map(
          (pada) => `
        <a href="${pada.available ? `pada.html?id=${pada.id}` : 'padas.html'}" class="sutra-card block p-5 rounded-xl border border-sage/20 bg-cream dark:bg-sand-dark/60 hover:border-sage/40 transition-all ${!pada.available ? 'opacity-75' : ''}">
          <div class="flex items-start justify-between mb-2">
            <span class="text-xs font-medium uppercase tracking-wide text-sage">Pada ${pada.id}</span>
            <span class="text-xs text-muted">${pada.sutraCount} sutras</span>
          </div>
          <h3 class="font-semibold text-earth dark:text-sand mb-1">${YSGApp.escapeHtml(pada.englishTitle)}</h3>
          <p class="font-sanskrit text-sm text-muted mb-2">${YSGApp.escapeHtml(pada.sanskritTitle)}</p>
          <p class="text-sm text-muted line-clamp-2">${YSGApp.escapeHtml(pada.summary)}</p>
          ${pada.available ? '' : '<span class="inline-block mt-2 text-xs text-gold font-medium">Coming soon</span>'}
        </a>`
        )
        .join('');
    } catch (e) {
      container.innerHTML = '<p class="text-muted">Unable to load padas.</p>';
    }
  }

  function renderContinueReading() {
    const lastRead = YSGStorage.getLastRead();
    if (!lastRead) return;

    const section = document.getElementById('continue-reading');
    const link = document.getElementById('continue-link');
    if (!section || !link) return;

    section.classList.remove('hidden');
    link.href = `pada.html?id=${lastRead.padaId}#sutra-${lastRead.sutraNum}`;
    link.textContent = `Resume at Sutra ${lastRead.padaId}.${lastRead.sutraNum}`;
  }

  document.addEventListener('DOMContentLoaded', init);
})();
