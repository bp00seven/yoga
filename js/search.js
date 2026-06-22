/**
 * Global search across sutras, concepts, and glossary
 */
const YSGSearch = (function () {
  let index = null;
  let modal, backdrop, input, resultsEl;
  let debounceTimer;

  async function buildIndex() {
    if (index) return index;
    index = [];

    try {
      const padas = await YSGApp.loadJSON('data/padas.json');
      for (const pada of padas.padas) {
        if (!pada.available) continue;
        try {
          const data = await YSGApp.loadJSON(pada.dataFile.replace('data/', 'data/'));
          for (const sutra of data.sutras) {
            index.push({
              type: 'sutra',
              id: `${pada.id}.${sutra.number}`,
              padaId: pada.id,
              sutraNum: sutra.number,
              title: `Sutra ${pada.id}.${sutra.number}`,
              text: [sutra.sanskrit, sutra.transliteration, sutra.translation, sutra.explanation].join(' '),
              snippet: sutra.translation,
              href: `pada.html?id=${pada.id}#sutra-${sutra.number}`,
            });
          }
        } catch (e) {
          console.warn(`Could not index ${pada.dataFile}`, e);
        }
      }

      const principles = await YSGApp.loadJSON('data/principles.json');
      for (const concept of principles.concepts) {
        index.push({
          type: 'concept',
          id: concept.id,
          title: concept.name,
          text: [concept.name, concept.definition, concept.modernApplication, ...(concept.quotes || [])].join(' '),
          snippet: concept.definition,
          href: `concepts.html#${concept.id}`,
        });
      }

      const glossary = await YSGApp.loadJSON('data/glossary.json');
      for (const term of glossary.terms) {
        index.push({
          type: 'glossary',
          id: term.id,
          title: term.term,
          text: [term.term, term.transliteration, term.definition].join(' '),
          snippet: term.definition,
          href: `glossary.html#${term.id}`,
        });
      }
    } catch (e) {
      console.error('Search index build failed', e);
    }

    return index;
  }

  function search(query) {
    if (!query || query.length < 2) return [];
    const q = query.toLowerCase();
    const words = q.split(/\s+/).filter(Boolean);

    return index
      .map((item) => {
        const haystack = (item.title + ' ' + item.text).toLowerCase();
        const score = words.reduce((s, w) => s + (haystack.includes(w) ? 1 : 0), 0);
        return { ...item, score };
      })
      .filter((item) => item.score > 0)
      .sort((a, b) => b.score - a.score)
      .slice(0, 20);
  }

  function renderResults(items, query) {
    if (!resultsEl) return;
    if (!query || query.length < 2) {
      resultsEl.innerHTML = '<p class="text-sm text-muted p-4 text-center">Type at least 2 characters to search</p>';
      return;
    }
    if (items.length === 0) {
      resultsEl.innerHTML = '<p class="text-sm text-muted p-4 text-center">No results found</p>';
      return;
    }

    const typeLabels = { sutra: 'Sutra', concept: 'Concept', glossary: 'Glossary' };
    resultsEl.innerHTML = items
      .map(
        (item) => `
        <a href="${YSGApp.resolvePath(item.href)}" class="block px-4 py-3 rounded-lg hover:bg-sand/50 dark:hover:bg-earth-light/10 transition-colors search-result-item" role="option">
          <div class="flex items-center gap-2 mb-1">
            <span class="text-xs font-medium uppercase tracking-wide text-sage">${typeLabels[item.type]}</span>
            <span class="text-sm font-semibold text-earth dark:text-sand">${YSGApp.highlightText(YSGApp.escapeHtml(item.title), query)}</span>
          </div>
          <p class="text-sm text-muted line-clamp-2">${YSGApp.highlightText(YSGApp.escapeHtml(item.snippet), query)}</p>
        </a>`
      )
      .join('');
  }

  function openModal() {
    if (!modal) return;
    modal.classList.remove('hidden');
    input.value = '';
    input.focus();
    buildIndex().then(() => renderResults([], ''));
    document.body.style.overflow = 'hidden';
  }

  function closeModal() {
    if (!modal) return;
    modal.classList.add('hidden');
    document.body.style.overflow = '';
  }

  function init() {
    modal = document.getElementById('search-modal');
    backdrop = document.getElementById('search-backdrop');
    input = document.getElementById('search-input');
    resultsEl = document.getElementById('search-results');

    const openBtn = document.getElementById('search-open');
    if (openBtn) openBtn.addEventListener('click', openModal);
    if (backdrop) backdrop.addEventListener('click', closeModal);

    document.addEventListener('keydown', (e) => {
      if ((e.metaKey || e.ctrlKey) && e.key === 'k') {
        e.preventDefault();
        openModal();
      }
      if (e.key === 'Escape' && modal && !modal.classList.contains('hidden')) {
        closeModal();
      }
    });

    if (input) {
      input.addEventListener('input', () => {
        clearTimeout(debounceTimer);
        debounceTimer = setTimeout(async () => {
          await buildIndex();
          renderResults(search(input.value.trim()), input.value.trim());
        }, 200);
      });
    }

    buildIndex();
  }

  return { init, buildIndex, search };
})();
