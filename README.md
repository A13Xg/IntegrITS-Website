# IntegrITS Website

Next-generation website for Integrits Corporation (public brand: IntegrITS).

Live preview: https://a13xg.github.io/IntegrITS-Website/

## Layout

| Path | What it is |
| --- | --- |
| `index.html`, `assets/` | The live site. Plain HTML/CSS/JS, no build step. Published by GitHub Pages from the root of `main`. |
| `concepts/` | Five alternative visual directions (Vite + React + TypeScript) built from one shared content model. Source only, not published. See `concepts/README.md`. |
| `refData/` | Research and content-planning notes. Every factual claim on the site should trace back to these. |
| `.claude/dev-patterns.md` | Working conventions for this repo. |

## Working on the live site

```bash
python3 -m http.server 8000
# open http://localhost:8000
```

Check a desktop (~1440x900) and a mobile (~390x844) viewport, and the browser console, before shipping.

## Checks

CI (`.github/workflows/ci.yml`) runs on every pull request and on `main`:

- **Static site:** `python3 .github/scripts/check_static_links.py index.html` fails if any local `src`/`href`/`data-photo*` reference points at a missing file.
- **Concepts:** `npm ci`, then format check, lint, typecheck, tests and build in `concepts/`.

## Content rules

- Use only facts that appear in `refData/`. Don't invent biographies, quotes, testimonials, clients or certifications. `refData/IntegrITS_WebsitePlan-content.md` lists the known source gaps (for example, no public bio for the CHRO, and no confirmed ISO/CMMI certification).
- Use **IntegrITS** for the public brand and **Integrits Corporation** for the legal entity.
