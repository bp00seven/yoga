/**
 * Padas navigator page
 */
(function () {
  async function init() {
    const container = document.getElementById('padas-list');
    if (!container) return;

    try {
      const data = await YSGApp.loadJSON('data/padas.json');
      container.innerHTML = data.padas
        .map((pada) => {
          const progress = YSGStorage.getProgressPercent(pada.id, pada.sutraCount);
          const themes = pada.themes
            .map((t) => `<li class="text-sm text-muted flex items-start gap-2"><span class="text-sage mt-1">•</span>${YSGApp.escapeHtml(t)}</li>`)
            .join('');

          return `
          <article class="rounded-2xl border border-sage/20 bg-cream dark:bg-sand-dark/50 overflow-hidden">
            <div class="p-6 sm:p-8">
              <div class="flex flex-wrap items-start justify-between gap-4 mb-4">
                <div>
                  <p class="text-xs font-medium uppercase tracking-wide text-sage mb-1">Pada ${pada.id}</p>
                  <h2 class="text-2xl font-semibold text-earth dark:text-sand">${YSGApp.escapeHtml(pada.englishTitle)}</h2>
                  <p class="font-sanskrit text-lg text-muted mt-1">${YSGApp.escapeHtml(pada.sanskritTitle)}</p>
                  <p class="font-translit text-sm text-muted italic">${YSGApp.escapeHtml(pada.transliterationTitle)}</p>
                </div>
                <div class="text-right">
                  <span class="inline-block px-3 py-1 rounded-full text-xs font-medium bg-sage/20 text-sage">${pada.sutraCount} sutras</span>
                </div>
              </div>

              <p class="text-muted leading-relaxed mb-6">${YSGApp.escapeHtml(pada.summary)}</p>

              <div class="mb-6">
                <p class="text-sm font-semibold text-earth dark:text-sand mb-2">Main Themes</p>
                <ul class="space-y-1">${themes}</ul>
              </div>

              ${pada.available ? `
              <div class="mb-6">
                <div class="flex justify-between text-xs text-muted mb-1">
                  <span>Reading progress</span>
                  <span>${progress}%</span>
                </div>
                <div class="h-2 bg-sand dark:bg-earth-light/20 rounded-full overflow-hidden">
                  <div class="progress-bar h-full bg-sage rounded-full" style="width: ${progress}%"></div>
                </div>
              </div>` : ''}

              <div class="flex flex-wrap gap-3">
                ${pada.available
                  ? `<a href="pada.html?id=${pada.id}" class="inline-flex items-center gap-2 px-5 py-2.5 bg-sage text-white rounded-xl font-medium hover:bg-sage-dark transition-colors">
                      Read Sutras
                      <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 8l4 4m0 0l-4 4m4-4H3"/></svg>
                    </a>`
                  : `<span class="inline-flex items-center px-5 py-2.5 border border-gold/30 text-gold rounded-xl font-medium">Coming soon</span>`
                }
              </div>
            </div>
          </article>`;
        })
        .join('');
    } catch (e) {
      container.innerHTML = '<p class="text-muted">Unable to load padas.</p>';
    }
  }

  document.addEventListener('DOMContentLoaded', init);
})();
