# ACCP Exam App

This is the browser UI for the ACCP companion repo.

It now runs against the generated ACCP Sonnet 4.6 study bank with:

- 100 generated multiple-choice questions
- domain weighting and progress tracking
- per-question explanations
- end-of-run domain scoring
- retry-missed flow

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

## Stack

- React 19
- Vite 8
- ESLint 9

## Notes

- `src/App.jsx` contains the quiz UI and scoring flow.
- `src/data/questions.js` adapts the generated bank to the app's `QUESTIONS` format.
- `dist/` is build output and should not be committed.
