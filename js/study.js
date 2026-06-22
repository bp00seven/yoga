/**
 * Study tools — progress, bookmarks, quizzes, reflections
 */
(function () {
  const LIMBS = [
    { id: 'yama', name: 'Yama', desc: 'Ethical restraints (non-violence, truthfulness, etc.)' },
    { id: 'niyama', name: 'Niyama', desc: 'Personal observances (purity, contentment, etc.)' },
    { id: 'asana', name: 'Asana', desc: 'Physical postures for steady meditation' },
    { id: 'pranayama', name: 'Pranayama', desc: 'Breath regulation' },
    { id: 'pratyahara', name: 'Pratyahara', desc: 'Withdrawal of the senses' },
    { id: 'dharana', name: 'Dharana', desc: 'Concentration on a single point' },
    { id: 'dhyana', name: 'Dhyana', desc: 'Sustained meditation' },
    { id: 'samadhi', name: 'Samadhi', desc: 'Complete absorption' },
  ];

  const MATCHING = [
    { term: 'Vritti', options: ['Mental modification', 'Pure consciousness', 'Breath control', 'Liberation'], answer: 0 },
    { term: 'Chitta', options: ['Mind-stuff', 'Ethical restraint', 'Posture', 'Devotion'], answer: 0 },
    { term: 'Vairagya', options: ['Non-attachment', 'Practice', 'Affliction', 'Inference'], answer: 0 },
    { term: 'Kaivalya', options: ['Liberation', 'Concentration', 'Memory', 'Error'], answer: 0 },
  ];

  const REFLECTIONS = [
    'Where did I notice mental fluctuations (vrittis) today — memory, imagination, or worry?',
    'What am I attached to that creates unnecessary suffering?',
    'Did I practice even five minutes of intentional stillness today?',
    'Which of Patanjali\'s obstacles (disease, doubt, laziness, etc.) showed up for me?',
    'Can I extend friendliness or compassion to someone who challenged me today? (Sutra 1.33)',
    'What would it mean to witness my thoughts rather than become them?',
  ];

  async function init() {
    await renderProgress();
    await renderBookmarks();
    renderLimbsQuiz();
    renderMatchingQuiz();
    renderReflections();
  }

  async function renderProgress() {
    const container = document.getElementById('progress-overview');
    if (!container) return;

    try {
      const data = await YSGApp.loadJSON('data/padas.json');
      container.innerHTML = data.padas
        .map((pada) => {
          const pct = YSGStorage.getProgressPercent(pada.id, pada.sutraCount);
          const read = YSGStorage.getProgress(pada.id).length;
          return `
          <div class="p-4 rounded-xl border border-sage/20 bg-cream dark:bg-sand-dark/50">
            <div class="flex justify-between items-start mb-2">
              <div>
                <p class="font-semibold text-earth dark:text-sand text-sm">${YSGApp.escapeHtml(pada.englishTitle)}</p>
                <p class="text-xs text-muted">Pada ${pada.id}</p>
              </div>
              <span class="text-sm font-medium text-sage">${pct}%</span>
            </div>
            <div class="h-2 bg-sand dark:bg-earth-light/20 rounded-full overflow-hidden mb-2">
              <div class="h-full bg-sage rounded-full progress-bar" style="width: ${pct}%"></div>
            </div>
            <p class="text-xs text-muted">${read} of ${pada.sutraCount} sutras read</p>
            ${pada.available ? `<a href="pada.html?id=${pada.id}" class="text-xs text-sage hover:underline mt-2 inline-block">Continue reading →</a>` : ''}
          </div>`;
        })
        .join('');
    } catch (e) {
      container.innerHTML = '<p class="text-muted">Unable to load progress.</p>';
    }
  }

  async function renderBookmarks() {
    const container = document.getElementById('bookmarks-list');
    if (!container) return;

    const bookmarks = YSGStorage.getBookmarks();
    if (bookmarks.length === 0) {
      container.innerHTML = '<p class="text-muted text-sm">No bookmarks yet. Bookmark sutras while reading to save them here.</p>';
      return;
    }

    try {
      const items = await Promise.all(
        bookmarks.map(async (id) => {
          const [padaId, sutraNum] = id.split('.').map(Number);
          const fileNum = String(padaId).padStart(2, '0');
          try {
            const data = await YSGApp.loadJSON(`data/sutras/pada-${fileNum}.json`);
            const sutra = data.sutras.find((s) => s.number === sutraNum);
            return sutra
              ? { id, padaId, sutraNum, translation: sutra.translation }
              : { id, padaId, sutraNum, translation: '' };
          } catch {
            return { id, padaId, sutraNum, translation: '' };
          }
        })
      );

      container.innerHTML = items
        .map(
          (item) => `
        <a href="pada.html?id=${item.padaId}#sutra-${item.sutraNum}" class="block p-4 rounded-xl border border-sage/20 bg-cream dark:bg-sand-dark/50 hover:border-sage/40 transition-colors">
          <span class="text-sm font-semibold text-sage">Sutra ${item.id}</span>
          <p class="text-sm text-muted mt-1 line-clamp-1">${YSGApp.escapeHtml(item.translation)}</p>
        </a>`
        )
        .join('');
    } catch (e) {
      container.innerHTML = '<p class="text-muted text-sm">Unable to load bookmarks.</p>';
    }
  }

  function renderLimbsQuiz() {
    const container = document.getElementById('limbs-quiz');
    if (!container) return;

    const saved = YSGStorage.getQuizResult('eight-limbs');
    const savedAnswers = saved?.answers || [];

    container.innerHTML = LIMBS.map(
      (limb) => `
      <label class="flex items-start gap-3 p-4 rounded-xl border border-sage/20 bg-cream dark:bg-sand-dark/50 cursor-pointer hover:border-sage/40 transition-colors">
        <input type="checkbox" name="limb" value="${limb.id}" class="mt-1 rounded border-sage/30 text-sage focus:ring-sage" ${savedAnswers.includes(limb.id) ? 'checked' : ''}>
        <div>
          <span class="font-semibold text-earth dark:text-sand">${limb.name}</span>
          <p class="text-sm text-muted">${limb.desc}</p>
        </div>
      </label>`
    ).join('');

    const submitBtn = document.getElementById('limbs-submit');
    const resultEl = document.getElementById('limbs-result');

    if (saved && resultEl) {
      resultEl.classList.remove('hidden');
      resultEl.textContent = `You are practicing ${savedAnswers.length} of 8 limbs. Last saved ${new Date(saved.timestamp).toLocaleDateString()}.`;
    }

    if (submitBtn) {
      submitBtn.addEventListener('click', () => {
        const checked = [...document.querySelectorAll('input[name="limb"]:checked')].map((el) => el.value);
        YSGStorage.saveQuizResult('eight-limbs', checked);
        if (resultEl) {
          resultEl.classList.remove('hidden');
          resultEl.textContent = `Saved! You are practicing ${checked.length} of 8 limbs. Remember: yoga is a whole path — every limb supports the others.`;
        }
      });
    }
  }

  function renderMatchingQuiz() {
    const container = document.getElementById('matching-quiz');
    if (!container) return;

    container.innerHTML = MATCHING.map(
      (q, i) => `
      <div class="p-4 rounded-xl border border-sage/20 bg-cream dark:bg-sand-dark/50">
        <p class="font-semibold text-earth dark:text-sand mb-2">${YSGApp.escapeHtml(q.term)}</p>
        <select id="match-${i}" class="w-full px-3 py-2 rounded-lg border border-sage/20 bg-cream dark:bg-sand-dark text-earth dark:text-sand text-sm outline-none focus:border-sage">
          <option value="">Select definition…</option>
          ${q.options.map((opt, j) => `<option value="${j}">${YSGApp.escapeHtml(opt)}</option>`).join('')}
        </select>
      </div>`
    ).join('');

    const checkBtn = document.getElementById('matching-check');
    const resultEl = document.getElementById('matching-result');

    if (checkBtn) {
      checkBtn.addEventListener('click', () => {
        let correct = 0;
        MATCHING.forEach((q, i) => {
          const select = document.getElementById(`match-${i}`);
          if (select && parseInt(select.value, 10) === q.answer) correct++;
        });
        if (resultEl) {
          resultEl.classList.remove('hidden');
          resultEl.className = `mt-4 text-sm ${correct === MATCHING.length ? 'text-sage' : 'text-muted'}`;
          resultEl.textContent =
            correct === MATCHING.length
              ? 'Perfect! You matched all terms correctly.'
              : `${correct} of ${MATCHING.length} correct. Review the glossary and try again.`;
        }
        YSGStorage.saveQuizResult('concept-matching', { score: correct, total: MATCHING.length });
      });
    }
  }

  function renderReflections() {
    const container = document.getElementById('reflection-prompts');
    if (!container) return;

    const dayOfYear = Math.floor(
      (Date.now() - new Date(new Date().getFullYear(), 0, 0)) / 86400000
    );
    const todayPrompt = REFLECTIONS[dayOfYear % REFLECTIONS.length];

    container.innerHTML = `
      <div class="p-5 rounded-xl border border-gold/30 bg-gold/5">
        <p class="text-xs font-medium uppercase tracking-wide text-gold mb-2">Today's Prompt</p>
        <p class="text-earth dark:text-sand leading-relaxed">${YSGApp.escapeHtml(todayPrompt)}</p>
      </div>
      <details class="rounded-xl border border-sage/20 bg-cream dark:bg-sand-dark/50">
        <summary class="cursor-pointer px-5 py-4 text-sm font-semibold text-earth dark:text-sand list-none">All reflection prompts</summary>
        <ul class="px-5 pb-4 space-y-2">
          ${REFLECTIONS.map((r) => `<li class="text-sm text-muted leading-relaxed">• ${YSGApp.escapeHtml(r)}</li>`).join('')}
        </ul>
      </details>`;
  }

  document.addEventListener('DOMContentLoaded', init);
})();
