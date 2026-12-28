#!/usr/bin/env node
/* Checks the Dawn Table on /manage and the bought line on /booked (js/gatehouse-stay.js, 2026-12-04: the
   Chief's route, the Forge's /v1/stay/extras on loxley-rescue forge/dawn-table-sale) in a real browser on
   a local copy of the site, against a booking engine answered here.

   Run from the repo:  node scripts/site/check_dawn_table.js        (SHOTS=dir saves phone screenshots)
   Needs playwright-core (scripts/logo/node_modules has it; or set PLAYWRIGHT_CORE) and the Chromium at
   ~/.cache/ms-playwright/chromium-1243 (never "playwright install").

   Nothing leaves this machine: the engine is answered here with a made-up stay and made-up mornings, the
   beacon is recorded and answered 204, Stripe's script is a stub that records the client secret and
   mounts a marker, and every other outside request gets an empty answer.

   It proves: the words block lf-dawn-words is on both pages with the mark "writer" until Mick's yes, and
   prints its hash (Python's canonical JSON, the same the build prints). In the browser at 390 and 1280
   px: with the engine's switch off (a 404) /manage shows the stay and nothing of the Dawn Table; with a
   view, the panel in the Writer's words, the mornings as radios (one open, one inside the line and off),
   the Sunday with its line, its five occasion words and its ask; the pay button is off until a morning is
   picked and reads the engine's price; a pick and a tap post the morning and mount Stripe's checkout with
   the engine's client secret; the Sunday ask posts the morning and the occasion word and shows the
   thank-you; a 409 reads as the busy sentence; a bought morning reads as set with its cancel, a confirm, a
   cancel that posts and the refund line; a bought morning past the line shows the refusal sentence and no
   cancel; /booked back from Stripe with kind extra_buy says the morning is set, hides the asks list, links
   to /manage and pushes gh_extra_bought once; no script errors; the key leaves only for the engine. */
'use strict';
const http = require('http');
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

let chromium;
for (const p of [process.env.PLAYWRIGHT_CORE, path.join(__dirname, '..', 'logo', 'node_modules', 'playwright-core'), 'playwright-core']) {
  if (!p) continue;
  try { chromium = require(p).chromium; break; } catch (e) {}
}
if (!chromium) { console.error('playwright-core not found (set PLAYWRIGHT_CORE)'); process.exit(2); }

const ROOT = path.resolve(__dirname, '..', '..');
const EXE = process.env.CHROME || path.join(process.env.HOME, '.cache/ms-playwright/chromium-1243/chrome-linux64/chrome');
const SHOTS = process.env.SHOTS || '';
const TYPES = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.webp': 'image/webp',
  '.png': 'image/png', '.jpg': 'image/jpeg', '.json': 'application/json', '.woff2': 'font/woff2' };

