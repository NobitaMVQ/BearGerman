# Data formats

All study content lives in `public/` and is fetched by `index.html`. `scripts/validate-content.mjs` checks what is
written here; keep the two in step.

## Word lists: `vocab.json` (B1), `vocab_A2.json`, `vocab_A1.json`

Each file is an array of rows, one per word, **10 columns** (the app maps them in the `FILES` loader at the bottom of
`index.html`):

| #   | Column                | Example                                      |
| --- | --------------------- | -------------------------------------------- |
| 0   | word                  | `Abfall`                                     |
| 1   | lesson number         | `1`                                          |
| 2   | grammar line          | `der Abfall, die Abfälle`                    |
| 3   | meaning in Vietnamese | `rác; chất thải`                             |
| 4   | meaning in English    | `waste; garbage; rubbish`                    |
| 5   | German example 1      | `Bitte wirf den Abfall in den Container.`    |
| 6   | English for example 1 | `Please throw the waste into the container.` |
| 7   | German example 2      |                                              |
| 8   | English for example 2 |                                              |
| 9   | German definition     | `Müll; Reste, die man wegwirft`              |

Lesson names come from the lesson number and level (`lname`, `ltag`). The lists are alphabetical word lists for the
telc _Einfach gut_ courses; the meanings, definitions and examples were written by Claude and should be
double-checked by a person (the Settings page says so to learners).

Counts today: B1 994, A2 1,041, A1 1,096.

## Mock test: `exam/index.json`

```json
{
  "b1": { "lesen1": { "count": 19, "testable": 17, "units": 16 }, "...": {} },
  "b2": { "...": {} },
  "sprechen": [{ "file": "sprechen/sprechen1.pdf", "title": "Sprechen 1" }],
  "damaged": ["b1-lesen1-04"],
  "families": { "b1-lesen1-13": "b1-lesen1-10" },
  "dupes": ["b1-sprach2-16"]
}
```

- `count`: items in `exam/<level>/<part>.json` (for `hoeren`, the number of questions, not of entries).
- `damaged`: items with lost words. They stay in the data but are never put in a test.
- `dupes`: items that repeat another; never drawn.
- `families`: items that are versions of the same text map to one id so a test does not show the family twice.

## Mock test items: `exam/<b1|b2>/<part>.json`

Parts: `lesen1`, `lesen2`, `lesen3`, `sprach1`, `sprach2`, `hoeren`, `schreiben`, plus `sprechen.json` for B1.
Every item has `id` (`b1-lesen2-07`), `level`, `part`, `type`, `title` and `source`; the other fields depend on the
part (`ad`, `situation`, `statements`, answers). `source: "added by the learner"` marks material the owner typed in.

**Hören** files hold a few sets, each with `groups[]`. A group with an `audio` name plays `exam/audio/<name>.mp3`
(the JSON says `.m4a`; the app swaps the extension, `mkListen`). Groups with no `audio` are kept but never used in a
test. There are 21 recordings, 40 usable B2 groups, and no B1 listening test yet.

**Schreiben** items carry the task (`ad`, `situation`, `instructions`) and are marked by Claude, never by rule.

## Adding or changing content

See the skill `beargerman-content`. Short version: edit the JSON, bump the counts in `exam/index.json`, run
`npm run check`, and open a PR (`CNT-<n>`).

## Known gaps

- `public/sprechen/sprechen2.pdf`, `sprechen3_1.pdf` and `sprechen3_2.pdf` (about 24 MB together) are listed in
  `exam/index.json` and exist in the original Claude artifact, but were over the transfer limit when the project was
  imported and are **not in this repo yet**. Only `sprechen1.pdf` is. The validator warns about them. To finish the
  import, download them from the artifact (or the owner's copy) into `public/sprechen/` and commit them.
- Hören has no B1 recordings yet.
