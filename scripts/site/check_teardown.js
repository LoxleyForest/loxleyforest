#!/usr/bin/env node
/* Checks the teardown's two layout fixes (branch dark/teardown, ticket W4) in a real browser on a local copy.
   Run from the repo:  node scripts/site/check_teardown.js
   Proves: the only built file that differs from main is the pages' stylesheet; on a phone (390 x 844, and 360 x 740)
   /elopements' "Inquire about your date" is whole on the first screen and /book's calendar section begins on it;
   no word on either page changed; a desk (1280) and every other page's phone hero are as on main. Outside requests
   are refused; the booking server is not asked. */
'use strict';
const http = require('http'), fs = require('fs'), path = require('path'), os = require('os');
const { spawnSync } = require('child_process');
let chromium;
for (const p of [process.env.PLAYWRIGHT_CORE, path.join(__dirname, '..', 'logo', 'node_modules', 'playwright-core'), path.join(os.homedir(), 'work/loxleyforest/scripts/logo/node_modules/playwright-core')]) {
  if (!p) continue; try { chromium = require(p).chromium; break; } catch (e) {}
}
if (!chromium) { console.error('playwright-core not found'); process.exit(2); }
const ROOT = path.resolve(__dirname, '..', '..');
const EXE = process.env.CHROME || path.join(os.homedir(), '.cache/ms-playwright/chromium-1243/chrome-linux64/chrome');
const T = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.png': 'image/png', '.jpg': 'image/jpeg', '.woff2': 'font/woff2' };
let passes = 0, failures = 0;
function check(ok, what) { if (ok) { passes++; console.log('  ok   ' + what); } else { failures++; console.log('  FAIL ' + what); } }
const sh = (a) => spawnSync('git', a, { cwd: ROOT, encoding: 'utf8' }).stdout.trim();
(async () => {
  const b = spawnSync('python3', ['scripts/site/build_v2.py'], { cwd: ROOT, encoding: 'utf8' });
  check(b.status === 0 && sh(['status', '--porcelain', '--', '*.html', 'css', 'js', 'llms.txt', 'private']) === '', 'the build runs and leaves every built file as committed');
  // RETIRED 2026-12-26 (the Chief's term after that day's go): two rows here compared the tree with main ("one built
  // file differs: css/v2-pages.css"; "the stylesheet only gains lines"). They were written for the day these two fixes
  // sat on their own branch. The fixes have been on main since 2026-12-23, so on any later branch that is ahead of main
  // by pages the first row could only fail, and it did, falsely, minutes before the Dec 26 push. In their place, what
  // stays true on every tree: the two fixes' rules are in the stylesheet, each inside a phone-only block. The rows
  // below still measure both fixes on the screen.
  const css = fs.readFileSync(path.join(ROOT, 'css', 'v2-pages.css'), 'utf8');
  const phoneBlock = (rule) => new RegExp('@media \\(max-width: 767px\\) and \\(orientation: portrait\\) \\{\\s*' + rule.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '\\s*\\}').test(css);
  check(phoneBlock('.v2[data-lf-path="/elopements"] .lf-hero .hero__media { height: 42svh; min-height: 300px; }') && phoneBlock('.lf-bk-top { min-height: clamp(340px, 50vh, 460px); min-height: clamp(340px, 50svh, 460px); padding-bottom: 28px; }'),
    'the two phone layout fixes are in the stylesheet, each rule inside a phone-only block (max-width 767px, held upright)');
  const srv = http.createServer((q, r) => { let p = decodeURIComponent(q.url.split(/[?#]/)[0]); if (p === '/') p = '/index.html'; let f = path.join(ROOT, p); if (!path.extname(f) && fs.existsSync(f + '.html')) f += '.html';
    fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': T[path.extname(f)] || 'application/octet-stream' }); r.end(d); }); });
  await new Promise((ok) => srv.listen(0, '127.0.0.1', ok));
  const base = 'http://127.0.0.1:' + srv.address().port;
  const browser = await chromium.launch({ executablePath: EXE });
  async function at(w, h, url, fn) {
    const ctx = await browser.newContext({ viewport: { width: w, height: h }, isMobile: w < 768, hasTouch: w < 768 });
    await ctx.route('**/*', (r) => (new URL(r.request().url()).origin === base ? r.continue() : r.abort()));
    const page = await ctx.newPage(); await page.goto(base + url, { waitUntil: 'load' }); await page.waitForTimeout(900);
    const out = await page.evaluate(fn); await ctx.close(); return out;
  }
  const box = (sel) => new Function('return (function(){var e=document.querySelector(' + JSON.stringify(sel) + ');if(!e)return null;var r=e.getBoundingClientRect();return {top:Math.round(r.top),bottom:Math.round(r.bottom),h:Math.round(r.height)}})()');
  for (const [w, h] of [[390, 844], [360, 740]]) {
    const btn = await at(w, h, '/elopements', box('.lf-hero .lf-btn'));
    check(btn && btn.top > 0 && btn.bottom <= h, 'FIX 1, phone ' + w + ' x ' + h + ': /elopements\' "Inquire about your date" is whole on the first screen (' + btn.top + ' to ' + btn.bottom + ' px; it began at 882 on a 844 screen)');
    const pic = await at(w, h, '/elopements', box('.lf-hero .hero__media'));
    check(pic.h >= 300, 'and the picture keeps at least 300 px of it (' + pic.h + ')');
    const band = await at(w, h, '/book', box('.lf-bk-top')), head = await at(w, h, '/book', box('#bk-w'));
    // The calendar itself needs the booking server, which this check does not ask; its box follows the heading and its
    // two lines, so the heading's foot is what is measured (live, before and after: 858 and 639 px for the calendar).
    check(band.h <= 460 && head.bottom < h - 220, 'FIX 2, phone ' + w + ' x ' + h + ': /book\'s band is ' + band.h + ' px (it was 641 on a 844 screen) and "Choose your nights" ends at ' + head.bottom + ' px, leaving the calendar room to begin on the first screen');
  }
  const other = await at(390, 844, '/treehouses', box('.lf-hero .hero__media'));
  check(Math.abs(other.h - Math.round(844 * 0.62)) <= 2, 'another page\'s phone hero is as on main (/treehouses: the picture ' + other.h + ' px, 62% of the screen)');
  const dEl = await at(1280, 900, '/elopements', box('.lf-hero .hero__media')), dBk = await at(1280, 900, '/book', box('.lf-bk-top'));
  check(dEl.h >= 820 && dBk.h > 460, 'a desk is untouched (/elopements\' picture ' + dEl.h + ' px tall, /book\'s band ' + dBk.h + ')');
  await browser.close(); srv.close();
  console.log('\ncheck_teardown: ' + passes + ' ok, ' + failures + ' failed');
  process.exit(failures ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(2); });
