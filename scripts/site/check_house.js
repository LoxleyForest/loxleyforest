#!/usr/bin/env node
/* The house's own walks, kept out of the funnel counts (js/funnel.js, 2026-12-07; the Chief's route on
   the Forge's spec, loxley-rescue 1802ad0: the CEO's check of /book that morning added four fake date
   picks and four fake checkout starts to the day). In a real browser on a local copy of the site,
   nothing leaving this machine, it proves: a page opened with ?house=1 sends house: 1 on its own page
   beacon and on every beacon after it in that browser, the booking calendar's included; a plain visit
   sends no house field at all; ?house=0 clears the mark and the beacons after it carry none; any other
   value sets nothing; and every beacon on the site leaves through the one door that adds the mark.

   Run from the repo:  node scripts/site/check_house.js */
'use strict';
const http = require('http');
const fs = require('fs');
const path = require('path');

let chromium;
for (const p of [process.env.PLAYWRIGHT_CORE, path.join(__dirname, '..', 'logo', 'node_modules', 'playwright-core'), 'playwright-core']) {
  if (!p) continue;
  try { chromium = require(p).chromium; break; } catch (e) {}
}
if (!chromium) { console.error('playwright-core not found (set PLAYWRIGHT_CORE)'); process.exit(2); }
const ROOT = path.resolve(__dirname, '..', '..');
const EXE = process.env.CHROME || path.join(process.env.HOME, '.cache/ms-playwright/chromium-1243/chrome-linux64/chrome');
const TYPES = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.png': 'image/png', '.json': 'application/json', '.woff2': 'font/woff2' };
let fails = 0;
function check(ok, what) { console.log((ok ? '  ok   ' : '  FAIL ') + what); if (!ok) fails++; }

console.log('the files');
{
  const funnel = fs.readFileSync(path.join(ROOT, 'js', 'funnel.js'), 'utf8');
  check(/var FIELDS = \[[^\]]*'house'[^\]]*\]/.test(funnel), 'js/funnel.js: the scrub lets house through');
  check(/localStorage\.setItem\('lf_house', '1'\)/.test(funnel) && /localStorage\.removeItem\('lf_house'\)/.test(funnel), 'js/funnel.js: ?house=1 sets lf_house, ?house=0 clears it');
  const posters = fs.readdirSync(path.join(ROOT, 'js')).filter((f) => f.endsWith('.js') && /\/v1\/funnel/.test(fs.readFileSync(path.join(ROOT, 'js', f), 'utf8')));
  check(posters.length === 1 && posters[0] === 'funnel.js', 'every beacon leaves through js/funnel.js send, the one door that adds the mark (' + posters.join(', ') + ')');
  check(/window\.lfFunnel\.send\(API, body\)/.test(fs.readFileSync(path.join(ROOT, 'js', 'gatehouse.js'), 'utf8')), 'js/gatehouse.js beacon() goes through it');
}

