# Bear German

A phone-first study app for the **telc German exams (A1 to B2)**: spaced-repetition vocabulary cards, grammar with
drills, and timed mock tests with Hören recordings, plus Claude-marked Schreiben and Sprechen practice.

It started life as a Claude artifact ("telc Wortschatz Karteikasten") and is imported here, whole, as a static web
app: one page, `public/index.html`, with JSON data. No build step.

|              |                                                                                       |
| ------------ | ------------------------------------------------------------------------------------- |
| Words        | 3,131: A1 1,096, A2 1,041, B1 994, with Vietnamese and English meanings               |
| Mock test    | B1 and B2: Lesen 1-3, Sprachbausteine 1-2, Hören (21 recordings), Schreiben, Sprechen |
| Grammar      | 8 layers (cases to comparison), mini drills, gender trainer                           |
| Learner data | on the device (`localStorage`); no accounts, no trackers                              |

## Run it

```bash
npm install
npm run dev     # http://localhost:8787 (Cloudflare's static-assets server)
npm run check   # formatting + content validation (CI runs it)
npm run smoke   # browser smoke test at 390 px, with `npm run dev` running
```

Or just `npx http-server public`.

## What works outside Claude

Cards, progress, Quickie, grammar and the closed-question mock-test parts work anywhere. The features that call
Claude (checking typed sentences, marking Schreiben, the Sprechen partner, reading handwriting, sync to a Claude
account) only work when the page is opened inside Claude, and say so otherwise. [docs/web-app.md](docs/web-app.md) is
the plan and the options for making all of it work on an ordinary website.

## How we work

Every change is an issue, a branch and a pull request; `master` only takes PRs with a green `check`. Read
[CLAUDE.md](CLAUDE.md) (rules and conventions), then [docs/](docs/):

- [architecture](docs/architecture.md): how the page is organised, the storage keys
- [data formats](docs/data-formats.md): word lists and exam JSON, and what is not imported yet
- [web app plan](docs/web-app.md): hosting, PWA, backend for the Claude features, accounts, risks
- [project board and workflow](docs/project-board.md): GitHub Project, labels, one-time setup

Skills for Claude Code are in `.claude/skills/`.

## Content and copyright

The vocabulary follows the _Einfach gut_ word lists for telc; the exam items, recordings and Sprechen sheets are
telc-style practice material, some typed in by the learner. Meanings and examples were written by Claude. **This
repository is public.** Before the app is announced, check that we may republish the exam material (see
"Risks" in [docs/web-app.md](docs/web-app.md)). This is a study aid, not an official telc product.
