# Making Bear German a real web app

**Short answer: it is already one.** The page runs from any static host with no errors (checked at 390 px on every
tab). Outside Claude it loses only the features that need `window.claude`. This document says what is needed to get
those back, and what else turns a working page into a product.

## What works today on plain static hosting

Flashcards with spaced repetition, Progress, Quickie, Grammar (with drills and the gender trainer), and the mock test
for every closed-question part (Lesen 1-3, Sprachbausteine, Hören with recordings), all saving to `localStorage`.

## What needs a backend

| Feature (today via `window.claude`)                | What replaces it                                                                                                   |
| -------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------ |
| Sentence and meaning checking, "try your sentence" | A Worker endpoint that calls the Claude API (`claude-haiku-5-5` for quick checks, `claude-sonnet-5-5` for marking) |
| Schreiben marking, Sprechen partner and marking    | Same endpoint, longer prompts                                                                                      |
| Handwriting photo to text                          | Same endpoint with an image (vision)                                                                               |
| Voice input                                        | The browser's Web Speech API (`SpeechRecognition`; Chrome and Safari, not Firefox)                                 |
| Read German aloud                                  | Already falls back to `speechSynthesis`; optionally pre-generated audio                                            |
| Progress synced across devices                     | Accounts plus a database (Cloudflare D1), or none at all (export/import file)                                      |

The page already guards each of these with `if(!sample)`, so the backend can arrive feature by feature.

## Recommended path (Cloudflare, same stack as the studio's other sites)

**Phase 0: publish as is (about an hour).**
Connect the repo to Cloudflare Workers (Workers & Pages, Import a repository, `NobitaMVQ/BearGerman`; deploy command
`npx wrangler deploy`). Every push to `master` deploys, every branch gets a preview URL. Add a custom domain such as
`german.bears-studio.com`. Then:

- self-host the two font families (removes the only third-party request, allows a strict CSP in `public/_headers`);
- add a web manifest and a service worker to make it an installable **PWA** that works offline for cards and
  grammar (cache `index.html`, the three vocab files and the Grammar content; exam audio on demand);
- add "Export / import progress" (a JSON download of the `localStorage` keys) so learners can move devices before
  accounts exist.

**Phase 1: the Claude features (about 2-4 days).**
Add `worker/index.ts` and `"main"` in `wrangler.jsonc`; keep static files on `ASSETS`. One route, `POST /api/ai`,
takes `{task, payload}` and builds the prompt server-side so the browser cannot send arbitrary prompts. Then a small
`public/claude-shim.js` defines `window.claude.use('sample' | 'dictation' | 'tts')` against `/api/ai` and the Web
Speech API, loaded before the page script, so `index.html` stays unchanged (see the skill
`beargerman-claude-features`). Needs:

- an `ANTHROPIC_API_KEY` Worker secret (never in the repo or the page);
- per-IP and per-day rate limits (Cloudflare rate limiting rule or a Durable Object / KV counter), because every
  call costs money;
- a spend cap and an on/off switch in the Worker config;
- the same fallbacks as today when the endpoint answers 429 or is off.

Rough cost: a sentence check is a few hundred tokens (fractions of a cent on the small model); a Schreiben marking is
a few thousand. Price per learner per month is small but must be capped; confirm current prices before launch.

**Phase 2: accounts and sync (about 1 week).**
Sign in with Google or an email link; D1 tables `users`, `state` (one JSON row per user, `ts` for last-write-wins, as
the app already does), `mocks`. Reuse the approach of the Gangway worker (`worker/`, `docs/cloud-save.md` in
`NobitaMVQ/Gangway`): ID token checked in the Worker, revision-based PUT, never lose data on merge. Add privacy
policy and "delete my data" pages first, because this is where personal data starts.

**Phase 3: maintainability (ongoing).**
Split `index.html` (about 3,500 lines) into modules with Vite (keep it static output), extract the content into
versioned data, add Vitest for the SRS scheduler and the mock-test scoring, and generate the Grammar tab from data
instead of hand-written HTML.

## Other routes, for comparison

| Route                             | Fit                                                                                                                              |
| --------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- |
| Keep it only as a Claude artifact | Zero ops, Claude features free for the user and synced to their account; but only Claude users, no own domain or store presence. |
| PWA (recommended)                 | One codebase, installable on phones, offline, no store review.                                                                   |
| Android/iOS wrapper (Capacitor)   | Same web code in a store app, as Gangway does (`docs/android.md` there). Worth it after Phase 2.                                 |
| Rewrite in React/Svelte           | Not needed now; revisit at Phase 3 if the page keeps growing.                                                                    |

## Risks to decide before going public

1. **Content rights.** The vocabulary comes from the telc _Einfach gut_ lists, the exam texts and recordings are
   published telc-style material, and the Sprechen sheets are PDFs of exam papers. Publishing them on a public site
   (and this repository is public) may need permission from the rights holder. Safest: make the repo private or move
   the exam material out of git into a private bucket, serve it only to signed-in learners, and keep only
   self-written content public.
2. **AI-written content.** Meanings, definitions and examples were generated by Claude; have a German speaker spot-check.
   The page already says so to learners.
3. **AI cost and abuse.** See the limits in Phase 1.
4. **Not an official telc product.** Keep the "study aid, not an official score" wording and avoid implying
   endorsement.
