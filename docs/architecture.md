# Architecture

Bear German is **one static page plus JSON data**. There is no server code and no build step. Cloudflare Workers
serves `public/` as static assets (`wrangler.jsonc`).

```
browser
  └─ public/index.html ── fetch ──> vocab*.json, exam/index.json, exam/<level>/<part>.json, exam/audio/*.mp3
        │
        ├─ localStorage            all learner data (progress, mock-test history, drill scores)
        └─ window.claude (optional) a runtime that only exists inside Claude: LLM calls, voice, sync
```

Outside Claude `window.claude` is undefined. The page already copes: `initCaps()` gets `null` for every capability and
the features that need one explain that and stay off. The rest (cards, closed-question tests, grammar) is complete.

## Tabs and where their code is

All in `public/index.html`; search for the markers.

| Tab       | Section id    | Code                                                                                          |
| --------- | ------------- | --------------------------------------------------------------------------------------------- |
| Learn     | `#v-learn`    | the SRS queue (`buildQueue`, grading `g1..g4`), answer checking (`check`, `aiCheck`)          |
| Progress  | `#v-progress` | lesson grid, 7-day forecast, 12-week heatmap                                                  |
| Quickie   | `#v-words`    | `wList`, the word popup `qpop`, rating a word without a session                               |
| Mock test | `#v-mock`     | `mk*` functions: setup, run, results, history, part library; Sprechen practice is `spk*`/`SP` |
| Grammar   | `#v-grammar`  | static sections `g-*` (8 layers), `gr*` mini drills, `gg*` gender trainer                     |
| Settings  | `#v-options`  | new words per day, card direction, answer language, auto-read, reset                          |

## Spaced repetition

Four grades (Again, Hard, Good, Easy) schedule the next review of each word. A word is "mastered" at an interval of
21 days or more. Each level (A1, A2, B1) keeps its own selected lessons (`S.les`). `S` is the whole state object.

## Data the learner owns

Everything is JSON in `localStorage` under these keys. **They are a contract with every learner's browser.**

| Key                | Holds                                                                        |
| ------------------ | ---------------------------------------------------------------------------- |
| `b1-wortschatz-v1` | `S`: settings (`S.s`), per-word review state, daily counts, timestamp `S.ts` |
| `telc-mock-v1`     | mock-test history (last 60) and `telc-mock-v1-draft`, a test in progress     |
| `telc-speak-v1`    | Sprechen practice history (last 40)                                          |
| `telc-drill-v1`    | grammar mini-drill scores per topic                                          |
| `telc-gender-v1`   | gender-trainer progress per word and rule                                    |

Changing a shape needs a migration in `norm()` (for `S`) or in the matching loader, plus a test with an old save.
When running inside Claude, `S` and the mock history are also mirrored to the user's Claude account through
`window.claude` (`db`); outside Claude that mirror is simply off and `localStorage` is the only copy.

## External requests

Only Google Fonts (`fonts.googleapis.com`, `fonts.gstatic.com`) for Source Serif 4 and Be Vietnam Pro, and, inside
Claude, the `window.claude` calls. Self-hosting the two font families is a small, worthwhile issue: it removes the
only third-party request and lets `public/_headers` carry a strict Content-Security-Policy.

## Checks

- `npm run check`: Prettier on the tooling files (not `public/`, which is one hand-written file plus data) and
  `scripts/validate-content.mjs`.
- `npm run smoke`: loads the page at 390 px, visits each tab, fails on page errors and failed requests.
- CI (`.github/workflows/ci.yml`): both of the above on every push and PR. The job is called `check` and is the
  required status check of `master`.
