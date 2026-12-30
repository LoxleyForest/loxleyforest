#!/usr/bin/env node
/* Checks the calendar's fallback sentence (js/gatehouse.js fallback()) in a real browser, on a local
   copy of the site, and the raw HTML of every page.

   Run from the repo:  node scripts/site/check_fallback.js
   Needs playwright-core (scripts/logo/node_modules has it; or set PLAYWRIGHT_CORE) and the Chromium
   at ~/.cache/ms-playwright/chromium-1243 (never "playwright install").

   The fault it answers (the Chief's route of 2026-12-20): the sentence "Our booking calendar isn't
   answering just now..." shipped in a hidden block in the HTML of /book, /, /treehouses and
   /experiences. A reader that does not run the page (an AI assistant, a crawler) read it as live
   text, and one told a person the calendar was broken while it was working.

   It proves two things.
   1. Unrun, no page says it: no root .html file holds "isn't answering", and the fallback block on
      the four calendar pages ships empty and hidden.
   2. Run, a guest still gets it: with the booking server refused, and again with it answering 500,
      at 390 and at 1280 wide, each of the four pages hides the calendar and shows the sentence and
      its links exactly as the pages carried them until that day (EXPECT below is that HTML, to the
      letter). With the server answering, the block stays hidden and empty.

   Nothing leaves this machine: the booking server is answered here, every other outside request is
   refused. */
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
const TYPES = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.webp': 'image/webp',
  '.png': 'image/png', '.jpg': 'image/jpeg', '.json': 'application/json', '.woff2': 'font/woff2' };

// The words and links as the pages carried them in their own HTML until 2026-12-20. Never to change here.
const ON_BOOK = '<p>Our booking calendar isn\'t answering just now. Nothing is lost: <a href="#inquiry">send us your dates</a> and we\'ll write back within two hours, or call or text <a href="tel:+17065024823">706-502-4823</a>.</p>';
const ELSEWHERE = '<p>Our booking calendar isn\'t answering just now. <a href="/book#inquiry">Send us your dates</a> and we\'ll write back within two hours, or call or text <a href="tel:+17065024823">706-502-4823</a>.</p>';
const PAGES = [
  { url: '/book', file: 'book.html', id: 'gh-down', expect: ON_BOOK },
  { url: '/', file: 'index.html', id: 'gh-fallback', expect: ELSEWHERE },
  { url: '/treehouses', file: 'treehouses.html', id: 'gh-fallback', expect: ELSEWHERE },
  { url: '/experiences', file: 'experiences.html', id: 'gh-fallback', expect: ELSEWHERE },
];

