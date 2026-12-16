#!/usr/bin/env node
/* The wedding band and the short ask on /elopements (scripts/site/ask.py), in a real browser on a local copy, nothing
   leaving this machine: the engine's funnel door and the form's post are answered here.

   Run:  node scripts/site/check_ask.js                      the committed build: proves OFF
         ASK_ROOT=<a copy built with LF_PREVIEW_ASK=1> node scripts/site/check_ask.js     proves ON, on that copy
         SHOTS=<dir> saves the phone's full page (ON only)

   OFF: the page carries no band, no short ask and none of its rules; the hero's button and the phone's fixed button
   point at the bottom form; no ask_ step is sent.
   ON, at 390 px: the band is the section directly under the hero; the lead picture, then the short ask, then the other
   picture slots; the short ask has
   three fields a visitor can see; a good send posts elopement-inquiry to /success-elopement with names, email and
   preferred_date, the five other keys present and empty, the hidden fields as the full form's; "not sure yet" posts an
   EMPTY date, once; a name with a digit is stopped on the page with the kind line and nothing is posted; the hero's
   button and the fixed button point at the short ask, a tap lands on it, the button steps aside while it is on screen;
   the four steps are each sent once; on a desk the fixed button is not drawn and no bar step is sent; the full form at
   the bottom is as it was. */
'use strict';
const http = require('http'), fs = require('fs'), path = require('path');
let chromium;
for (const p of [process.env.PLAYWRIGHT_CORE, path.join(__dirname, '..', 'logo', 'node_modules', 'playwright-core'), 'playwright-core']) { if (!p) continue; try { chromium = require(p).chromium; break; } catch (e) {} }
if (!chromium) { console.error('playwright-core not found (set PLAYWRIGHT_CORE)'); process.exit(2); }
const REPO = path.resolve(__dirname, '..', '..');
const ROOT = process.env.ASK_ROOT ? path.resolve(process.env.ASK_ROOT) : REPO;
const EXE = process.env.CHROME || path.join(process.env.HOME, '.cache/ms-playwright/chromium-1243/chrome-linux64/chrome');
const SHOTS = process.env.SHOTS || '';
const TYPES = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.png': 'image/png', '.woff2': 'font/woff2' };
let ok = 0, bad = 0;
function check(c, what) { if (c) { ok++; console.log('  ok   ' + what); } else { bad++; console.log('  FAIL ' + what); } }

const PAGE = fs.readFileSync(path.join(ROOT, 'elopements.html'), 'utf8');
const CSS = fs.readFileSync(path.join(ROOT, 'css', 'v2-pages.css'), 'utf8');
const ON = /id="ask"/.test(PAGE);
console.log((ON ? 'ON' : 'OFF') + ': ' + ROOT);