function serve() {
  const srv = http.createServer((req, res) => {
    let p = decodeURIComponent(req.url.split(/[?#]/)[0]);
    if (p === '/') p = '/index.html';
    let f = path.join(ROOT, p);
    if (!f.startsWith(ROOT)) { res.writeHead(403); return res.end(); }
    if (!path.extname(f) && fs.existsSync(f + '.html')) f += '.html';
    fs.readFile(f, (e, data) => { if (e) { res.writeHead(404); return res.end(); } res.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); res.end(data); });
  });
  return new Promise((ok) => srv.listen(0, '127.0.0.1', () => ok(srv)));
}

// A made-up calendar for /book, so the booking page boots and sends its view step.
function day(n) { const d = new Date(); d.setHours(12, 0, 0, 0); d.setDate(d.getDate() + n); return d.toISOString().slice(0, 10); }
function nights() {
  const out = [];
  for (let i = 1; i <= 60; i++) out.push({ night: day(i), rate_cents: 39900, min_stay: 1 });
  return { nights: out };
}

(async () => {
  const srv = await serve();
  const BASE = 'http://127.0.0.1:' + srv.address().port;
  const browser = await chromium.launch({ executablePath: EXE, args: ['--no-sandbox'] });
  const errors = [];

  async function context(name) {
    const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true });
    ctx.beacons = [];
    await ctx.route('**/*', (route) => {
      const req = route.request(); const u = new URL(req.url());
      if (u.hostname === '127.0.0.1') return route.continue();
      if (u.hostname === 'book.loxleyforest.com') {
        const json = (x) => route.fulfill({ status: 200, contentType: 'application/json', headers: { 'Access-Control-Allow-Origin': '*' }, body: JSON.stringify(x) });
        if (u.pathname === '/v1/funnel') { try { ctx.beacons.push(JSON.parse(req.postData() || '{}')); } catch (e) {} return route.fulfill({ status: 204, body: '' }); }
        if (u.pathname === '/v1/availability') return json(nights());
        return route.fulfill({ status: 404, headers: { 'Access-Control-Allow-Origin': '*' }, body: '{}' });
      }
      return route.fulfill({ status: 200, contentType: /\.js|gtm|gtag/.test(u.pathname) ? 'text/javascript' : 'text/plain', body: '' });
    });
    const page = await ctx.newPage();
    page.on('pageerror', (e) => errors.push(name + ': ' + e.message));
    return { ctx, page };
  }
  async function open(page, where, book) {
    await page.goto(BASE + where, { waitUntil: 'load' });
    if (book) await page.waitForSelector('#gatehouse:not(.gh-loading)', { timeout: 15000 });
    await page.waitForTimeout(400);
  }
  const pageBeacons = (ctx) => ctx.beacons.filter((b) => b.step === 'page');
  const last = (ctx, step) => ctx.beacons.filter((b) => b.step === step).pop();
  const mark = (page) => page.evaluate(() => { try { return localStorage.getItem('lf_house'); } catch (e) { return 'unreadable'; } });
  const hasHouse = (b) => !!b && Object.prototype.hasOwnProperty.call(b, 'house');

  console.log('in the browser');
  // A guest's browser: never a house field.
  let c = await context('guest');
  await open(c.page, '/elopements');
  let b = last(c.ctx, 'page');
  check(!!b && b.path === '/elopements' && !hasHouse(b), 'a plain visit: the page beacon carries no house field at all');
  check((await mark(c.page)) === null, 'a plain visit sets no mark');
  await open(c.page, '/book', true);
  b = last(c.ctx, 'view');
  check(!!b && !hasHouse(b), 'a plain visit on /book: the calendar\'s view step carries no house field');
  await c.ctx.close();

  // The house's own walk: ?house=1 once, then every beacon after it.
  c = await context('house');
  await open(c.page, '/elopements?house=1');
  check((await mark(c.page)) === '1', '?house=1 on any page sets lf_house to "1" in that browser');
  b = last(c.ctx, 'page');
  check(!!b && b.house === 1, 'the page opened with ?house=1 sends house: 1 on its own page beacon (' + JSON.stringify(b && b.house) + ')');
  await open(c.page, '/treehouses');
  b = last(c.ctx, 'page');
  check(!!b && b.path === '/treehouses' && b.house === 1, 'the next page, nothing in the address: house: 1 still (the mark is the browser\'s, not the visit\'s)');
  await open(c.page, '/book', true);
  b = last(c.ctx, 'view');
  check(!!b && b.house === 1, 'on /book the calendar\'s own beacon (view) carries house: 1 through js/gatehouse.js beacon()');
  check(c.ctx.beacons.length > 0 && c.ctx.beacons.every((x) => x.house === 1), 'every beacon of the walk carries it (' + c.ctx.beacons.length + ' beacons)');
  // A fresh tab of the same browser, no address param: the mark holds (localStorage, not sessionStorage).
  const tab = await c.ctx.newPage();
  tab.on('pageerror', (e) => errors.push('tab: ' + e.message));
  await tab.goto(BASE + '/faq', { waitUntil: 'load' });
  await tab.waitForTimeout(400);
  b = last(c.ctx, 'page');
  check(!!b && b.path === '/faq' && b.house === 1, 'a new tab in the same browser: still the house');
  await tab.close();
  // ?house=0 clears it, from that page on.
  await open(c.page, '/elopements?house=0');
  check((await mark(c.page)) === null, '?house=0 clears the mark');
  b = last(c.ctx, 'page');
  check(!!b && b.path === '/elopements' && !hasHouse(b), 'the page opened with ?house=0 sends no house field');
  await open(c.page, '/treehouses');
  b = last(c.ctx, 'page');
  check(!!b && !hasHouse(b), 'and the pages after it send none: the browser counts as a guest again');
  await c.ctx.close();

  // Anything but 1 or 0 changes nothing.
  c = await context('other');
  await open(c.page, '/elopements?house=yes');
  check((await mark(c.page)) === null && !hasHouse(last(c.ctx, 'page')), '?house=yes sets nothing and sends nothing: a guest');
  await open(c.page, '/elopements?house=1');
  await open(c.page, '/elopements?house=true');
  check((await mark(c.page)) === '1' && last(c.ctx, 'page').house === 1, '?house=true after ?house=1 neither sets nor clears: the mark stands');
  await c.ctx.close();

  // The field never takes a value other than 1: a caller's own word is scrubbed like any other field.
  c = await context('scrub');
  await open(c.page, '/elopements');
  const sent = await c.page.evaluate(() => JSON.stringify(window.lfFunnel.scrub({ visit: 'v', step: 'page', house: 'yes=1' })));
  check(sent === '{"visit":"v","step":"page"}', 'the scrub drops a house value shaped like a key, as it drops any other (' + sent + ')');
  await c.ctx.close();

  check(errors.length === 0, 'no script errors' + (errors.length ? ': ' + errors.join(' | ') : ''));
  await browser.close(); srv.close();
  console.log('\ncheck_house: ' + (fails ? fails + ' failed' : '0 failed'));
  process.exit(fails ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(1); });