function serve() {
  const srv = http.createServer((req, res) => {
    let p = decodeURIComponent(req.url.split(/[?#]/)[0]);
    if (p === '/') p = '/index.html';
    let f = path.join(ROOT, p);
    if (!f.startsWith(ROOT)) { res.writeHead(403); return res.end(); }
    if (!path.extname(f) && fs.existsSync(f + '.html')) f += '.html';
    fs.readFile(f, (err, data) => {
      if (err) { res.writeHead(404, { 'Content-Type': 'text/html' }); return res.end('<!doctype html><title>404</title>'); }
      res.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' });
      res.end(data);
    });
  });
  return new Promise((ok) => srv.listen(0, '127.0.0.1', () => ok(srv)));
}

function day(n) { const d = new Date(); d.setHours(12, 0, 0, 0); d.setDate(d.getDate() + n); return d.toISOString().slice(0, 10); }
function nights() { const out = []; for (let i = 1; i <= 120; i++) out.push({ night: day(i), rate_cents: 39900, min_stay: 1 }); return { nights: out }; }

let passes = 0, failures = 0;
function check(ok, what) { if (ok) { passes++; console.log('  ok   ' + what); } else { failures++; console.log('  FAIL ' + what); } }

async function main() {
  console.log('Unrun: the raw HTML');
  const all = fs.readdirSync(ROOT).filter((f) => f.endsWith('.html'));
  const saying = all.filter((f) => /isn['’]t answering|isn&#39;t answering|isn&rsquo;t answering/i.test(fs.readFileSync(path.join(ROOT, f), 'utf8')));
  check(all.length > 20 && saying.length === 0, 'none of the ' + all.length + ' pages holds "isn\'t answering" in its HTML' + (saying.length ? ' (found in ' + saying.join(', ') + ')' : ''));
  for (const pg of PAGES) {
    const html = fs.readFileSync(path.join(ROOT, pg.file), 'utf8');
    const m = html.match(new RegExp('<div id="' + pg.id + '"([^>]*)>([\\s\\S]*?)</div>'));
    check(!!m && /\bhidden\b/.test(m[1]) && m[2] === '', pg.file + ': #' + pg.id + ' ships hidden and empty');
    check(html.indexOf('data-fallback="#' + pg.id + '"') > 0, pg.file + ': the calendar still names #' + pg.id + ' as its fallback');
  }

  const srv = await serve();
  const base = 'http://127.0.0.1:' + srv.address().port;
  const browser = await chromium.launch({ executablePath: EXE });

  // engine: 'refused' (no answer at all), '500' (answers, broken), 'up' (answers with nights).
  async function open(pg, engine, desk) {
    const ctx = await browser.newContext(desk ? { viewport: { width: 1280, height: 900 } }
      : { viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, deviceScaleFactor: 2 });
    const errors = [];
    await ctx.route('**/*', async (route) => {
      const u = new URL(route.request().url());
      if (u.origin === base) return route.continue();
      if (u.hostname === 'book.loxleyforest.com') {
        if (u.pathname === '/v1/funnel') return route.fulfill({ status: 204, body: '' });
        if (engine === 'refused') return route.abort('connectionrefused');
        const cors = { 'Access-Control-Allow-Origin': '*' };
        if (engine === '500') return route.fulfill({ status: 500, contentType: 'application/json', headers: cors, body: '{"error":"down"}' });
        if (u.pathname === '/v1/availability') return route.fulfill({ status: 200, contentType: 'application/json', headers: cors, body: JSON.stringify(nights()) });
        return route.fulfill({ status: 404, headers: cors, body: '{}' });
      }
      return route.abort();
    });
    const page = await ctx.newPage();
    page.on('pageerror', (e) => errors.push(String(e)));
    await page.goto(base + pg.url, { waitUntil: 'load' });
    if (engine === 'up') await page.waitForSelector('.gh-calendar .gh-day', { timeout: 15000 });
    else await page.waitForFunction((id) => { const e = document.getElementById(id); return e && !e.hidden; }, pg.id, { timeout: 30000 }).catch(() => {});
    const seen = await page.evaluate((id) => {
      const fb = document.getElementById(id), root = document.getElementById('gatehouse');
      const b = fb.getBoundingClientRect(), cs = getComputedStyle(fb);
      return { hidden: fb.hidden, html: fb.innerHTML.trim(), kids: fb.children.length, shown: cs.display !== 'none' && b.width > 0 && b.height > 0,
        cls: fb.className, rootHidden: root.hidden, rootShown: getComputedStyle(root).display !== 'none',
        links: Array.prototype.map.call(fb.querySelectorAll('a'), (a) => a.getAttribute('href') + ' ' + (a.getBoundingClientRect().height > 0)) };
    }, pg.id);
    await ctx.close();
    return { seen, errors };
  }

  for (const engine of ['refused', '500']) {
    for (const desk of [false, true]) {
      console.log('Run, the booking server ' + (engine === 'refused' ? 'refused' : 'answering 500') + ', ' + (desk ? '1280' : '390') + ' wide');
      for (const pg of PAGES) {
        const { seen, errors } = await open(pg, engine, desk);
        check(!seen.hidden && seen.shown, pg.url + ': the fallback is on screen');
        check(seen.html === pg.expect && seen.kids === 1, pg.url + ': its sentence and links are the page\'s own of before, to the letter' + (seen.html === pg.expect ? '' : ' (got ' + seen.html + ')'));
        check(seen.links.length === 2 && seen.links.every((l) => / true$/.test(l)) && seen.links[1] === 'tel:+17065024823 true'
          && seen.links[0] === (pg.url === '/book' ? '#inquiry' : '/book#inquiry') + ' true', pg.url + ': both links are there, laid out, and go where they went (' + seen.links.join(', ') + ')');
        check(seen.cls === 'lf-book__alt' && seen.rootHidden && !seen.rootShown, pg.url + ': the calendar box is put away and the block keeps its style');
        check(errors.length === 0, pg.url + ': no script error' + (errors.length ? ' (' + errors[0] + ')' : ''));
      }
    }
  }

  console.log('Run, the booking server answering');
  for (const desk of [false, true]) {
    for (const pg of PAGES) {
      const { seen, errors } = await open(pg, 'up', desk);
      check(seen.hidden && !seen.shown && seen.html === '' && seen.rootShown && errors.length === 0,
        pg.url + ' at ' + (desk ? '1280' : '390') + ': the calendar draws, the fallback stays hidden and empty');
    }
  }

  await browser.close();
  srv.close();
  console.log('\n' + passes + ' passed, ' + failures + ' failed');
  process.exit(failures ? 1 : 0);
}
main().catch((e) => { console.error(e); process.exit(2); });
