<!-- Title: start with the issue ID, e.g. "CNT-4: add B1 Lesen 4 sets". One issue = one branch = one PR. -->

Fixes #
<!-- Use "Refs #n" instead when the owner must try it before the issue closes. -->

**What changed**

-

**How it was checked**

- [ ] `npm run check` passes (formatting and study-data validation)
- [ ] `npm run smoke` passes against `npm run dev`
- [ ] Looked at it at phone size (390 px)

**Content** (for a PR that touches `public/vocab*.json`, `public/exam/` or the Sprechen sheets)

- [ ] Source of every new text or recording (published telc material, own work, or licence):
- [ ] No new copyrighted exam material that we may not publish
- [ ] `exam/index.json` counts and `damaged` / `dupes` lists updated

**Screenshots** (for anything visual: phone-sized)

**Review**

- [ ] Changes a storage key or its shape: migration added in `norm()` and checked with an old save
- [ ] Changes what Claude is asked to do: the prompt and the fallback when Claude is unavailable are described above
