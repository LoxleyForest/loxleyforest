#!/usr/bin/env node
/* A visit carries which ad it came from into the forms (the Chief's plumbing route, 2026-12-16), in a real browser on a
   local copy, nothing leaving this machine.   Run: node scripts/site/check_utm.js
   An Instagram ad's link fills utm_medium and utm_content on /elopements' form and on /book's (#attr-utm_content); the
   same visit, a page later, still carries them; a plain visit leaves both empty. */
'use strict';
const http = require('http'), fs = require('fs'), path = require('path');
let chromium;
for (const p of [process.env.PLAYWRIGHT_CORE, path.join(__dirname, '..', 'logo', 'node_modules', 'playwright-core'), 'playwright-core']) { if (!p) continue; try { chromium = require(p).chromium; break; } catch (e) {} }
if (!chromium) { console.error('playwright-core not found (set PLAYWRIGHT_CORE)'); process.exit(2); }
const ROOT = path.resolve(__dirname, '..', '..');
const EXE = process.env.CHROME || path.join(process.env.HOME, '.cache/ms-playwright/chromium-1243/chrome-linux64/chrome');
const TYPES = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.png': 'image/png', '.jpg': 'image/jpeg' };
let ok = 0, bad = 0;
function check(c, what) { if (c) { ok++; console.log('  ok   ' + what); } else { bad++; console.log('  FAIL ' + what); } }
const srv = http.createServer((req, res) => { let p = decodeURIComponent(req.url.split(/[?#]/)[0]); if (p === '/') p = '/index.html'; let f = path.join(ROOT, p); if (!path.extname(f) && fs.existsSync(f + '.html')) f += '.html'; fs.readFile(f, (e, d) => { if (e) { res.writeHead(404); return res.end(); } res.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); res.end(d); }); });
srv.listen(0, '127.0.0.1', async () => {
  const BASE = 'http://127.0.0.1:' + srv.address().port;
  const browser = await chromium.launch({ executablePath: EXE, args: ['--no-sandbox'] });
  const AD = '?src=facebook&utm_source=facebook&utm_medium=paid-social&utm_campaign=meta-test-1&utm_content=b-bridge-boost';
  async function visitor() { const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, isMobile: true }); await ctx.route('**/*', (r) => r.request().url().startsWith(BASE) ? r.continue() : r.abort()); return { ctx, page: await ctx.newPage() }; }
  const val = (page, sel) => page.evaluate((sel) => { const e = document.querySelector(sel); return e ? e.value : null; }, sel);
  try {
    let v = await visitor();
    await v.page.goto(BASE + '/elopements' + AD); await v.page.waitForTimeout(600);
    check(await val(v.page, 'form[name="elopement-inquiry"] input[name="utm_content"]') === 'b-bridge-boost' && await val(v.page, 'form[name="elopement-inquiry"] input[name="utm_medium"]') === 'paid-social', "/elopements from the ad: the form carries utm_content b-bridge-boost and utm_medium paid-social");
    check(await val(v.page, 'form[name="elopement-inquiry"] input[name="utm_campaign"]') === 'meta-test-1' && await val(v.page, 'form[name="elopement-inquiry"] input[name="src"]') === 'facebook', 'and the campaign and the road as before');
    await v.page.goto(BASE + '/book'); await v.page.waitForTimeout(600);
    check(await val(v.page, '#attr-utm_content') === 'b-bridge-boost' && await val(v.page, '#attr-utm_medium') === 'paid-social', "the same visit on /book: #attr-utm_content is b-bridge-boost");
    await v.page.goto(BASE + '/your-day'); await v.page.waitForTimeout(600);
    check(await val(v.page, 'form[name="elopement-inquiry"] input[name="utm_content"]') === 'b-bridge-boost', 'and on /your-day, a page later');
    await v.ctx.close();
    v = await visitor();
    await v.page.goto(BASE + '/book' + AD); await v.page.waitForTimeout(600);
    check(await val(v.page, '#attr-utm_content') === 'b-bridge-boost', '/book straight from the ad: #attr-utm_content is b-bridge-boost');
    await v.ctx.close();
    v = await visitor();
    await v.page.goto(BASE + '/elopements'); await v.page.waitForTimeout(600);
    check(await val(v.page, 'form[name="elopement-inquiry"] input[name="utm_content"]') === '' && await val(v.page, 'form[name="elopement-inquiry"] input[name="utm_medium"]') === '', 'a plain visit leaves both empty on /elopements');
    await v.page.goto(BASE + '/book'); await v.page.waitForTimeout(600);
    check(await val(v.page, '#attr-utm_content') === '', 'and on /book');
    await v.ctx.close();
  } catch (e) { bad++; console.log('  FAIL the check itself: ' + (e && e.stack || e)); }
  await browser.close(); srv.close();
  console.log('check_utm: ' + ok + ' passed, ' + bad + ' failed');
  process.exit(bad ? 1 : 0);
});