const srv = http.createServer((req, res) => {
  let p = decodeURIComponent(req.url.split(/[?#]/)[0]); if (p === '/') p = '/index.html';
  let f = path.join(ROOT, p);
  if (!path.extname(f) && fs.existsSync(f + '.html')) f += '.html';
  fs.readFile(f, (e, d) => { if (e) { res.writeHead(404); return res.end(); } res.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); res.end(d); });
});

srv.listen(0, '127.0.0.1', async () => {
  const BASE = 'http://127.0.0.1:' + srv.address().port;
  const browser = await chromium.launch({ executablePath: EXE, args: ['--no-sandbox'] });
  const errors = [];
  async function visitor(phone) {
    const ctx = await browser.newContext(phone ? { viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, deviceScaleFactor: 2 } : { viewport: { width: 1280, height: 900 } });
    const rec = { beacons: [], posts: [] };
    await ctx.route('**/*', async (route) => {
      const req = route.request(), u = new URL(req.url());
      if (u.origin === BASE) {
        if (req.method() === 'POST') { rec.posts.push({ path: u.pathname, body: req.postData() || '' }); return route.fulfill({ status: 200, contentType: 'text/html', body: '<!doctype html><title>landed</title><p id="landed">landed</p>' }); }
        return route.continue();
      }
      if (u.pathname === '/v1/funnel') { try { rec.beacons.push(JSON.parse(req.postData() || '{}')); } catch (e) {} return route.fulfill({ status: 204, body: '' }); }
      return route.abort();
    });
    const page = await ctx.newPage();
    page.on('pageerror', (e) => errors.push(String(e)));
    await page.goto(BASE + '/elopements?src=facebook', { waitUntil: 'load' });
    await page.waitForTimeout(400);
    rec.steps = () => rec.beacons.map((b) => b.step).filter((s) => /^ask_/.test(s));
    return { ctx, page, rec };
  }
  // Scroll as a thumb does: down past the first screen, then a little up, so the fixed button comes back.
  // (the smooth-scroll library has the wheel once it is up, so the scroll goes through it, as check_inquire_fab.js does)
  const go = (page, y) => page.evaluate((y) => { if (window.lfLenis) window.lfLenis.scrollTo(y, { immediate: true }); else window.scrollTo(0, y); }, y).then(() => page.waitForTimeout(400));
  async function thumb(page, y) { await go(page, y + 200); await go(page, y); }
  const fabState = (page) => page.evaluate(() => { const f = document.querySelector('.book-fab'); const s = getComputedStyle(f); return { href: f.getAttribute('href'), text: f.textContent.trim(), display: s.display, hidden: f.classList.contains('is-hidden'), away: f.classList.contains('is-away') }; });
  const fields = (body) => { const out = {}; const n = {}; new URLSearchParams(body).forEach((v, k) => { out[k] = v; n[k] = (n[k] || 0) + 1; }); return { out, n }; };

  try {
    if (!ON) {
      check(!/lf-wed|lf-ask|data-lf-ask/.test(PAGE), 'off: the built page carries no band and no short ask');
      check(!/lf-wed|lf-ask/.test(CSS), 'off: css/v2-pages.css carries none of its rules');
      check(!/ask_bar|ask_seen|ask_sent/.test(PAGE), 'off: the page names no ask_ step');
      check((PAGE.match(/<form[^>]*name="elopement-inquiry"/g) || []).length === 1, 'off: one elopement-inquiry form on the page');
      const v = await visitor(true);
      check(await v.page.evaluate(() => document.querySelector('.lf-hero .lf-btn').getAttribute('href')) === '#inquiry', "off: the hero's button points at the bottom form");
      await thumb(v.page, 2600);
      check(await v.page.evaluate(() => Math.round(document.querySelector('.lf-hero .hero__media').getBoundingClientRect().height) === Math.round(window.innerHeight * 0.62)), "off: the phone hero's picture is the live 62 percent of the screen");
      const f = await fabState(v.page);
      check(f.href === '#inquiry' && f.text === 'Inquire about your date', 'off: the fixed button is the live one, to the bottom form');
      check(v.rec.steps().length === 0, 'off: no ask_ step is sent');
      await v.ctx.close();
    } else {
      // the pages that lift /elopements' form take the full one, never the short ask
      for (const n of ['your-day.html', 'elope-in-dahlonega.html', 'eloping-from-atlanta.html', 'christmas-new-years-elopement.html']) { const h = fs.readFileSync(path.join(ROOT, n), 'utf8'); check(/id="el-date"/.test(h) && /name="vision"/.test(h) && !/data-lf-ask|lf-ask__form/.test(h) && (h.match(/<form[^>]*name="elopement-inquiry"/g) || []).length === 1, 'on: ' + n + ' still carries the full form, once, and no short ask'); }
      // ---- the phone
      let v = await visitor(true), page = v.page;
      check(await page.evaluate(() => { const h = document.querySelector('main .lf-hero'); return !!h && h.nextElementSibling && h.nextElementSibling.id === 'wedding'; }), 'on: the band is the section directly under the hero');
      const slots = await page.evaluate(() => Array.prototype.map.call(document.querySelectorAll('#wedding .lf-wed__pic'), (f) => f.getAttribute('data-slot') || 'picture'));
      check(slots.length >= 6 && slots.length <= 8, 'on: six to eight pictures or slots (' + slots.length + ')');
      check(await page.evaluate(() => document.querySelector('#wedding .lf-wed__pic').classList.contains('lf-wed__pic--lead')), 'on: the lead is first');
      const order = await page.evaluate(() => { const lead = document.querySelector('#wedding .lf-wed__pic--lead'), ask = document.getElementById('ask'), grid = document.querySelector('#wedding .lf-wed__grid'); const after = (a, b) => !!(a.compareDocumentPosition(b) & Node.DOCUMENT_POSITION_FOLLOWING); return { ok: after(lead, ask) && after(ask, grid) && !grid.querySelector('.lf-wed__pic--lead'), top: Math.round(ask.getBoundingClientRect().top + window.scrollY), screen: window.innerHeight }; });
      check(order.ok, 'on: the order is the lead picture, the short ask, then the other pictures');
      check(order.top < order.screen * 1.75, 'on: the short ask begins within a screen and three quarters of the top (' + (order.top / order.screen).toFixed(2) + ' screens down)');
      const hero = await page.evaluate(() => { const h = document.querySelector('.lf-hero').getBoundingClientRect(), m = document.querySelector('.lf-hero .hero__media').getBoundingClientRect(), a = document.querySelector('.lf-hero .lf-actions').getBoundingClientRect(); return { h: Math.round(h.height), pic: Math.round(m.height), whole: a.bottom <= h.bottom, screen: window.innerHeight }; });
      check(Math.abs(hero.h - hero.screen) <= 12 && hero.pic >= 300 && hero.whole, 'on: the phone hero is one screen, its picture ' + hero.pic + ' px, its words and button whole (' + hero.h + ' of ' + hero.screen + ')');
      check(await page.evaluate(() => !document.querySelector('#wedding img')) === /PICTURE SLOT/.test(PAGE), 'on: a preview carries boxes, never a picture of the couple');
      const seen = await page.evaluate(() => Array.prototype.filter.call(document.querySelectorAll('#ask form input, #ask form select, #ask form textarea'), (e) => e.getClientRects().length && e.type !== 'hidden').map((e) => e.name || e.id));
      check(JSON.stringify(seen) === JSON.stringify(['names', 'email', 'preferred_date', 'ask-unsure']), 'on: the visitor sees three fields and the not-sure box (' + seen.join(', ') + ')');
      check(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth), 'on: nothing runs off the side of a phone');
      check(await page.evaluate(() => document.querySelector('.lf-hero .lf-btn').getAttribute('href')) === '#ask', "on: the hero's button points at the short ask");
      check(v.rec.steps().indexOf('ask_seen') === -1, 'on: ask_seen is not sent before the short ask is on screen');

      // the fixed button
      await thumb(page, 4200);
      let f = await fabState(page);
      check(f.href === '#ask' && f.text === 'Inquire about your date', 'on: the fixed button keeps its words and points at the short ask');
      check(f.display !== 'none' && !f.hidden && !f.away, 'on: the fixed button is drawn below the short ask on a scroll up');
      check(v.rec.steps().filter((s) => s === 'ask_bar_shown').length === 1, 'on: ask_bar_shown sent once');
      await page.tap('.book-fab');
      await page.waitForTimeout(1600);
      check(await page.evaluate(() => { const r = document.getElementById('ask').getBoundingClientRect(); return r.top < window.innerHeight * 0.6 && r.bottom > 0; }), 'on: a tap on the fixed button lands on the short ask');
      check(v.rec.steps().filter((s) => s === 'ask_bar_tap').length === 1, 'on: ask_bar_tap sent once');
      f = await fabState(page);
      check(f.away, 'on: the fixed button steps aside while the short ask is on screen');
      await page.evaluate(() => document.querySelector('#ask form').scrollIntoView({ block: 'center' }));
      await page.waitForTimeout(500);
      check(v.rec.steps().filter((s) => s === 'ask_seen').length === 1, 'on: ask_seen sent once the short ask is on screen');

      // a name the engine could not greet
      await page.fill('#ask-names', 'R2D2');
      await page.fill('#ask-email', 'house@example.com');
      await page.tap('#ask button[type="submit"]');
      await page.waitForTimeout(300);
      check(v.rec.posts.length === 0, 'on: a name with a digit posts nothing');
      check(await page.evaluate(() => !document.getElementById('ask-names-help').hidden), 'on: the kind line shows');
      check(v.rec.steps().indexOf('ask_sent') === -1, 'on: ask_sent is not sent for a stopped send');
      // what the engine greets passes; a mark it does not, does not (the Forge's cases, 2026-12-16)
      const judge = async (name) => { await page.fill('#ask-names', name); return page.evaluate(() => { const f = document.querySelector('#ask form'); const ev = new Event('submit', { cancelable: true }); const stop = (e) => e.preventDefault(); f.addEventListener('submit', stop); f.dispatchEvent(ev); f.removeEventListener('submit', stop); return document.getElementById('ask-names-help').hidden; }); };
      for (const name of ['Anne-Marie', "O'Neil", 'D\u2019Arcy', 'Anne-Marie & Se\u00e1n', 'Anwen and Rhys']) check(await judge(name), 'on: "' + name + '" is let through');
      for (const name of ['Anwen 2', 'Anwen \u{1F33F}', 'Anwen + Rhys', 'A.R.', '-']) check(!(await judge(name)), 'on: "' + name + '" shows the kind line');
      await page.fill('#ask-names', '  Anwen  &  Rhys ');
      check(await page.evaluate(() => document.getElementById('ask-names-help').hidden), 'on: the kind line leaves when the name is good');

      // not sure yet: an EMPTY date
      await page.fill('#ask-date', 'not sure yet');
      await page.check('#ask-unsure');
      check(await page.evaluate(() => document.getElementById('ask-date').disabled && document.getElementById('ask-date').value === ''), 'on: the not-sure box empties the date field');
      await Promise.all([page.waitForSelector('#landed'), page.tap('#ask button[type="submit"]')]);
      let post = v.rec.posts[0] || { path: '', body: '' }, got = fields(post.body);
      check(v.rec.posts.length === 1 && post.path === '/success-elopement.html', 'on: one post, landing on /success-elopement');
      check(got.out['form-name'] === 'elopement-inquiry' && got.out.page === '/elopements', 'on: the form is elopement-inquiry, from /elopements');
      check(got.out.names === 'Anwen & Rhys' && got.out.email === 'house@example.com', 'on: names (tidied) and email are sent');
      check(got.out.preferred_date === '' && got.n.preferred_date === 1, 'on: "not sure yet" posts an empty preferred_date, once');
      check(['phone', 'guest_count', 'package', 'referral', 'vision'].every((k) => got.out[k] === '' && got.n[k] === 1), 'on: phone, guest_count, package, referral and vision are present and empty');
      check(['list', 'check_in', 'gclid', 'gbraid', 'wbraid', 'utm_source', 'utm_campaign', 'landing_page', 'src', 'bot-field'].every((k) => k in got.out), 'on: every hidden field of the full form is sent');
      check(got.out.src === 'facebook' && got.out['bot-field'] === '', "on: the road's src rides along and the honeypot is empty");
      check(!('first_name' in got.out), 'on: no first_name key');
      check(v.rec.steps().filter((s) => s === 'ask_sent').length === 1, 'on: ask_sent sent once');
      const sent = v.rec.beacons.filter((b) => /^ask_/.test(b.step));
      check(sent.every((b) => b.path === '/elopements' && b.visit && Object.keys(b).every((k) => ['visit', 'step', 'path', 'src', 'referrer', 'house'].indexOf(k) !== -1)), 'on: each step carries the visit, the path and the road, and nothing a visitor typed');
      await v.ctx.close();

      // a date typed
      v = await visitor(true); page = v.page;
      await page.fill('#ask-names', 'Anwen');
      await page.fill('#ask-email', 'house@example.com');
      await page.fill('#ask-date', 'March 2027');
      await Promise.all([page.waitForSelector('#landed'), page.tap('#ask button[type="submit"]')]);
      got = fields((v.rec.posts[0] || { body: '' }).body);
      check(got.out.preferred_date === 'March 2027' && got.n.preferred_date === 1 && got.out.names === 'Anwen', 'on: a typed month is posted as typed, once');
      await v.ctx.close();

      // the full form at the bottom, and the picture of the whole page
      v = await visitor(true); page = v.page;
      const full = await page.evaluate(() => Array.prototype.map.call(document.querySelectorAll('#inquiry form [name]'), (e) => e.name).join(' '));
      const want = (PAGE.split('id="inquiry"')[1].match(/<(?:input|select|textarea)[^>]*\sname="([^"]+)"/g) || []).map((m) => m.match(/name="([^"]+)"/)[1]).join(' ');
      check(full === want && /names email phone preferred_date guest_count package referral vision/.test(full), 'on: the full form at the bottom keeps every field');
      if (SHOTS) {
        fs.mkdirSync(SHOTS, { recursive: true });
        await page.addStyleTag({ content: '.lf-rise { opacity: 1 !important; transform: none !important; } .book-fab { display: none !important; }' });
        await page.screenshot({ path: path.join(SHOTS, 'elopements-ask-390.png'), fullPage: true });
        const box = await page.evaluate(() => { const a = document.querySelector('.lf-hero').getBoundingClientRect(), b = document.getElementById('wedding').getBoundingClientRect(); return { y: a.top + window.scrollY, h: b.bottom - a.top }; });
        await page.screenshot({ path: path.join(SHOTS, 'elopements-ask-top-390.png'), fullPage: true, clip: { x: 0, y: box.y, width: 390, height: Math.min(box.h, 6000) } });
        console.log('  shots in ' + SHOTS);
      }
      await v.ctx.close();

      // ---- a desk
      v = await visitor(false); page = v.page;
      await thumb(page, 2200);
      check((await fabState(page)).display === 'none', 'on: a desk draws no fixed button');
      check(v.rec.steps().indexOf('ask_bar_shown') === -1, 'on: a desk sends no bar step');
      check(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth), 'on: nothing runs off the side of a desk');
      await v.ctx.close();
    }
    check(errors.length === 0, 'no script error (' + errors.join(' | ') + ')');
  } catch (e) { bad++; console.log('  FAIL the check itself: ' + (e && e.stack || e)); }
  await browser.close(); srv.close();
  console.log('check_ask ' + (ON ? 'ON' : 'OFF') + ': ' + ok + ' passed, ' + bad + ' failed');
  process.exit(bad ? 1 : 0);
});
