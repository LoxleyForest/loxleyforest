#!/usr/bin/env node
/* /your-day's picker and the engine's staged read (branch dark/ladder-2027-pages), in a real browser.
   Run from the repo:  node scripts/site/check_ladder_days.js
   The engine is answered here with made-up days; nothing leaves this machine.
   OFF (the repo as committed): the page asks GET /v1/your-day/dates for a live package, as main's does.
   ON (a preview copy, LF_PREVIEW_LADDER=1): it lists The Crossing and The Vow at the staged prices and asks
   GET /v1/ladder/dates?package=<the staged key>; the engine's days show as open days on the calendar; the engine's
   ladder switch off (404) or an empty list reads as the approved "No open arrival days..." line, never as a fault;
   a real fault (500) still says so. */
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
function serve(root) {
  const srv = http.createServer((q, r) => { let p = decodeURIComponent(q.url.split(/[?#]/)[0]); let f = path.join(root, p); if (!path.extname(f) && fs.existsSync(f + '.html')) f += '.html';
    fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': T[path.extname(f)] || 'application/octet-stream' }); r.end(d); }); });
  return new Promise((ok) => srv.listen(0, '127.0.0.1', () => ok(srv)));
}
(async () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'lf-days-')), copy = path.join(tmp, 'site');
  const pc = spawnSync('sh', [path.join(__dirname, 'preview_copy.sh'), copy, 'LF_PREVIEW_LADDER=1'], { encoding: 'utf8' });
  check(pc.status === 0, 'the preview copy builds (LF_PREVIEW_LADDER=1)');
  if (pc.status !== 0) process.exit(1);
  const W = JSON.parse(/<script type="application\/json" id="lf-offer-words">([\s\S]*?)<\/script>/.exec(fs.readFileSync(path.join(copy, 'your-day.html'), 'utf8'))[1]);
  const off = await serve(ROOT), on = await serve(copy);
  const browser = await chromium.launch({ executablePath: EXE });
  const errors = [];
  async function open(srv, engine) {
    const base = 'http://127.0.0.1:' + srv.address().port;
    const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true });
    const rec = [], posts = [];
    await ctx.route('**/*', (route) => {
      const u = new URL(route.request().url());
      if (u.origin === base) return route.continue();
      if (u.hostname === 'book.loxleyforest.com') {
        const cors = { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': 'Content-Type' };
        if (/\/dates$/.test(u.pathname)) {
          rec.push(u.pathname + '?package=' + u.searchParams.get('package'));
          if (typeof engine === 'number') return route.fulfill({ status: engine, contentType: 'application/json', headers: cors, body: '{"error":"not found"}' });
          return route.fulfill({ status: 200, contentType: 'application/json', headers: cors, body: JSON.stringify(engine) });
        }
        if (u.pathname === '/v1/your-day' && route.request().method() === 'POST') { try { posts.push(JSON.parse(route.request().postData() || '{}')); } catch (e) {} }
        return route.fulfill({ status: route.request().method() === 'OPTIONS' ? 200 : 404, contentType: 'application/json', headers: cors, body: '{}' });
      }
      return route.fulfill({ status: 200, contentType: /\.js|gtm/.test(u.pathname) ? 'text/javascript' : 'text/plain', body: '' });
    });
    const page = await ctx.newPage(); page.on('pageerror', (e) => errors.push(String(e)));
    await page.goto(base + '/your-day', { waitUntil: 'load' }); await page.waitForTimeout(1800);
    const seen = await page.evaluate(() => ({ text: document.getElementById('eo').innerText.replace(/\s+/g, ' '),
      names: Array.prototype.map.call(document.querySelectorAll('.yd-pkg__name'), (n) => n.textContent),
      openDays: document.querySelectorAll('.yd-cal button:not([disabled])').length }));
    // One open day tapped: what the page asks the engine for that day.
    const day = await page.$('.yd-cal button:not([disabled])');
    if (day) { await day.click(); await page.waitForTimeout(700); }
    await ctx.close(); return { rec, seen, posts };
  }
  const days = { package: 'x', dates: [{ check_in: '2027-02-12', check_out: '2027-02-14' }, { check_in: '2027-02-19', check_out: '2027-02-21' }] };
  let r = await open(off, days);
  check(r.rec.length >= 1 && r.rec.every((x) => /^\/v1\/your-day\/dates\?package=the-(crossing|vow)$/.test(x)), 'OFF, as committed: the page asks the live read for a live package (' + r.rec[0] + ')');
  check(r.posts.length === 1 && !('ladder' in r.posts[0]) && Object.keys(r.posts[0]).sort().join() === 'check_in,package', 'OFF: a day tapped asks POST /v1/your-day with the package and the day and nothing else, as main does');
  r = await open(on, days);
  check(r.posts.length === 1 && r.posts[0].ladder === '2027' && /^the-(crossing|vow)$/.test(r.posts[0].package) && /^2027-02-1[29]$/.test(r.posts[0].check_in), 'ON: a day tapped asks POST /v1/your-day with ladder "2027" (' + JSON.stringify(r.posts[0] || null) + '), so the engine answers the 2027 ladder\'s money');
  check(r.seen.names.join('|') === 'The Crossing|The Vow', 'ON: the picker lists ' + r.seen.names.join(' and '));
  check(r.rec.length >= 1 && r.rec.every((x) => /^\/v1\/ladder\/dates\?package=the-(crossing|vow)$/.test(x)), 'and asks the engine\'s staged read (' + r.rec[0] + '), never the live one');
  check(r.seen.openDays >= 2 && r.seen.text.indexOf(W.yd_no_dates) < 0, 'the engine\'s days are open days on the calendar (' + r.seen.openDays + ' buttons)');
  r = await open(on, 404);
  check(r.seen.text.indexOf(W.yd_no_dates) >= 0 && r.seen.text.indexOf(W.failure) < 0, 'the engine\'s ladder switch off (404): the approved line, "' + W.yd_no_dates.slice(0, 44) + '...", and no word of a fault');
  r = await open(on, { package: 'the-crossing', dates: [] });
  check(r.seen.text.indexOf(W.yd_no_dates) >= 0 && r.seen.openDays === 0, 'an empty list: the same line');
  r = await open(on, 500);
  check(r.seen.text.indexOf(W.failure) >= 0, 'a real fault (500) still says "' + W.failure + '"');
  check(errors.length === 0, 'no script error' + (errors.length ? ': ' + errors[0] : ''));
  await browser.close(); off.close(); on.close(); fs.rmSync(tmp, { recursive: true, force: true });
  console.log('\ncheck_ladder_days: ' + passes + ' ok, ' + failures + ' failed');
  process.exit(failures ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(2); });
