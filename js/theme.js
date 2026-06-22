/**
 * Theme management — system-aware dark mode with manual override
 */
(function () {
  const STORAGE_KEY = 'ysg-theme';
  const toggleBtn = () => document.getElementById('theme-toggle');
  const toggleLabel = () => document.getElementById('theme-toggle-label');

  function getSystemPreference() {
    return window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
  }

  function getStoredTheme() {
    return localStorage.getItem(STORAGE_KEY);
  }

  function applyTheme(theme) {
    const root = document.documentElement;
    if (theme === 'dark') {
      root.classList.add('dark');
    } else {
      root.classList.remove('dark');
    }
    updateToggleLabel(theme);
  }

  function updateToggleLabel(theme) {
    const label = toggleLabel();
    const btn = toggleBtn();
    if (!label || !btn) return;
    const isDark = theme === 'dark';
    label.textContent = isDark ? 'Light mode' : 'Dark mode';
    btn.setAttribute('aria-label', isDark ? 'Switch to light mode' : 'Switch to dark mode');
  }

  function resolveTheme() {
    return getStoredTheme() || getSystemPreference();
  }

  function initTheme() {
    applyTheme(resolveTheme());

    window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', (e) => {
      if (!getStoredTheme()) {
        applyTheme(e.matches ? 'dark' : 'light');
      }
    });
  }

  function toggleTheme() {
    const current = document.documentElement.classList.contains('dark') ? 'dark' : 'light';
    const next = current === 'dark' ? 'light' : 'dark';
    localStorage.setItem(STORAGE_KEY, next);
    applyTheme(next);
  }

  // Apply before paint to avoid flash
  initTheme();

  document.addEventListener('DOMContentLoaded', () => {
    const btn = toggleBtn();
    if (btn) btn.addEventListener('click', toggleTheme);
  });

  window.YSGTheme = { toggleTheme, resolveTheme };
})();