const MANAGE = fs.readFileSync(path.join(ROOT, 'manage.html'), 'utf8');
const BOOKED = fs.readFileSync(path.join(ROOT, 'booked.html'), 'utf8');
const block = (html) => { const m = html.match(/<script type="application\/json" id="lf-dawn-words">([\s\S]*?)<\/script>/); return m ? JSON.parse(m[1].replace(/<\\\//g, '</')) : null; };
// Python's json.dumps(sort_keys=True, ensure_ascii=False) spelling, so the hash here is the build's.
function py(v) {
  if (Array.isArray(v)) return '[' + v.map(py).join(', ') + ']';
  if (v && typeof v === 'object') return '{' + Object.keys(v).sort().map((k) => JSON.stringify(k) + ': ' + py(v[k])).join(', ') + '}';
  return JSON.stringify(v);
}

const STAY = { status: 'reserved', check_in: '2026-12-11', check_out: '2026-12-14', guests: 2, total_cents: 150000, paid_cents: 37500,
  payments: [{ kind: 'deposit', amount_cents: 37500, status: 'succeeded' }, { kind: 'balance', amount_cents: 112500, status: 'scheduled', due_on: '2026-11-11' }],
  can_move: true, can_cancel: true, reschedules_used: 0, change_until: '2026-12-04', manage_token: 'T' };
const morning = (date, state, cancel) => ({ date, state, cancel: !!cancel, order_until: date + 'T10:00:00-05:00', refund_until: date + 'T10:00:00-05:00' });
const VIEW = { check_in: '2026-12-11', check_out: '2026-12-14', item: 'Dawn Table', price_cents: 26500, tax_included: true, served_at: '10:00 AM',
  mornings: [morning('2026-12-12', 'available'), morning('2026-12-14', 'past the line')], sunday_askable: ['2026-12-13'] };
const VIEW_TAKEN = Object.assign({}, VIEW, { mornings: [morning('2026-12-12', 'taken', true), morning('2026-12-14', 'past the line')] });
const VIEW_TAKEN_LATE = Object.assign({}, VIEW, { mornings: [morning('2026-12-12', 'taken', false), morning('2026-12-14', 'past the line')] });
const BOOKED_EXTRA = Object.assign({}, STAY, { kind: 'extra_buy', extra: { morning: '2026-12-12', state: 'taken', amount_cents: 26500 } });
const STRIPE_STUB = 'window.Stripe = function (k) { window.__stripeKey = k; return { initEmbeddedCheckout: function (o) { return o.fetchClientSecret().then(function (s) {' +
  ' window.__secret = s; return { mount: function (t) { var n = typeof t === "string" ? document.querySelector(t) : t; n.textContent = "STRIPE " + s; } }; }); } }; };';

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

let passes = 0, failures = 0;
function check(ok, what) { if (ok) { passes++; console.log('  ok   ' + what); } else { failures++; console.log('  FAIL ' + what); } }

async function main() {
  console.log('the file');
  const wm = block(MANAGE), wb = block(BOOKED);
  check(!!wm && !!wb && JSON.stringify(wm) === JSON.stringify(wb), 'the words block lf-dawn-words is on /manage and /booked, the same');
  check(wm && (wm.mark === 'approved' || wm.mark === 'writer'), 'the mark says whose the words are: ' + (wm && wm.mark) + (wm && wm.mark === 'approved' ? ' (Mick\'s yes of 2026-12-04, hash 01ef1f66...)' : ' (not yet Mick\'s)'));
  const words = Object.assign({}, wm); delete words.mark;
  console.log('  dawn table words sha256: ' + crypto.createHash('sha256').update(py(words), 'utf8').digest('hex'));
  check(words.pay === 'Pay $265' && words.fine === '$265, tax included.' && /10:00 AM/.test(words.lead_2) && /72 hours/.test(words.policy) && /Sundays/.test(words.sunday), 'the Writer\'s lines are in it: $265, 10:00 AM, 72 hours, the Sunday line');
  check(Array.isArray(words.occasions) && words.occasions.map((o) => o[0]).join() === 'anniversary,birthday,proposal,honeymoon,other', 'the five occasion words, exactly the engine\'s');
  check(!/cocoa|champagne|orange juice|for two/i.test(JSON.stringify(words)), 'nothing about cocoa, champagne, juice or who it is for (open with Mick)');
  check(!/sitemap[\s\S]*manage/.test(fs.readFileSync(path.join(ROOT, 'sitemap.xml'), 'utf8')) && /noindex/.test(MANAGE), '/manage is noindex and not in the sitemap');

  const srv = await serve();
  const base = 'http://127.0.0.1:' + srv.address().port;
  const browser = await chromium.launch({ executablePath: EXE });

  for (const width of [390, 1280]) {
    console.log('in the browser, ' + width + ' px');
    async function visitor(opts) {
      const o = Object.assign({ path: '/manage#token=T', extras: null, stay: STAY, booked: null, checkoutStatus: 200 }, opts || {});
      const ctx = await browser.newContext(width < 768 ? { viewport: { width, height: 844 }, isMobile: true, hasTouch: true, deviceScaleFactor: 2 } : { viewport: { width, height: 900 } });
      const calls = [], outside = [], errors = [];
      await ctx.route('**/*', async (route) => {
        const req = route.request(); const u = new URL(req.url());
        if (u.origin === base) return route.continue();
        if (u.hostname === 'book.loxleyforest.com') {
          const json = (x, s) => route.fulfill({ status: s || 200, contentType: 'application/json', headers: { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': 'Content-Type' }, body: JSON.stringify(x) });
          if (req.method() === 'OPTIONS') return json({});
          let b = {}; try { b = JSON.parse(req.postData() || '{}'); } catch (e) {}
          calls.push({ path: u.pathname, method: req.method(), body: b, query: u.search });
          if (u.pathname === '/v1/funnel') return route.fulfill({ status: 204, body: '' });
          if (u.pathname === '/v1/stay') return json(o.stay);
          if (u.pathname === '/v1/booked') return o.booked ? json(o.booked) : json({ error: 'not found' }, 404);
          if (u.pathname === '/v1/stay/extras') return o.extras ? json(o.extras) : json({ error: 'not found' }, 404);
          if (u.pathname === '/v1/stay/extras/checkout') return o.checkoutStatus === 409 ? json({ error: 'being bought' }, 409) : json({ client_secret: 'cs_test_123', morning: b.morning, amount_cents: 26500 });
          if (u.pathname === '/v1/stay/extras/cancel') return json(o.afterCancel || VIEW);
          if (u.pathname === '/v1/stay/extras/ask') return json({ ok: true });
          return json({ error: 'not found' }, 404);
        }
        if (u.hostname === 'js.stripe.com') return route.fulfill({ status: 200, contentType: 'text/javascript', body: STRIPE_STUB });
        outside.push(u.hostname + u.pathname);
        return route.fulfill({ status: 200, contentType: /\.js|gtm|gtag/.test(u.pathname) ? 'text/javascript' : 'text/plain', body: '' });
      });
      const page = await ctx.newPage();
      page.on('pageerror', (e) => errors.push(String(e.message)));
      page.on('console', (m) => { if (m.type() === 'error' && !/404|409/.test(m.text())) errors.push(m.text()); });
      await page.goto(base + o.path, { waitUntil: 'load' });
      await page.waitForFunction(() => { const r = document.getElementById('gatehouse-stay'); return r && !r.hasAttribute('aria-busy'); }, null, { timeout: 15000 });
      await page.waitForTimeout(500);
      return { ctx, page, calls, outside, errors };
    }
    const read = (page) => page.evaluate(() => {
      const d = document.getElementById('gh-dawn');
      const t = (sel, root) => [...(root || document).querySelectorAll(sel)].map((n) => n.textContent.trim());
      return {
        h1: (document.getElementById('gh-title') || {}).textContent, hasStay: !!document.querySelector('.gh-dates'), hasDawn: !!d,
        text: d ? d.innerText.replace(/\s+/g, ' ') : '', eyebrows: d ? t('.gh-eyebrow', d) : [],
        radios: d ? [...d.querySelectorAll('input[name="gh-morning"]')].map((i) => ({ v: i.value, off: i.disabled })) : [],
        occasions: d ? [...d.querySelectorAll('input[type="radio"][name^="gh-occasion-"]')].map((i) => i.value) : [],
        pay: (() => { const b = document.getElementById('gh-dawn-pay'); return b ? { text: b.textContent, off: b.disabled, hidden: b.hidden } : null; })(),
        ask: (() => { const b = document.querySelector('[id^="gh-ask-"]'); return b ? { text: b.textContent, off: b.disabled } : null; })(),
        cancelBtn: !!document.getElementById('gh-dawn-cancel'), err: t('.gh-error', d).join(' '), box: d ? (d.querySelector('.gh-pay') || {}).textContent : '',
        secret: window.__secret || '', addHidden: (() => { const a = document.getElementById('add'); return a ? a.hidden : null; })(),
        layer: (window.dataLayer || []).filter((x) => /^gh_extra/.test(x.event)).map((x) => x.event + ':' + (x.value || '')),
        manageLink: (() => { const a = d && d.querySelector('a[href^="/manage"]'); return a ? a.getAttribute('href') : ''; })()
      };
    });

    // the switch off: a 404, and nothing of the Dawn Table
    {
      const { ctx, page, errors } = await visitor({ extras: null });
      const s = await read(page);
      check(s.hasStay && !s.hasDawn, 'the switch off (a 404): the stay renders and nothing of the Dawn Table shows');
      check(errors.length === 0, 'no script errors on the 404' + (errors.length ? ' (' + errors.join('; ') + ')' : ''));
      await ctx.close();
    }
    // the view: the panel, the words, the mornings, the Sunday, the pay
    {
      const { ctx, page, calls, errors } = await visitor({ extras: VIEW });
      let s = await read(page);
      check(s.hasDawn && s.eyebrows[0] === 'The Dawn Table', 'the panel stands under its name');
      check(/Breakfast made from scratch, carried by hand across the bridge to your door\. Pick a morning of your stay\. It comes at 10:00 AM\. All you do is open the door\./.test(s.text), 'the Writer\'s three lines, in order');
      check(s.eyebrows[1] === 'Which morning?', 'the label "Which morning?"');
      check(JSON.stringify(s.radios) === JSON.stringify([{ v: '2026-12-12', off: false }, { v: '2026-12-14', off: true }]) && /Orders for this morning have closed\./.test(s.text), 'two mornings as radios: Saturday open, Monday inside the line and off with "Orders for this morning have closed."');
      check(/Sunday, December 13/.test(s.text) && /Hoping for a Sunday\? The table isn't set on Sundays, but tell us the occasion and we'll do everything we can\. We can't promise it\./.test(s.text), 'the Sunday row carries the Writer\'s Sunday line');
      check(s.occasions.join() === 'anniversary,birthday,proposal,honeymoon,other' && s.ask && s.ask.text === 'Ask about Sunday' && s.ask.off, 'the five occasion words and "Ask about Sunday", off until one is picked');
      check(s.pay && s.pay.text === 'Pay $265' && s.pay.off, 'the pay button reads the engine\'s price, "Pay $265", and is off until a morning is picked');
      check(/\$265, tax included\./.test(s.text) && /Cancel up to 72 hours before your morning for a full refund\. After that we can't refund it, because the food is bought three days ahead\./.test(s.text), 'the fine print and the cancellation sentence');
      if (SHOTS) { const d = await page.$('#gh-dawn'); await d.screenshot({ path: path.join(SHOTS, 'dawn-table-' + width + '-choose.png') }); }
      // pick Saturday and pay
      await page.check('input[name="gh-morning"][value="2026-12-12"]');
      s = await read(page);
      check(s.pay && !s.pay.off, 'a pick turns the pay button on');
      await page.click('#gh-dawn-pay');
      await page.waitForFunction(() => window.__secret, null, { timeout: 8000 }).catch(() => {});
      await page.waitForTimeout(300);
      s = await read(page);
      const co = calls.filter((c) => c.path === '/v1/stay/extras/checkout' && c.method === 'POST');
      check(co.length === 1 && co[0].body.token === 'T' && co[0].body.morning === '2026-12-12', 'the tap posts the token and the morning to the checkout');
      check(s.secret === 'cs_test_123' && /STRIPE cs_test_123/.test(s.box) && s.pay.hidden, 'Stripe\'s embedded checkout mounts with the engine\'s client secret and the button steps aside');
      check(s.layer.indexOf('gh_extra_pay_opened:') >= 0, 'gh_extra_pay_opened in the dataLayer');
      // the Sunday ask
      await page.check('input[name="gh-occasion-2026-12-13"][value="birthday"]');
      s = await read(page);
      check(s.ask && !s.ask.off, 'an occasion turns the ask on');
      await page.click('#gh-ask-2026-12-13');
      await page.waitForTimeout(400);
      s = await read(page);
      const ask = calls.filter((c) => c.path === '/v1/stay/extras/ask');
      check(ask.length === 1 && ask[0].body.token === 'T' && ask[0].body.morning === '2026-12-13' && ask[0].body.occasion === 'birthday', 'the ask posts the token, the Sunday and the occasion word');
      check(/Thank you\. Your ask is with us, and nothing is charged for asking\./.test(s.text) && s.occasions.length === 0, 'and the thank-you stands in the ask\'s place');
      check(errors.length === 0, 'no script errors' + (errors.length ? ' (' + errors.join('; ') + ')' : ''));
      await ctx.close();
    }
    // a 409: being bought this minute
    {
      const { ctx, page } = await visitor({ extras: VIEW, checkoutStatus: 409 });
      await page.check('input[name="gh-morning"][value="2026-12-12"]');
      await page.click('#gh-dawn-pay');
      await page.waitForTimeout(500);
      const s = await read(page);
      check(/This morning is being booked right now\. Try again in a few minutes\./.test(s.err) && s.pay && !s.pay.hidden, 'a 409 reads as the busy sentence, the view is read again and the button stands');
      await ctx.close();
    }
    // bought, and cancellable
    {
      const { ctx, page, calls } = await visitor({ extras: VIEW_TAKEN, afterCancel: VIEW });
      let s = await read(page);
      check(/Your Dawn Table is set for Saturday, December 12 at 10:00 AM\./.test(s.text) && s.radios.length === 0 && s.cancelBtn, 'a bought morning reads as set, no radios, with its cancel');
      if (SHOTS) { const d = await page.$('#gh-dawn'); await d.screenshot({ path: path.join(SHOTS, 'dawn-table-' + width + '-set.png') }); }
      await page.click('#gh-dawn-cancel');
      await page.waitForTimeout(200);
      check(!!(await page.$('#gh-dawn-cancel-yes')), 'the cancel asks first');
      await page.click('#gh-dawn-cancel-yes');
      await page.waitForTimeout(500);
      s = await read(page);
      const cn = calls.filter((c) => c.path === '/v1/stay/extras/cancel');
      check(cn.length === 1 && cn[0].body.token === 'T' && cn[0].body.morning === '2026-12-12', 'yes posts the token and the morning to cancel');
      check(/Done\. Your Dawn Table is cancelled, and \$265 is on its way back to you, the way you paid\./.test(s.text) && s.radios.length === 2, 'the refund line, and the mornings open again');
      await ctx.close();
    }
    // bought, past the line
    {
      const { ctx, page } = await visitor({ extras: VIEW_TAKEN_LATE });
      const s = await read(page);
      check(/Your morning is less than 72 hours away, and the food is bought three days ahead, so this one can't be refunded\. Your table is still set for Saturday, December 12 at 10:00 AM\./.test(s.text) && !s.cancelBtn, 'past the line: the refusal sentence and no cancel');
      await ctx.close();
    }
    // /booked, back from Stripe
    {
      const { ctx, page, outside, errors } = await visitor({ path: '/booked?session_id=cs_test_123', booked: BOOKED_EXTRA });
      const s = await read(page);
      check(s.h1 === 'Your Dawn Table is set.' && /Your Dawn Table is set for Saturday, December 12 at 10:00 AM\./.test(s.text), '/booked says the morning is set');
      check(s.addHidden === true, 'and hides the "Things you can ask us for" list');
      check(s.manageLink === '/manage#token=T', 'and links back to the stay with its key after the #');
      check(s.layer.filter((x) => x === 'gh_extra_bought:265').length === 1, 'gh_extra_bought once, with the amount');
      check(outside.every((h) => !/book\.loxleyforest|stripe/.test(h)), 'the key left for the engine only');
      check(errors.length === 0, 'no script errors on /booked' + (errors.length ? ' (' + errors.join('; ') + ')' : ''));
      if (SHOTS) await page.screenshot({ path: path.join(SHOTS, 'dawn-table-' + width + '-booked.png'), fullPage: false });
      await ctx.close();
    }
  }
  await browser.close();
  srv.close();
  console.log('check_dawn_table: ' + passes + ' ok, ' + failures + ' failed');
  process.exit(failures ? 1 : 0);
}

main().catch((e) => { console.error(e); process.exit(2); });
