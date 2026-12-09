# IntegrITS Website Design Exploration

A Vite + React + TypeScript showcase of five alternative visual directions for the IntegrITS website, built from one shared typed content model (`src/content/integritsContent.ts`). The live site is the static `index.html` at the repository root; this sub-project is a design reference and is not published.

## Concepts

1. **Mission Command** — tactical cyber-tech dashboard
2. **Human Integrity** — warm editorial, people-first storytelling
3. **Precision Grid** — Swiss modernist systems layout
4. **Modern Defense** — cinematic glassmorphic stealth
5. **Editorial Legacy** — archival neo-brutalist narrative

## Scripts

- `npm run dev` — start the Vite development server
- `npm run build` — type-check in build mode and create a production build
- `npm run preview` — preview the built site locally
- `npm run lint` — run ESLint
- `npm run format:check` — verify formatting with Prettier
- `npm run typecheck` — run TypeScript without emitting files
- `npm run test` — run Vitest
- `npm run verify` — run formatting, lint, typecheck, tests, and build

## Architecture Highlights

- `HashRouter` routes for GitHub Pages
- Route-level code splitting with `React.lazy`
- Shared strict content model in `src/content/`
- Responsive concept pages with semantic landmarks and a skip link
- Skeleton loading states and reduced-motion support
- Checked in CI (`.github/workflows/ci.yml`, `concepts` job)

## Local Development

Requires Node.js 22 or later.

```bash
cd concepts
npm install
npm run dev
```

## Content accuracy

Every fact in `src/content/integritsContent.ts` must come from `../refData/`. Where the sources have no detail (the Chief Human Resources Officer biography; the Fort Irwin, Hill AFB, Phoenix and Raleigh field offices) the content says only what is sourced, and tests in `src/content/integritsContent.test.ts` guard this. Images under `public/placeholders/` are abstract placeholders, not photos.

## Deployment

The build uses a relative base (`base: './'`) with `HashRouter`, so `dist/` works from any sub-path (for example `/IntegrITS-Website/concepts/`). It is not deployed today: publishing it would mean moving GitHub Pages from the branch build to an Actions workflow that assembles the root site plus `concepts/dist`.
