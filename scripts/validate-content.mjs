// Checks the study content in public/ so a bad edit fails `npm run check` instead of breaking a card or a test.
//   - every JSON file parses
//   - vocabulary rows have the 10 columns the app reads (see docs/data-formats.md)
//   - exam/index.json counts match the exam files
//   - every Hören recording is a file in exam/audio/ (the app swaps .m4a for .mp3, see mkListen in index.html)
//   - index.html is a complete page with no leftover artifact wrapper
import { readFileSync, readdirSync, existsSync } from 'node:fs';

const pub = new URL('../public/', import.meta.url);
const read = (p) => readFileSync(new URL(p, pub), 'utf8');
const json = (p) => JSON.parse(read(p));
const problems = [];
const fail = (m) => problems.push(m);

for (const f of ['vocab.json', 'vocab_A1.json', 'vocab_A2.json']) {
  const rows = json(f);
  rows.forEach((r, i) => {
    if (!Array.isArray(r) || r.length < 10)
      return fail(`${f} row ${i}: expected 10 columns, got ${r?.length}`);
    if (typeof r[0] !== 'string' || !r[0] || !Number.isInteger(r[1]))
      fail(`${f} row ${i}: column 0 must be the word and column 1 the lesson number`);
  });
  console.log(`${f}: ${rows.length} words`);
}

const index = json('exam/index.json');
const ids = new Set();
for (const lv of ['b1', 'b2']) {
  const parts = index[lv];
  for (const [part, info] of Object.entries(parts)) {
    const path = `exam/${lv}/${part}.json`;
    if (!existsSync(new URL(path, pub))) {
      fail(`exam/index.json lists ${path} but the file is missing`);
      continue;
    }
    const items = json(path);
    // Hören files hold a few sets of many questions; `count` is the number of questions, not of entries.
    if (part !== 'hoeren' && items.length !== info.count)
      fail(`${path}: index.json says ${info.count} items, the file has ${items.length}`);
    for (const it of items)
      if (!it.id) fail(`${path}: an item has no id`);
      else ids.add(it.id);
    if (part === 'hoeren') {
      const audio = new Set(readdirSync(new URL('exam/audio/', pub)));
      for (const set of items)
        for (const g of set.groups ?? []) {
          if (!g.audio) continue; // groups without a recording are kept but never used in a test
          const mp3 = String(g.audio ?? '').replace(/\.[^.]+$/, '.mp3');
          if (!audio.has(mp3)) fail(`${path}: recording "${g.audio}" has no ${mp3} in exam/audio/`);
        }
    }
  }
}

// damaged / dupes / families name items by id: a typo there silently re-enables a broken text.
for (const id of [...(index.damaged ?? []), ...(index.dupes ?? []), ...Object.keys(index.families ?? {})])
  if (!ids.has(id) && !/-hoeren-/.test(id)) fail(`exam/index.json names unknown item "${id}"`);

// The Sprechen sheets are reference PDFs listed in index.json. Three are too big to have been copied from the
// artifact (see docs/data-formats.md, "Known gaps"), so a missing one is a warning, not a failure.
for (const s of index.sprechen ?? [])
  if (!existsSync(new URL(s.file, pub)))
    console.warn(`warning: ${s.file} is listed in exam/index.json but not in the repo`);

const html = read('index.html');
if (!/^<!DOCTYPE html>/i.test(html)) fail('index.html must start with <!DOCTYPE html>');
if ((html.match(/<\/html>/g) ?? []).length !== 1) fail('index.html must have exactly one </html>');

if (problems.length) {
  console.error('\n' + problems.map((p) => '✗ ' + p).join('\n'));
  process.exit(1);
}
console.log('content OK');
