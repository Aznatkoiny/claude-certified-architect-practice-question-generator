# ACCP Exam App

This is the browser UI for the ACCP companion repo.

It now runs against the generated ACCP Sonnet 4.6 study bank with:

- 100 generated multiple-choice questions
- domain weighting and progress tracking
- per-question explanations
- end-of-run domain scoring
- retry-missed flow
- a refactored screen architecture with lazy-loaded question data for a smaller initial bundle

The current in-app dataset is sourced from:

- `../eval-pipeline/banks/accp_bank_full_sonnet46.json`

That bank is copied into `src/data/accp_bank_full_sonnet46.json` and adapted to the quiz UI shape in `src/data/questions.js`.

## Scripts

```bash
npm install
npm run dev
```

Build the production bundle:

```bash
npm run build
```

Preview the production build:

```bash
npm run preview
```

Run the regression tests:

```bash
npm test
```

## Stack

- React 19
- Vite 8
- ESLint 9
- Vitest + React Testing Library

## Notes

- `src/App.jsx` coordinates the app shell and screen selection.
- `src/features/exam/` contains the session logic, screen components, and design-system CSS.
- `src/data/questions.js` adapts the generated bank to the app's `QUESTIONS` format.
- `src/data/questionBankMetadata.js` keeps the lightweight metadata and domain map separate from the heavy bank import.
- `dist/` is build output and should not be committed.

## Vercel

This app is ready to deploy to Vercel as a static Vite project.

- Git repository root: `/Users/antonyzaki/Documents/ACCP`
- Vercel project root directory: `accp-exam-app`
- Build command: `npm run build`
- Output directory: `dist`

The repo-local `vercel.json` covers the app-level build settings and static headers. The Vercel dashboard still needs the project root directory set to `accp-exam-app` because this app lives inside the larger ACCP repository.
