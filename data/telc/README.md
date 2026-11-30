# telc B1 / B2 practice-exam dataset

Structured, cleaned practice material for telc Deutsch **B1** and **B2**, extracted from the public
practice site <https://deuropa.app/> (299 of its 300 listed pages; see *Known gaps*).

> **Rights.** The exam texts are telc / third-party material that this site had already collected
> and republished. This dataset is for **personal study**. Do not republish it.

## Contents

| Path | What |
|---|---|
| `index.json` | catalogue: level → part → file, count, item ids/titles |
| `b1/*.json`, `b2/*.json` | one file per exam part (schema below) |
| `audio/*.m4a` | 21 listening recordings (re-encoded mono AAC 48 kb/s, 45 MB total) |
| `sprechen/sprechen{1,2,3}.pdf` | B2 speaking-part PDFs, unmodified |
| `repairs.json` | structural repairs made to broken source items |
| `../../tools/telc/` | the scripts that produced everything (see *Reproducing*) |

| Part | B1 | B2 |
|---|---:|---:|
| Lesen 1 (headline ↔ text) | 19 | 44 |
| Lesen 2 (multiple choice) | 19 | 28 |
| Lesen 3 (situation ↔ ad, 12 ads / 10 situations) | 8 | 30 |
| Sprachbausteine 1 (3-option cloze) | 19 | 38 |
| Sprachbausteine 2 (word-bank cloze) | 20 | 32 |
| Hören (richtig/falsch groups) | 3 pages, 39 groups | 6 pages, 221 groups |
| Schreiben (Beschwerdebrief) | – | 30 |
| Sprechen (PDF) | – | 3 |

## Schema

Every item has `id`, `level`, `part`, `type`, `title`, `source` (original page path).

* `headline_match` – `headlines[]`, `texts[{paras[], answer}]`; `answer` is an index into `headlines` (or `null`).
* `ad_match` – `ads[{letter, paras[]}]`, `situations[{text, answer}]`; `answer` is an ad letter, **`null` = "x" (no matching ad)**.
* `mc` – `heading`, `passage[]`, `questions[{q, options[{key,text}], answer}]`.
* `cloze_mc` – `text[]` with `{n}` placeholders, `blanks[{n, options[], answer}]`.
  An option such as `sowohl---als auch` fills a blank that appears **twice** in the text.
* `cloze_bank` – `text[]` with `{n}` placeholders, `bank[]`, `blanks[{n, answer}]`.
* `tf` (Hören) – `groups[{title, audio, testable, statements[{text, answer:bool}]}]`.
* `schreiben` – `minutes`, `min_words`, `ad_title`, `ad[]`, `situation[]`, `instruction`, `points[]`, `reminder`.

## Known gaps — read before using

* **`quiz/autos`** (B2 Lesen 1, "Autos") is listed on the site but the server returns its home page; no data.
* **Most Hören items have no audio.** B1: 0 of 39 groups. B2: 40 of 221. Groups without a playable
  recording have `audio: null, testable: false`; do not use them for a listening test (they are only
  readable true/false statements). Another recording, `europäischen.m4a`, was a 28 KB error stub and was dropped.
* **Some Hören statements are badly garbled** at the source (hand-typed, e.g. the "Code:" B2 pages).
  Obvious typos were fixed; the rest should be read with care.
* **Source texts contain real defects**, not just formatting ones (misspellings, missing words, wrong
  punctuation). The cleanup below fixes the common/clear ones; it is not a proofreading by a native editor.

## How the text was cleaned

1. **Mechanical normalisation:** Unicode NFC (some source had decomposed umlauts), whitespace and
   hard-wrapped lines, space before/after punctuation, German quotation marks, `25- Jährige`-style
   hyphens, line-break hyphenation leftovers (`Studie- rende`), Cloudflare-obfuscated e-mail addresses
   decoded, missing sentence-final full stops.
