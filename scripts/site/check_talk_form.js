#!/usr/bin/env node
/* Checks that the talk card (js/talk.js) keeps off the page's inquiry form (2027-01-01), in a real browser, on a local
   copy of the site: /elopements, /proposals and /book, the real pages, at 360, 390, 768 and 1280 wide.

   Run from the repo:  node scripts/site/check_talk_form.js        (about a minute; the four widths run side by side)
   Needs playwright-core (scripts/logo/node_modules has it; or set PLAYWRIGHT_CORE) and the Chromium at
   ~/.cache/ms-playwright/chromium-1243 (never "playwright install").
   SITE=<dir> reads another copy of the site: on the site as it was before the change, this goes red.

   Nothing leaves this machine: the booking API is answered here with made-up nights and a made-up quote, and every other
   outside request but the fonts gets an empty answer. Time runs on Playwright's clock. Nothing is ever submitted. */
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

const ROOT = path.resolve(process.env.SITE || path.join(__dirname, '..', '..'));
const EXE = process.env.CHROME || path.join(process.env.HOME, '.cache/ms-playwright/chromium-1243/chrome-linux64/chrome');
const TYPES = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.png': 'image/png', '.jpg': 'image/jpeg', '.woff2': 'font/woff2' };
const FORM = 'main form[name$="-inquiry"]';
// The waits are cut short here (45 s, 30 s and 90 s to 5, 4 and 9) so the check is quick; check_talk.js holds the real ones.
const SHORT = [[/after: 45,/g, 'after: 5,'], [/var TOTAL_WAIT = 30;/g, 'var TOTAL_WAIT = 4;'], [/var PAY_IDLE = 90;/g, 'var PAY_IDLE = 9;']];
const shorten = (src) => SHORT.reduce((s, [a, b]) => { if (!s.match(a)) throw new Error('check_talk_form: a wait in js/talk.js moved: ' + a); return s.replace(a, b); }, src);
const TALK = shorten(fs.readFileSync(path.join(ROOT, 'js', 'talk.js'), 'utf8'));
// js/talk.js as it was before this change: /book's email card must behave as it did there.
const WAS = shorten(require('child_process').execFileSync('git', ['-C', __dirname, 'show', '75e5c1a:js/talk.js'], { encoding: 'utf8' }));
const SIZES = [[360, 740], [390, 844], [768, 1024], [1280, 800]];

function day(n) { const d = new Date(); d.setDate(d.getDate() + n); return d.toISOString().slice(0, 10); }
const CI = day(14), CO = day(16), DATES = `?checkIn=${CI}&checkOut=${CO}`;
const NIGHTS = { nights: Array.from({ length: 150 }, (_, i) => ({ night: day(i + 1), rate_cents: 39900, min_stay: 2 })) };
const QUOTE = { quote: { nights: 2, total_cents: 98765, lines: [{ label: '2 nights', cents: 79800 }, { label: 'Cleaning and taxes', cents: 18965 }] },
  modes: ['deposit', 'full'], promise: { retainer_pct: 25, balance_days: 30 },
  plans: { deposit: [{ amount_cents: 24691 }, { amount_cents: 74074, due_on: day(14) }], full: [{ amount_cents: 98765 }] } };

let passes = 0, failures = 0;

