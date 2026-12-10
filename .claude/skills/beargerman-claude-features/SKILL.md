---
name: beargerman-claude-features
description: How Bear German uses Claude at runtime through window.claude (answer checking, sentence feedback, Schreiben marking, Sprechen partner and scoring, handwriting photo, dictation, text-to-speech, account sync) and how each feature behaves when Claude is not available. Use when touching any of these, when moving the app out of Claude onto its own hosting, or when adding a new AI feature.
---

# Claude-powered features

The page was written as a Claude artifact. The artifact runtime injects `window.claude`; `initCaps()` in
`public/index.html` asks it for capabilities with `window.claude.use(name)` and **gets `null` when it is absent**.

| Capability   | Variable       | Used for                                                                                                  | Without it                                                              |
| ------------ | -------------- | --------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------- |
| `sample`     | `sample`       | LLM calls: `sample.json(prompt, {modelTier, images})`, `sample(messages, {modelTier})`, `sample.limits()` | AI parts are hidden or explained; closed questions still marked by rule |
| `dictation`  | `dict`         | speech to text for answers (`bindDict`)                                                                   | the hint tells the learner to use the keyboard's microphone             |
| `tts`        | `tts`          | read German aloud; falls back to the browser's `speechSynthesis` (`deVoice`, `speak`)                     | the browser voice is used                                               |
| `db`, `user` | `ref`, `MK.db` | sync of `S` and the mock history to the Claude account (`data/users/<uid>/state`, `/mocks`)               | `localStorage` only                                                     |

## Where Claude is asked something

| Feature                        | Code                        | Tier                        | Returns                                                                             |
| ------------------------------ | --------------------------- | --------------------------- | ----------------------------------------------------------------------------------- |
| Check a typed meaning/sentence | `aiCheck`, around line 1900 | quick / default (sentences) | verdict, note, corrected sentence, grammar fixes                                    |
| "Try your own sentence"        | `tCheck`, around 1936       | default                     | verdict and corrections                                                             |
| Quickie answer check           | around 2119                 | quick / default             | verdict and note                                                                    |
| Schreiben marking              | around 2819-2839            | default                     | `{score, criteria, feedback, ...}`, flagged "study aid, not an official telc score" |
| Handwriting photo to text      | `MK_OCR`, around 2807       | default, `images`           | the text in the photo                                                               |
| Sprechen partner               | `spkSend`, around 3010      | quick                       | next line of the exam partner (`spkPersona`)                                        |
| Sprechen marking               | around 3040                 | default                     | scores with the telc B1 criteria                                                    |

Error codes the page handles: `not_granted` (the user refused; `sample` is set to `null` for the session),
`rate_limited`, `image_rejected`, `quota_exceeded`.

## Rules for any new AI feature

1. Ask through `sample`, never `fetch` an LLM endpoint from the page.
2. Make it optional: `if(!sample)` shows a one-line explanation and leaves the rest working.
3. Ask for JSON (`sample.json`), validate the object before use (`typeof r==='object'`), and have a rule-based
   fallback where one is possible.
4. Never show an AI mark as official. Keep "Marked by Claude as a study aid. It is not an official telc score."
5. Handle `not_granted` by nulling `sample`, as the existing calls do.

## Moving the page outside Claude

Everything above stays working-but-off until `window.claude` exists. To restore the features on a normal website,
provide the same four capabilities from a small backend: see `docs/web-app.md` ("Phase 1: the Claude features").
The shim goes in before the page script and implements `window.claude.use(name)`, so `index.html` needs no change.
