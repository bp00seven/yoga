/**
 * LocalStorage utilities for reading progress, bookmarks, and last-read position
 */
const YSGStorage = (function () {
  const PREFIX = 'ysg-';
  const KEYS = {
    bookmarks: PREFIX + 'bookmarks',
    progress: PREFIX + 'progress',
    lastRead: PREFIX + 'last-read',
    quizResults: PREFIX + 'quiz-results',
  };

  function read(key, fallback) {
    try {
      const raw = localStorage.getItem(key);
      return raw ? JSON.parse(raw) : fallback;
    } catch {
      return fallback;
    }
  }

  function write(key, value) {
    try {
      localStorage.setItem(key, JSON.stringify(value));
      return true;
    } catch {
      return false;
    }
  }

  // Bookmarks: array of "pada.sutra" strings e.g. "1.2"
  function getBookmarks() {
    return read(KEYS.bookmarks, []);
  }

  function isBookmarked(padaId, sutraNum) {
    const id = `${padaId}.${sutraNum}`;
    return getBookmarks().includes(id);
  }

  function toggleBookmark(padaId, sutraNum) {
    const id = `${padaId}.${sutraNum}`;
    const bookmarks = getBookmarks();
    const idx = bookmarks.indexOf(id);
    if (idx >= 0) {
      bookmarks.splice(idx, 1);
    } else {
      bookmarks.push(id);
    }
    write(KEYS.bookmarks, bookmarks);
    return bookmarks.includes(id);
  }

  // Progress: { "1": [1,2,3], "2": [...] } — read sutra numbers per pada
  function getProgress(padaId) {
    const all = read(KEYS.progress, {});
    return all[String(padaId)] || [];
  }

  function markRead(padaId, sutraNum) {
    const all = read(KEYS.progress, {});
    const key = String(padaId);
    const list = all[key] || [];
    if (!list.includes(sutraNum)) {
      list.push(sutraNum);
      list.sort((a, b) => a - b);
      all[key] = list;
      write(KEYS.progress, all);
    }
    setLastRead(padaId, sutraNum);
    return list;
  }

  function getProgressPercent(padaId, totalSutras) {
    const read = getProgress(padaId).length;
    return totalSutras ? Math.round((read / totalSutras) * 100) : 0;
  }

  // Last read: { padaId, sutraNum, timestamp }
  function getLastRead() {
    return read(KEYS.lastRead, null);
  }

  function setLastRead(padaId, sutraNum) {
    write(KEYS.lastRead, { padaId, sutraNum, timestamp: Date.now() });
  }

  function saveQuizResult(quizId, answers) {
    const all = read(KEYS.quizResults, {});
    all[quizId] = { answers, timestamp: Date.now() };
    write(KEYS.quizResults, all);
  }

  function getQuizResult(quizId) {
    const all = read(KEYS.quizResults, {});
    return all[quizId] || null;
  }

  function clearAll() {
    Object.values(KEYS).forEach((k) => localStorage.removeItem(k));
  }

  return {
    getBookmarks,
    isBookmarked,
    toggleBookmark,
    getProgress,
    markRead,
    getProgressPercent,
    getLastRead,
    setLastRead,
    saveQuizResult,
    getQuizResult,
    clearAll,
  };
})();

if (typeof module !== 'undefined') module.exports = YSGStorage;
