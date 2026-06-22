/**
 * Glossary page
 */
(function () {
  let terms = [];
  let activeLetter = null;

  async function init() {
    try {
      const data = await YSGApp.loadJSON('data/glossary.json');
      terms = data.terms.sort((a, b) => a.term.localeCompare(b.term));
      renderAlphaNav();
      render(terms);

      const search = document.getElementById('glossary-search');
      if (search) {
        search.addEventListener('input', () => {
          activeLetter = null;
          updateAlphaButtons();
          const q = search.value.toLowerCase();
          const filtered = terms.filter(
            (t) =>
              t.term.toLowerCase().includes(q) ||
              t.transliteration.toLowerCase().includes(q) ||
              t.definition.toLowerCase().includes(q)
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
      document.getElementById('glossary-list').innerHTML = '<p class="text-muted">Unable to load glossary.</p>';
    }
  }

  function renderAlphaNav() {
    const nav = document.getElementById('alpha-nav');
    if (!nav) return;

    const letters = [...new Set(terms.map((t) => t.term[0].toUpperCase()))].sort();
    nav.innerHTML = [
      `<button class="alpha-btn px-3 py-1 rounded-lg text-sm font-medium bg-sage text-white" data-letter="">All</button>`,
      ...letters.map(
        (l) =>
          `<button class="alpha-btn px-3 py-1 rounded-lg text-sm font-medium border border-sage/20 text-muted hover:bg-sage/10 transition-colors" data-letter="${l}">${l}</button>`
      ),
    ].join('');

    nav.querySelectorAll('.alpha-btn').forEach((btn) => {
      btn.addEventListener('click', () => {
        activeLetter = btn.dataset.letter || null;
        updateAlphaButtons();
        const search = document.getElementById('glossary-search');
        if (search) search.value = '';
        const filtered = activeLetter
          ? terms.filter((t) => t.term[0].toUpperCase() === activeLetter)
          : terms;
        render(filtered);
      });
    });
  }

  function updateAlphaButtons() {
    document.querySelectorAll('.alpha-btn').forEach((btn) => {
      const match = (btn.dataset.letter || null) === activeLetter;
      btn.className = match
        ? 'alpha-btn px-3 py-1 rounded-lg text-sm font-medium bg-sage text-white'
        : 'alpha-btn px-3 py-1 rounded-lg text-sm font-medium border border-sage/20 text-muted hover:bg-sage/10 transition-colors';
    });
  }

  function renderSutraLinks(refs) {
    if (!refs?.length) return '';
    return refs
      .map((ref) => {
        const [pada, num] = ref.split('.');
        return `<a href="pada.html?id=${pada}#sutra-${num}" class="text-xs text-sage hover:underline">${ref}</a>`;
      })
      .join(', ');
  }

  function render(list) {
    const container = document.getElementById('glossary-list');
    if (!container) return;

    if (list.length === 0) {
      container.innerHTML = '<p class="text-muted col-span-2 text-center py-8">No terms found.</p>';
      return;
    }

    container.innerHTML = list
      .map(
        (t) => `
      <article id="${t.id}" class="rounded-xl border border-sage/20 bg-cream dark:bg-sand-dark/50 p-5 scroll-mt-24">
        <h2 class="text-lg font-semibold text-earth dark:text-sand">${YSGApp.escapeHtml(t.term)}</h2>
        <p class="font-translit text-sm text-muted italic mb-2">${YSGApp.escapeHtml(t.transliteration)}</p>
        <p class="text-sm text-muted leading-relaxed mb-2">${YSGApp.escapeHtml(t.definition)}</p>
        ${t.relatedSutras?.length ? `<p class="text-xs text-muted">Sutras: ${renderSutraLinks(t.relatedSutras)}</p>` : ''}
      </article>`
      )
      .join('');
  }

  document.addEventListener('DOMContentLoaded', init);
})();
