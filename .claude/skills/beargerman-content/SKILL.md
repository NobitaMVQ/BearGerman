---
name: beargerman-content
description: How Bear German's study content is stored and changed: the word lists (vocab*.json), the mock-test JSON under public/exam, the Hören recordings, exam/index.json bookkeeping, and the validator. Use when adding, fixing or checking words, exam items, audio or Sprechen sheets, or when scripts/validate-content.mjs fails.
---

# Bear German content

Read `docs/data-formats.md` first; it has the exact shapes. This skill is the working method.

## Where things are

- Words: `public/vocab_A1.json`, `vocab_A2.json`, `vocab.json` (B1). 10 columns per row, sorted alphabetically.
- Exam items: `public/exam/{b1,b2}/<part>.json`. Bookkeeping: `public/exam/index.json`.
- Recordings: `public/exam/audio/<name>.mp3`; the JSON names them `<name>.m4a` and the app swaps the extension.
- Validator: `scripts/validate-content.mjs` (`npm run validate`).

## Adding words

1. Add rows to the right list. Column 0 is the word without article; column 2 carries the article and plural.
2. Keep lesson numbers (column 1) contiguous; a lesson is a study unit of about 15 words in the app.
3. Meanings in Vietnamese (column 3) and English (column 4), two example sentences with English, and a German
   definition in plain A1/A2 German. Generated text must be reviewed by a person who reads the language.
4. `npm run check`. The validator fails on a row that is not 10 columns.

## Adding or fixing an exam item

1. Add the item to `exam/<level>/<part>.json` with the next free id (`b2-lesen2-29`). Copy the shape of a neighbour.
2. Update `count` (and `testable`, `units` where present) in `exam/index.json`. The validator compares `count` to the file.
3. If the text lost words in the import, add its id to `damaged` instead of deleting it. If it repeats another, add it
   to `dupes`. If it is a variant of one text, map it in `families`.
4. For Hören, put the mp3 in `exam/audio/` and set the group's `audio` to `<name>.m4a`.
5. Source: say where it came from in `source`. Do not add published telc material we are not allowed to republish.

## When the validator fails

- `row N: expected 10 columns`: a stray or missing comma in that word row.
- `index.json says X items, the file has Y`: update the counts or find the lost item.
- `recording "x.m4a" has no x.mp3`: the file is missing or misnamed.
- `names unknown item`: a typo in `damaged`, `dupes` or `families`.
- `index.html ... exactly one </html>`: the artifact viewer wrapper crept back in; strip everything outside the app's own
  `<!DOCTYPE html> ... </html>`.
