# Yoga Sutras Guide

A calm, minimalist static website — a practical reference companion for studying the Yoga Sutras of Patanjali.

## Features

- **Four Padas (Chapters)** — All **195 sutras** across four chapters, fully populated
  - **Chapter 1** (Samadhi Pada) — 51 sutras, translation adapted from Charles Johnston (public domain)
  - **Chapters 2–4** — 144 sutras, English translation by **Swami Satchidananda**
- **Key Sutras** — 4–6 highlighted sutras per chapter with deeper commentary
- **Core Concepts** — Searchable guide to major ideas (Chitta, Vritti, Samadhi, Ashtanga Yoga, etc.)
- **Glossary** — Sanskrit terms with definitions and sutra cross-references
- **Study Tools** — Reading progress, bookmarks, reflection prompts, and simple quizzes
- **Global Search** — Search across sutras, concepts, and glossary (⌘K / Ctrl+K)
- **Dark Mode** — System-aware with manual toggle
- **Fully Static** — HTML, Tailwind CSS (CDN), vanilla JavaScript; no build step required

## Project Structure

```
├── index.html          # Home page
├── padas.html          # Pada navigator
├── pada.html           # Sutra list (?id=1)
├── concepts.html       # Core principles
├── glossary.html       # Sanskrit glossary
├── study.html          # Study tools
├── about.html          # About & sources
├── css/
│   └── styles.css      # Custom styles
├── js/
│   ├── theme.js        # Dark mode
│   ├── storage.js      # localStorage utilities
│   ├── app.js          # Shared layout & helpers
│   ├── search.js       # Global search
│   └── *.js            # Page-specific scripts
└── data/
    ├── padas.json      # Chapter metadata
    ├── principles.json # Core concepts
    ├── glossary.json   # Glossary terms
    └── sutras/
        ├── pada-01.json  # Chapter 1 — 51 sutras (Charles Johnston)
        ├── pada-02.json  # Chapter 2 — 55 sutras (Swami Satchidananda)
        ├── pada-03.json  # Chapter 3 — 55 sutras (Swami Satchidananda)
        └── pada-04.json  # Chapter 4 — 34 sutras (Swami Satchidananda)
```

## Chapter Status

| Chapter | Padas | Sutras | Translation | Status |
|---------|-------|--------|-------------|--------|
| 1 — Samadhi Pada | Contemplation | 51 | Charles Johnston (public domain) | Complete |
| 2 — Sadhana Pada | Practice | 55 | Swami Satchidananda | Complete |
| 3 — Vibhuti Pada | Powers | 55 | Swami Satchidananda | Complete |
| 4 — Kaivalya Pada | Liberation | 34 | Swami Satchidananda | Complete |

**Total: 195 sutras** — the complete Yoga Sutras of Patanjali.

## Local Development

Because the site loads JSON via `fetch()`, you need a local server (browsers block file:// requests):

```bash
# Python 3
python3 -m http.server 8080

# Or with Node.js (npx)
npx serve .

# Then open http://localhost:8080
```

## Updating Content

All content lives in JSON files under `data/`. Edit these files to update the site — no HTML changes needed for most content updates.

### Adding or editing a sutra

Edit `data/sutras/pada-01.json` (or the relevant chapter file):

```json
{
  "number": 1,
  "sanskrit": "अथ योगानुशासनम्",
  "transliteration": "atha yogānuśāsanam",
  "translation": "Now, an exposition of the teachings of Yoga.",
  "explanation": "Plain-language explanation here.",
  "audio": null,
  "keyCommentary": "Optional deeper commentary for key sutras only."
}
```

See `data/sutras/schema.json` for the full chapter/sutra JSON schema.

- Add sutra numbers to `"keySutras": [1, 2, ...]` for key sutra highlighting
- Include `"keyCommentary"` only on key sutras
- Set `"audio"` to a relative file path when chanting is available, or `null` for the “coming soon” placeholder

### Adding a new chapter

1. Create `data/sutras/pada-02.json` following the pada-01 structure
2. Set `"available": true` in `data/padas.json` for that chapter
3. Add all sutras to the new JSON file

### Adding concepts or glossary terms

Edit `data/principles.json` or `data/glossary.json`. Each entry supports sutra cross-references as `"1.2"` format strings.

### Adding audio chanting

Each sutra supports an optional `"audio"` field (see schema). When set to `null` or omitted, the site shows an “Audio chanting — coming soon” placeholder.

1. Place audio files in an `audio/` folder (e.g., `audio/pada-01/sutra-01.mp3`)
2. Set the path on the sutra object in JSON:
   ```json
   "audio": "audio/pada-01/sutra-01.mp3"
   ```
3. The sutra card renderer (`YSGApp.renderSutraAudio` in `js/app.js`) automatically shows an `<audio>` player when a path is present

## Deployment

Deploy the entire folder to any static host:

| Platform | Steps |
|----------|-------|
| **GitHub Pages** | Push to a repo, enable Pages, set source to root or `/docs` |
| **Netlify** | Drag-and-drop the folder or connect your repo |
| **Vercel** | Import repo, no build command needed |
| **Any web host** | Upload all files via FTP/SFTP |

No build step is required. Ensure your host serves `index.html` as the default document.

## Translation Notes

Translations are adapted from public-domain sources (primarily Charles Johnston) with plain-language explanations written for modern readers. See the About page for full credits.

To switch translation sources, update the `translation` and `explanation` fields in the sutra JSON files consistently across a chapter.

## Browser Support

Works in all modern browsers. Requires JavaScript and localStorage for study tools (progress, bookmarks). The site remains readable without JavaScript for basic navigation, but dynamic content loading requires JS.

## License

Content translations from public-domain sources. Site code and original explanatory text are provided for personal and educational use.