function serve() {
  const srv = http.createServer((req, res) => {
    let f = path.join(ROOT, decodeURIComponent(req.url.split(/[?#]/)[0]));
    if (!f.startsWith(ROOT)) { res.writeHead(403); return res.end(); }
    if (!path.extname(f)) f += '.html';
    fs.readFile(f, (err, data) => { res.writeHead(err ? 404 : 200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); res.end(err ? '' : data); });
  });
  return new Promise((ok) => srv.listen(0, '127.0.0.1', () => ok(srv)));
}

async function width(browser, BASE, w, h) {
  const lines = [];
  const check = (ok, what) => { if (ok) passes++; else failures++; lines.push((ok ? '  ok   ' : '  FAIL ') + w + ' ' + what); };
  const touch = w < 1000;

  async function open(url, opts) {
    opts = opts || {};
    const ctx = await browser.newContext({ viewport: { width: w, height: h }, isMobile: touch, hasTouch: touch, reducedMotion: opts.reduced ? 'reduce' : 'no-preference' });
    const beacons = [];
    await ctx.route('**/*', (route) => {
      const u = new URL(route.request().url());
      if (u.hostname === '127.0.0.1' && u.pathname === '/js/talk.js') return route.fulfill({ contentType: 'text/javascript', body: opts.was ? WAS : TALK });
      if (u.hostname === '127.0.0.1' || /^fonts\.(googleapis|gstatic)\.com$/.test(u.hostname)) return route.continue();
      if (u.hostname === 'book.loxleyforest.com') {
        const json = (o, s) => route.fulfill({ status: s || 200, contentType: 'application/json', headers: { 'Access-Control-Allow-Origin': '*' }, body: JSON.stringify(o) });
        if (u.pathname === '/v1/funnel') { try { beacons.push(JSON.parse(route.request().postData() || '{}').step); } catch (e) {} return json({ ok: true }); }
        if (opts.down) return route.abort('failed');
        if (u.pathname === '/v1/availability') return json(NIGHTS);
        if (u.pathname === '/v1/quote') return json(QUOTE);
        if (u.pathname === '/v1/agreement') return json({ version: 'check', text: '# The stay agreement\n\nMade up for the check.\n' });
        if (/\/dates$/.test(u.pathname)) return json({ dates: [] });
        return json({ error: 'not found' }, 404);
      }
      return route.fulfill({ status: 200, contentType: /\.js|gtm|gtag/.test(u.pathname) ? 'text/javascript' : 'text/plain', body: '' });
    });
    const page = await ctx.newPage();
    page.on('pageerror', (e) => check(false, url + ': script error: ' + e.message));
    await page.clock.install();
    await page.goto(BASE + url);
    await page.evaluate(() => document.fonts.ready.then(() => 0)); await page.waitForTimeout(300);   // the page's own height, settled
    await page.waitForFunction((F) => { const n = document.querySelector(F).closest('.lf-rise'); return !n || !n.getAnimations().length; }, FORM, { polling: 50 });   // and its fade-in's start
    return { ctx, page, beacons };
  }
  const state = (page) => page.evaluate((F) => {
    const c = document.getElementById('lf-talk'), f = document.querySelector(F).getBoundingClientRect();
    const up = !!c && c.isConnected && c.classList.contains('is-in');
    const r = up && c.getBoundingClientRect();
    return { up, inline: up && c.classList.contains('is-inline'), form: f.height > 0 && f.bottom > 0 && f.top < innerHeight,
      over: up && r.left < f.right && r.right > f.left && r.top < f.bottom && r.bottom > f.top };
  }, FORM);
  // Scrolls so the form's top edge (edge 'top') or its bottom edge ('bottom') sits y px down the screen.
  async function put(page, edge, y) {
    await page.evaluate(([F, edge, y]) => window.scrollTo({ top: document.querySelector(F).getBoundingClientRect()[edge] + scrollY - y, behavior: 'instant' }), [FORM, edge, y]);
    await page.waitForTimeout(60); await page.clock.runFor(60);
  }
  async function rest(page, ms) { await page.clock.runFor(ms); await page.waitForTimeout(60); }
  const up = async (page) => (await state(page)).up;

  for (const url of ['/elopements', '/proposals']) {
    { // The form on screen: due or not, the card does not rise; off screen, it does, once.
      const { ctx, page, beacons } = await open(url);
      await put(page, 'top', h - 2);
      await rest(page, 8000);
      let s = await state(page);
      check(s.form && !s.up, url + ': 2 px of the form showing at the foot of the screen well past the wait: no card');
      await put(page, 'top', h + 10); await rest(page, 2000);
      check(!(await up(page)), url + ': the form a hair below the screen, where its fade-in will lift it into view: no card');
      await put(page, 'top', 120); await rest(page, 3000);
      s = await state(page);
      check(s.form && !s.up, url + ': the form filling the screen: no card');
      await put(page, 'bottom', 2); await rest(page, 5000);
      s = await state(page);
      if (s.form) check(!s.up, url + ': the form nearly passed: no card');
      check(!beacons.includes('card_shown'), url + ': nothing counted as shown');
      await put(page, 'top', h + 300); await rest(page, 2500);
      s = await state(page);
      check(!s.form && s.up, url + ': scrolled off the form: the card may still rise');
      await ctx.close();
    }
    { // Up already: every scroll down to the form and through it.
      const { ctx, page, beacons } = await open(url);
      await rest(page, 6500);
      check(await up(page), url + ': the card rises on time away from the form, as before');
      await put(page, 'top', h + 200);
      const before = await state(page);
      check(before.up && !before.form, url + ': still up with the form just below the screen');
      let over = 0, late = 0;
      for (let y = h + 160; y > 60; y -= 60) { await put(page, 'top', y); const s = await state(page); if (s.over) over++; if (s.form && s.up) late++; }
      check(!over && !late, url + ': the form comes into view: the card steps away by itself, never over the form');
      await rest(page, 500); await page.waitForTimeout(450);
      check(!(await page.$('#lf-talk')), url + ': and is gone from the page');
      await put(page, 'top', 110);
      const hidden = await page.evaluate((F) => [...document.querySelectorAll(F + ' input, ' + F + ' select, ' + F + ' textarea, ' + F + ' button')].filter((n) => {
        const r = n.getBoundingClientRect(), x = r.left + r.width / 2, y = r.top + r.height / 2;
        if (!r.width || r.width < 20 || y < 110 || y > innerHeight - 4 || getComputedStyle(n).visibility === 'hidden') return false;
        const hit = document.elementFromPoint(x, y); return !hit || !(n.contains(hit) || hit.contains(n));
      }).map((n) => n.name || n.type), FORM);
      check(!hidden.length, url + ': every field on the screen can be tapped' + (hidden.length ? ' (not: ' + hidden.join(', ') + ')' : ''));
      await put(page, 'top', h + 400); await rest(page, 12000);
      check(!(await up(page)), url + ': back up the page, twice the wait: not again (once a visit)');
      check(beacons.filter((x) => x === 'card_shown').length === 1, url + ': counted as shown once');
      await ctx.close();
    }
    { // The form comes into view with no scroll: the page above it grows shorter.
      const { ctx, page } = await open(url, { reduced: true });
      await rest(page, 6500);
      const was = await up(page);
      await page.evaluate((F) => { let n = document.querySelector(F); while (n.parentElement.tagName !== 'BODY') { for (const s of n.parentElement.children) if (s !== n) s.style.display = 'none'; n = n.parentElement; } }, FORM);
      await page.waitForTimeout(300); await rest(page, 600); await page.waitForTimeout(100);
      const s = await state(page);
      check(was && s.form && !s.up, url + ': the form moved into view without a scroll: the card steps away (reduced motion)');
      await ctx.close();
    }
    { // In the form, and writing in it, with the form scrolled off.
      const { ctx, page } = await open(url);
      await put(page, 'top', 120);
      await page.evaluate((F) => { const b = document.querySelector(F + ' button[type="submit"]'); b.focus({ preventScroll: true }); }, FORM);
      await put(page, 'top', h + 300); await rest(page, 8000);
      check(!(await up(page)), url + ': the visitor is in the form, scrolled off it: no card');
      await page.evaluate((F) => { const i = document.querySelector(F + ' input[type="text"], ' + F + ' input[type="email"]'); i.focus({ preventScroll: true }); }, FORM);
      await page.keyboard.type('S'); await page.evaluate(() => document.activeElement.blur());
      await put(page, 'top', h + 300); await rest(page, 12000);
      check(!(await up(page)), url + ': one letter written, then twice the wait elsewhere on the page: no card');
      await ctx.close();
    }
    if (!touch) { // The pointer leaving by the top, with the form on screen and then off it.
      const { ctx, page } = await open(url);
      await rest(page, 6000); await put(page, 'top', 200);
      const leave = async () => { await page.mouse.move(640, 300); await page.mouse.move(640, 100, { steps: 3 }); await page.mouse.move(640, -10, { steps: 3 }); await rest(page, 100); };
      await leave();
      check(!(await up(page)), url + ': the pointer leaves by the top while the form is on screen: no card');
      await ctx.close();
    }
  }

  { // /book, choosing dates: the email card, set into the quote card, is as it was before this change, step for step.
    // One walk, taken with the script as it was and as it is; what the visitor sees at each step, and what is counted.
    const walk = async (was, wrote) => {
      const { ctx, page, beacons } = await open('/book' + DATES, { was });
      await page.waitForSelector('#gatehouse .gh-summary .gh-cta');
      const log = [];
      const note = async (what) => log.push(what + ' ' + JSON.stringify(await page.evaluate((F) => {
        const c = document.getElementById('lf-talk'), f = document.querySelector(F).getBoundingClientRect();
        return { form: f.bottom > 0 && f.top < innerHeight, up: !!c && c.isConnected && c.classList.contains('is-in'), inline: !!c && c.classList.contains('is-inline'),
          inQuote: !!c && !!c.closest('#gatehouse .gh-summary .gh-talk-slot'), email: !!c && !!c.querySelector('#lf-talk-email'), words: c && c.textContent,
          box: c && [Math.round(c.getBoundingClientRect().width), Math.round(c.getBoundingClientRect().height)], cards: document.querySelectorAll('#lf-talk').length };
      }, FORM)));
      await put(page, 'top', 120);
      if (wrote) {
        await page.evaluate((F) => document.querySelector(F + ' input[type="text"], ' + F + ' input[type="email"]').focus({ preventScroll: true }), FORM);
        await page.keyboard.type('S'); await rest(page, 7000); await note('writing in the form, past the wait');
        await page.evaluate(() => document.activeElement.blur());
      }
      await rest(page, 8000); await note('the form on screen, past the wait');
      await put(page, 'top', h - 60); await rest(page, 1000); await note('the form at the foot of the screen');
      await page.evaluate(() => { const c = document.getElementById('lf-talk'); if (c) window.scrollTo({ top: c.getBoundingClientRect().top + scrollY - 150, behavior: 'instant' }); });
      await rest(page, 1000); await page.waitForTimeout(150); await note('scrolled to the card');
      await put(page, 'top', 120); await rest(page, 1000); await note('back at the form');
      log.push('counted ' + beacons.filter((b) => /^(card|marker|hold)_/.test(b)).sort().join());
      await ctx.close();
      return log;
    };
    for (const wrote of [false, true]) {
      const [a, b] = [await walk(true, wrote), await walk(false, wrote)];
      const k = a.findIndex((x, n) => x !== b[n]), at = JSON.parse(b[wrote ? 1 : 0].replace(/^[^{]*/, ''));
      check(k < 0 && a.length === b.length, '/book email card' + (wrote ? ', a letter written in the form' : '') + ': the same as before this change at every step, in place, words, size and count' + (k < 0 ? '' : ' (was: ' + a[k] + ' | is: ' + b[k] + ')'));
      check(at.form && at.up && at.inline && at.inQuote && at.email && /card_shown,marker_shown$/.test(b[b.length - 1]),
        '/book email card' + (wrote ? ', a letter written in the form' : '') + ': it comes with the form on screen, in the quote card, asking for an email, counted once');
    }
  }
  { // /book, the payment step: there it floats.
    const { ctx, page } = await open('/book' + DATES + '&step=pay');
    await page.waitForSelector('#gatehouse .gh-form');
    await put(page, 'top', 200); await rest(page, 12000);
    let s = await state(page);
    check(s.form && !s.up, '/book, payment: idle past the wait with the form on screen: no card');
    await page.evaluate(() => window.scrollTo({ top: 0, behavior: 'instant' })); await rest(page, 11000);
    s = await state(page);
    check(!s.form && s.up && !s.inline, '/book, payment: idle off the form: the card rises as before');
    await put(page, 'top', h - 40); await rest(page, 600); await page.waitForTimeout(100);
    s = await state(page);
    check(s.form && !s.up, '/book, payment: the form comes into view: the card steps away');
    await ctx.close();
  }
  { // /book, the payment step, after writing in the inquiry form.
    const { ctx, page } = await open('/book' + DATES + '&step=pay');
    await page.waitForSelector('#gatehouse .gh-form');
    await page.evaluate((F) => document.querySelector(F + ' input[type="text"], ' + F + ' input[type="email"]').focus({ preventScroll: true }), FORM);
    await page.keyboard.type('S'); await page.evaluate(() => { document.activeElement.blur(); window.scrollTo({ top: 0, behavior: 'instant' }); });
    await rest(page, 13000);
    check(!(await up(page)), '/book, payment: written to us in the form, then idle off it: no card');
    await ctx.close();
  }
  { // /book with no booking engine: only the form is left, and no card.
    const { ctx, page } = await open('/book' + DATES, { down: true });
    await page.waitForFunction(() => document.getElementById('gatehouse').hidden, null, { polling: 50 });
    await rest(page, 14000);
    check(!(await up(page)), '/book with the calendar not answering: no card, as before');
    await ctx.close();
  }
  return lines;
}

(async () => {
  const srv = await serve(), BASE = 'http://127.0.0.1:' + srv.address().port;
  const browser = await chromium.launch({ executablePath: EXE, args: ['--no-sandbox'] });
  const out = await Promise.all(SIZES.map(([w, h]) => width(browser, BASE, w, h)));
  out.forEach((l) => console.log(l.join('\n')));
  await browser.close(); srv.close();
  console.log(`\n${passes} passed, ${failures} failed`);
  process.exit(failures ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(1); });
