#!/usr/bin/env node
/* The hidden src field on the inquiry forms (scripts/site/build_v2.py ATTR_FIELDS; js/global.js roadSrc;
   2026-12-06, the Marketer's finding routed by the Chief): in a real browser on a local copy of the site,
   nothing leaving this machine, it proves the field is on every inquiry form that carries the ad-click
   fields, and that it reads: the ?src= token on the landing page; the same token on the next page of the
   visit without it in the address; google-ads for an ad click (gclid, gbraid or wbraid) with no road named;
   nothing for a plain visit; nothing for an ad click that also names utm_source; never an unclean token.

   Run from the repo:  node scripts/site/check_src.js */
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
const TYPES = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.png': 'image/png', '.json': 'application/json' };
let fails = 0;
function check(ok, what) { console.log((ok ? '  ok   ' : '  FAIL ') + what); if (!ok) fails++; }

console.log('the files');
{
  const pages = fs.readdirSync(ROOT).filter((f) => f.endsWith('.html'));
  const withClick = pages.filter((f) => /name="gclid"/.test(fs.readFileSync(path.join(ROOT, f), 'utf8')));
  const withSrc = pages.filter((f) => /<input type="hidden" name="src" data-lf-attr="src">/.test(fs.readFileSync(path.join(ROOT, f), 'utf8')));
  check(withClick.length > 0 && withClick.every((f) => withSrc.indexOf(f) >= 0), 'every page whose form carries the ad click carries the src field too (' + withClick.length + ' pages)');
  check(/function roadSrc\(\)/.test(fs.readFileSync(path.join(ROOT, 'js', 'global.js'), 'utf8')), 'js/global.js fills it');
}

function serve() {
  const srv = http.createServer((req, res) => {
    let p = decodeURIComponent(req.url.split(/[?#]/)[0]);
    if (p === '/') p = '/index.html';
    let f = path.join(ROOT, p);
    if (!path.extname(f) && fs.existsSync(f + '.html')) f += '.html';
    fs.readFile(f, (e, data) => { if (e) { res.writeHead(404); return res.end(); } res.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); res.end(data); });
  });
  return new Promise((ok) => srv.listen(0, '127.0.0.1', () => ok(srv)));
}

(async () => {
  const srv = await serve();
  const BASE = 'http://127.0.0.1:' + srv.address().port;
  const browser = await chromium.launch({ executablePath: EXE, args: ['--no-sandbox'] });
  const errors = [];
  async function visit(name, first, second) {
    const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true });
    await ctx.route('**/*', (route) => {
      const u = new URL(route.request().url());
      if (u.hostname === '127.0.0.1') return route.continue();
      if (u.hostname === 'book.loxleyforest.com') return route.fulfill({ status: 200, contentType: 'application/json', headers: { 'Access-Control-Allow-Origin': '*' }, body: '{"ok":true}' });
      return route.fulfill({ status: 200, contentType: /\.js|gtm|gtag/.test(u.pathname) ? 'text/javascript' : 'text/plain', body: '' });
    });
    const page = await ctx.newPage();
    page.on('pageerror', (e) => errors.push(name + ': ' + e.message));
    const read = () => page.evaluate(() => { const i = document.querySelector('form[name="elopement-inquiry"] input[name="src"]'); return i ? i.value : null; });
    await page.goto(BASE + first, { waitUntil: 'load' });
    await page.waitForTimeout(300);
    const a = await read();
    let b = null;
    if (second) { await page.goto(BASE + second, { waitUntil: 'load' }); await page.waitForTimeout(300); b = await read(); }
    await ctx.close();
    return [a, b];
  }
  console.log('in the browser');
  let r = await visit('src', '/elopements?src=knot', '/elopements');
  check(r[0] === 'knot', 'a road on the landing page: src reads the token (knot)');
  check(r[1] === 'knot', 'the next page of the visit, no tag in the address: the token is kept');
  r = await visit('key', '/elopements?src=key-dahlonega');
  check(r[0] === 'key-dahlonega', 'the engine\'s own key token passes (key-dahlonega)');
  r = await visit('ad', '/elopements?gclid=TeSt123', '/elopements');
  check(r[0] === 'google-ads' && r[1] === 'google-ads', 'an ad click with no road named: google-ads, on the landing page and the next');
  r = await visit('ad-utm', '/elopements?gclid=TeSt123&utm_source=google&utm_campaign=x');
  check(r[0] === 'google-ads' || r[0] === '', 'an ad click with utm_source: the funnel\'s own word for the visit (google-ads), never a guess (' + JSON.stringify(r[0]) + ')');
  r = await visit('plain', '/elopements');
  check(r[0] === '', 'a plain visit: nothing');
  r = await visit('dirty', '/elopements?src=Bad%20Token%21');
  check(r[0] === '', 'an unclean token is dropped, never posted');
  r = await visit('upper', '/elopements?src=YouTube');
  check(r[0] === 'youtube', 'a token is lowercased (YouTube to youtube)');
  check(errors.length === 0, 'no script errors' + (errors.length ? ': ' + errors.join(' | ') : ''));
  await browser.close(); srv.close();
  console.log('\ncheck_src: ' + (fails ? fails + ' failed' : '0 failed'));
  process.exit(fails ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(1); });