2. **LanguageTool (de-DE) review of all text.** First pass: 4,457 flags. Applied automatically only where
   safe and position-checked: sentence/noun capitalisation (814) and determiner/adjective agreement
   where the fix changes only word endings. Multiple-choice options are *not* capitalised (they continue the stem).
3. **Hand-vetted dictionary** of ~280 typo/glued-word fixes (`tools/telc/fixes/words.json`), reviewed
   against context. Proper names were deliberately not "corrected".
4. **Cloze answers re-checked** by filling every key into its sentence and running LanguageTool on it
   (1,091 blanks): 38 flagged, reviewed by hand → 2 wrong keys fixed (see `repairs.json`), the rest were false positives.
5. **Structural validation:** every answer exists in its option list/pool, no duplicate matches, blank
   counts match, MC keys are valid, Lesen 3 has 10 situations.

**What was *not* verified:** the semantic correctness of the Lesen 1/3 and Lesen 2/Hören keys beyond
a manual read of 6 high-risk Lesen 1/3 matches (all correct). The last full LanguageTool scan was run
*before* the second-pass fixes (≈4.5k → ≈3.0k flags after pass 1; ~650 of the remainder are correct
lowercase MC option starts, most others proper names and style preferences such as *Phantasie/Fantasie*).

## Repairs (`repairs.json`)
* `b1-lesen3-07` – a keyed situation was missing from the situation list; re-added, and one unkeyed extra removed to restore 10.
* `b1-sprach1-16` – option list `[welche, welche, welches]`; restored `welcher`, which is the key.
* `b2-sprach1-33` – key `totalem` → `totalen` ("in einem totalen Chaos").
* `b2-sprach1-21` – key `verwandeten` (not a word) → `verwandte`.
* `b2-sprach2-15` – key `classen` → `lassen` (typo; `lassen` is in the word bank). Applied via `tools/telc/fixes/items.json`, so it is not listed in `repairs.json`.

## Reproducing
`tools/telc/` holds the pipeline: `extract.py` (HTML → items), `clean.py` (mechanical), `lt_scan.py`
(LanguageTool, needs Java + `pip install language_tool_python`), `stage2.py` + `fixes.py`
(applies the LanguageTool-derived and dictionary fixes), `build.py` (final schema + validation),
`audit.py`, `cloze_check.py`. The raw downloaded HTML (62 MB) is not stored here.

## Reading review (Lesen 1 and 2)
A second, manual pass fixed missing full stops, commas, quotation marks and paragraph breaks in the worst reading texts
(about 70 passages, plus 23 long Lesen 2 passages split into paragraphs at sentence ends). Every edit was checked word by
word against the original (`tools/telc/reading/apply_reading.py`); words were changed only for clear typos or to make a
garbled sentence grammatical, and the edit scripts in `tools/telc/reading/reading_*.py` list each change.

A grammar scan of all 362 Lesen 1/2 texts found a median of 0.5 flags per 100 words, so most texts are in decent shape,
but **not every text was read individually**. Lesen 3 ads and the Sprachbausteine texts were not part of this pass.

**Damaged items** (`damaged.json`): five items have lost words or figures that cannot be restored without the original
(b1-lesen1-04, b1-lesen1-19, b2-lesen1-18, b2-lesen1-45, b2-lesen2-26). They are flagged `"damaged": true`, kept in the
data, and skipped by the mock test.

## Answer audit and Sprachbausteine
Every cloze item was re-checked by filling in the keyed answers and running LanguageTool with all style and repetition rules.
Fixed: `nahkommen` → `nachkommen` (b2-sprach2-06), three nouns that must be capitalised (Takt, Rand, Flut), two stray capitals,
a missing space, and the whole punctuation of the letter b2-sprach1-21. **b1-sprach2-12** has a word list cut to the 10 answers
(no distractors) and keys for gaps 6–8 that do not fit the sentence; it is flagged damaged.
A proposed automatic fix for Lesen 3 ads (lowercasing line-initial capitals) was tested and **rejected**: it would have lowercased
real sentence starts, because every ad line is independent. Lesen 3 ads were therefore not auto-edited.
