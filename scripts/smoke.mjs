// Opens the app at phone size, visits every tab and fails on any page error or failed request.
// Needs a server: `npm run dev`, or `npx http-server public`. URL: SMOKE_URL (default http://localhost:8787/).
import { chromium } from 'playwright-core';

const url = process.env.SMOKE_URL ?? 'http://localhost:8787/';
const browser = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH || undefined });
const page = await browser.newPage({ viewport: { width: 390, height: 844 } });
const errors = [];
page.on('pageerror', (e) => errors.push(`pageerror: ${e.message}`));
page.on('requestfailed', (r) => errors.push(`request failed: ${r.url()}`));
page.on(
  'response',
  (r) => r.status() >= 400 && !r.url().endsWith('/favicon.ico') && errors.push(`${r.status()}: ${r.url()}`),
);
page.on(
  'console',
  (m) =>
    m.type() === 'error' &&
    !m.text().includes('Failed to load resource') &&
    errors.push(`console: ${m.text()}`),
);
await page.goto(url);
await page.waitForFunction(() => !document.getElementById('sessTxt')?.textContent.startsWith('Loading'));
for (const tab of ['progress', 'words', 'mock', 'grammar', 'options', 'learn']) {
  await page.click(`[data-v=${tab}]`);
  await page.waitForTimeout(300);
}
await browser.close();
if (errors.length) {
  console.error(errors.join('\n'));
  process.exit(1);
}
console.log('smoke OK');
