# telc Wortschatz Karteikasten + Mock test

`index.html` is the page published at the Karteikasten artifact (version 18). `index.before-mock.html` is the version it replaced, kept for rollback.

The mock-test tab lives in `mock/mock.js` and `mock/mock.css` and is spliced into the original page by `tests/assemble.py` at fixed anchor points. Nothing else in the page was changed except the tab bar spacing (five tabs now fit a phone).

* Exam data: `../../data/telc/{b1,b2}/*.json`, published beside the page under `exam/`. The page expects `exam/index.json` (part counts and the number of listening sets that have audio), `exam/<level>/<part>.json`, `exam/audio/*.mp3` and `sprechen/*.pdf`.
* Audio is re-encoded to MP3 for publishing because the artifact host does not serve `.m4a`.
* Progress is stored per user at `data/users/<id>/mocks/a/<attemptId>` (private), with a copy in `localStorage`.
* Tests (`tests/e2e*.js`) drive the page in headless Chromium with Playwright: full flow and layout, scoring check (answers every question correctly, expects 100%), and the database / Claude-marking path using a stubbed `window.claude`. Paths at the top of each script point at a local copy of the page and the exam data.
