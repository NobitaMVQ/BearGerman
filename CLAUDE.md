# CLAUDE.md

Guidance for working in this repo. How to run it, deploy it and the plan for growing it is in [README.md](README.md).
The mechanisms are in [docs/](docs/) and in the skills under `.claude/skills/` (see "Topic guides").

## What this is

**Bear German** is a phone-first study app for the **telc German exams, levels A1 to B2**. It began as a Claude
artifact ("telc Wortschatz Karteikasten") and now lives here as a static web app. Learners get:

- **Learn**: spaced-repetition flashcards (about 3,100 words in A1, A2 and B1 lists, each with article, plural,
  Vietnamese and English meaning, two example sentences and a German definition), one lesson at a time.
- **Progress / Quickie**: where every word stands, a 12-week study heatmap, and a quick single-word review.
- **Mock test** (B1 and B2): timed telc-style parts with scoring: Lesen 1-3, Sprachbausteine 1-2, Hören (with
  recordings), Schreiben (marked by Claude) and Sprechen practice (Claude plays the exam partner).
- **Grammar**: eight layers from the case system to comparison, with mini drills and a gender trainer.
- **Settings**: new words per day, card direction (German to meaning or the reverse), the language you speak answers in, reading words aloud, reset.

The learners read English and Vietnamese. German text is shown in Source Serif 4, everything else in Be Vietnam Pro
(it has the full set of Vietnamese diacritics).

## Rules

- **Work on a branch and open a PR; `master` is protected and is what gets deployed.** One backlog issue = one
  branch = one PR. Branch `<type>/<pre>-<n>-<slug>`, all lowercase (type: feat, fix, content, docs, tooling,
  refactor, test). PR title starts with the issue ID (`CNT-4: add B1 Lesen 4 sets`); the body has `Fixes #n`.
- **`npm run check` must pass before a merge** (CI runs it, plus a browser smoke test). It validates the study data.
- **The app is one page.** `public/index.html` holds the markup, the CSS and the script. There is no build step on
  purpose; do not introduce a bundler or framework as part of an unrelated change. A refactor into modules is its own
  issue (see `docs/web-app.md`, "Phase 2").
- **One layout for every screen width, designed at phone size (390 px) first.** The column is centred at 720 px on a
  laptop. Test every change at 390 px.
- **Everything the app needs ships in `public/`, same origin, and works offline of Claude.** The Claude-powered
  features (`window.claude`, see the skill `beargerman-claude-features`) must fail soft: when Claude is not available
  the page says so and the rest keeps working. Never make a core feature (cards, mock-test scoring of closed
  questions, grammar) depend on it.
- **Learner data stays on the device** (`localStorage`, keys listed in `docs/architecture.md`). Do not add trackers,
  analytics or third-party scripts. The only external requests today are Google Fonts; moving them to self-hosted
  files is welcome.
- **Never rename a storage key or change its shape without a migration.** A learner's progress lives there. The
  loader `norm()` in `index.html` is where old shapes are upgraded.
- **Exam content is not ours to invent.** Texts, questions and recordings come from published telc material and
  from the learner's own additions (`"source": "added by the learner"`). Do not paste new copyrighted exam material
  into the repo or the PR; see "Content and copyright" in README.md.
- **Wording to learners is plain and kind.** English first; German terms keep their article (`der Abfall`). Marking
  by Claude is "a study aid, not an official telc score"; keep that sentence wherever a score is shown.

## Commands

```bash
npm install
npm run dev           # wrangler dev: http://localhost:8787, served the way Cloudflare serves it
npm run check         # prettier on the tooling files + validate-content.mjs on public/ (CI runs it)
npm run validate      # only the study-data checks
npm run smoke         # open the page at 390 px, visit every tab, fail on any error (needs `npm run dev` running)
npm run format        # prettier --write
```

The Chromium that ships with the cloud sessions is at `/opt/pw-browsers/chromium`:
`CHROMIUM_PATH=/opt/pw-browsers/chromium npm run smoke`.

## Layout

- `public/index.html`: the whole app (markup, CSS, JS). Section markers in the JS: `storage + sync`, `mock test`
  (`mk*` functions), `Sprechen practice` (`spk*`), `Grammar tab` (`gr*`, `gg*`).
- `public/vocab.json` (B1), `vocab_A2.json`, `vocab_A1.json`: the word lists (rows of 10 columns).
- `public/exam/index.json` and `exam/{b1,b2}/<part>.json`: the mock-test items; `exam/audio/*.mp3`: Hören.
- `public/sprechen/*.pdf`: Sprechen reference sheets (some are missing, see `docs/data-formats.md`, "Known gaps").
- `scripts/validate-content.mjs`, `scripts/smoke.mjs`, `scripts/projectSync.mjs`.
- `docs/`: [architecture](docs/architecture.md), [data formats](docs/data-formats.md),
  [web app plan](docs/web-app.md), [project board and workflow](docs/project-board.md).
- `.claude/skills/`: topic guides.

## Topic guides (skills)

**Before changing one of these systems, read its skill.**

| Work on                                                                                 | Skill                        |
| --------------------------------------------------------------------------------------- | ---------------------------- |
| Word lists, exam JSON, audio, adding or fixing content, the validator                   | `beargerman-content`         |
| Anything that calls Claude: answer checking, Schreiben marking, Sprechen partner, photo | `beargerman-claude-features` |

## Conventions

- **Naming.** Every backlog item has an ID: a three-letter prefix, a hyphen and the next free number in that prefix.
  `CNT` content (words, exam items, audio), `APP` learner-facing features, `EXM` the mock test, `AIX` the
  Claude-powered features, `GRM` grammar, `WEB` web-app platform (hosting, API, accounts, PWA), `TST` tests, `AUT`
  automation and this file, `DOC` documentation. Issue title: `<PRE>-<n>: <short title>`; epics start
  `<PRE>-<n>: EPIC ...`.
- **Every new issue** (the checklist, no exceptions): (1) title with ID; (2) labels: type, one `priority: high|medium|low`,
  one `team: ...`; (3) a milestone for its iteration; (4) it is on the GitHub Project (new issues are added
  automatically; see `docs/project-board.md`); (5) assignee `NobitaMVQ`. The Project sync workflow sets Priority, Team,
  Iteration and the assignee from the labels and milestone once it is switched on.
- **Open the issue yourself, first, every time.** Any change, even a small tweak asked for in chat, starts with its
  backlog issue; then the branch and PR carry its ID. Do not ship a PR with an ID-less title.
- **Comments** are plain and explain why. Prettier config is `.prettierrc.json`.
- **Never create a PR, push to `master` or change repository settings unless the owner asked for it.**
- **Show the change.** A PR that changes how a screen looks gives a phone-sized screenshot in its description
  (`CHROMIUM_PATH=/opt/pw-browsers/chromium` with Playwright, `deviceScaleFactor: 2`). The Cloudflare preview link
  of the branch goes in the PR once the Workers Builds check has posted it; never send a guessed address.
