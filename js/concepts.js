/**
 * Core concepts page
 */
(function () {
  let concepts = [];

  async function init() {
    try {
      const data = await YSGApp.loadJSON('data/principles.json');
      concepts = data.concepts;
      render(concepts);

      const search = document.getElementById('concept-search');
      if (search) {
        search.addEventListener('input', () => {
          const q = search.value.toLowerCase();
          const filtered = concepts.filter(
            (c) =>
              c.name.toLowerCase().includes(q) ||
              c.definition.toLowerCase().includes(q) ||
              c.modernApplication.toLowerCase().includes(q)
          );
          render(filtered);
        });
      }

      if (window.location.hash) {
        setTimeout(() => {
          const el = document.querySelector(window.location.hash);
          if (el) el.scrollIntoView({ behavior: 'smooth' });
        }, 200);
      }
    } catch (e) {
      document.getElementById('concepts-list').innerHTML = '<p class="text-muted">Unable to load concepts.</p>';
    }
  }

  function renderSutraLink(ref) {
    const [pada, num] = ref.split('.');
    return `<a href="pada.html?id=${pada}#sutra-${num}" class="inline-flex items-center px-2 py-0.5 rounded text-xs font-medium bg-sage/15 text-sage hover:bg-sage/25 transition-colors">${ref}</a>`;
  }

  function render(list) {
    const container = document.getElementById('concepts-list');
    if (!container) return;

    container.innerHTML = list
      .map(
        (c) => `
      <article id="${c.id}" class="rounded-2xl border border-sage/20 bg-cream dark:bg-sand-dark/50 p-6 sm:p-8 scroll-mt-24">
        <h2 class="text-2xl font-semibold text-earth dark:text-sand mb-1">${YSGApp.escapeHtml(c.name)}</h2>
        <p class="font-translit text-muted italic mb-4">${YSGApp.escapeHtml(c.transliteration)}</p>
        <p class="text-muted leading-relaxed mb-4">${YSGApp.escapeHtml(c.definition)}</p>

        <div class="mb-4">
          <p class="text-sm font-semibold text-earth dark:text-sand mb-2">Related Sutras</p>
          <div class="flex flex-wrap gap-2">${c.sutraRefs.map(renderSutraLink).join('')}</div>
        </div>

        <div class="mb-4 p-4 rounded-xl bg-sage/5 border border-sage/10">
          <p class="text-sm font-semibold text-earth dark:text-sand mb-2">Modern Application</p>
          <p class="text-sm text-muted leading-relaxed">${YSGApp.escapeHtml(c.modernApplication)}</p>
        </div>

        ${c.quotes?.length ? `
        <div>
          <p class="text-sm font-semibold text-earth dark:text-sand mb-2">From the Text</p>
          ${c.quotes.map((q) => `<blockquote class="text-sm text-muted italic border-l-2 border-gold/40 pl-3 mb-2">${YSGApp.escapeHtml(q)}</blockquote>`).join('')}
        </div>` : ''}
      </article>`
      )
      .join('');
  }

  document.addEventListener('DOMContentLoaded', init);
})();
