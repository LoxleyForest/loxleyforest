#!/usr/bin/env node
/* Checks /anniversary (pages/anniversary.py, js/anniversary.js; GATEHOUSE-SPEC 40, the Chief's route of
   2026-12-05) and its paid words on /booked in a real browser on a local copy of the site, against a booking
   engine answered here.

   Run from the repo:  node scripts/site/check_anniversary.js   (SHOTS=dir saves phone screenshots)
   Needs playwright-core (scripts/logo/node_modules has it; or set PLAYWRIGHT_CORE) and the Chromium at
   ~/.cache/ms-playwright/chromium-1243 (never "playwright install").

   Nothing leaves this machine: the engine is answered here with a made-up night and a made-up agreement,
   the beacon is recorded and answered, Stripe's script is a stub that mounts a marker, and every other
   outside request gets an empty answer.

   It proves: the file (the words block, its hash as the build prints it, noindex, the keys script before
   Tag Manager, the two scripts, in no sitemap or link, the plain title while closed); as built, closed on
   /book's own line, the engine never asked; the words forced ready: a held night in the Writer's words with
   the engine's figures (the headline, the lead, the night line, the lines and the total, the price line,
   the held-until line), the two ways to pay in /book's titles with the engine's summary per mode, guests
   and dogs and nothing more, the agreement's short box and the full text one tap away, the tick and the
   signature, the button with the amount due for the way chosen; the other night offered; a 404 and a
   missing key as the closed line; the validation sentences, nothing posted; a claim posting exactly the
   contract's six fields and mounting Stripe; the refusals (409 the taken line, 422 the cannot line, a stale
   agreement read again, 503 the failure line); /booked naming the night when the engine marks the stay
   "anniversary" and the usual welcome when it does not; no script errors; the token leaves only for the
   engine; no sideways scroll at 390. */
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

const PAGE = fs.readFileSync(path.join(ROOT, 'anniversary.html'), 'utf8');
const BOOKED = fs.readFileSync(path.join(ROOT, 'booked.html'), 'utf8');
const BLOCK = /<script type="application\/json" id="lf-anniversary-words">([\s\S]*?)<\/script>/;
const block = (html) => { const m = html.match(BLOCK); return m ? JSON.parse(m[1].replace(/<\\\//g, '</')) : null; };
function py(v) {
  if (Array.isArray(v)) return '[' + v.map(py).join(', ') + ']';
  if (v && typeof v === 'object') return '{' + Object.keys(v).sort().map((k) => JSON.stringify(k) + ': ' + py(v[k])).join(', ') + '}';
  return JSON.stringify(v);
}
const WORDS = block(PAGE);
const SLOTS = ['held_h1', 'offered_h1', 'held_lead', 'offered_lead', 'night_line', 'price_line', 'held_until', 'offer_until', 'pay', 'paid_h1', 'paid', 'closed', 'taken', 'cannot'];
const NOT_READY = 'Questions? Call or text 706-502-4823, or write to stay@loxleyforest.com.';

const TOKEN = 'ann-AbC123xyz789qwe456rty012uio345pq';
const SESSION = 'cs_test_ann_session_9f8e7d';
const NAME = 'Ana Luisa Testperson';
const LINES = [{ label: 'One night', cents: 65000 }, { label: 'Sales tax', cents: 5200 }, { label: 'Lumpkin County hotel-motel tax', cents: 5200 }];
const SUMMARY = { deposit: { today_cents: 37700, balance_cents: 37700, balance_on: '2027-11-12', change_until: '2027-11-12' },
  full: { today_cents: 75400, balance_cents: 0, balance_on: null, change_until: '2027-11-12' } };
function night(over) {
  return Object.assign({ state: 'held', year: 1, year_word: 'first', anniversary: '2027-12-12', night: '2027-12-12', check_out: '2027-12-13', nights: 1,
    price_cents: 65000, taxes_cents: 10400, total_cents: 75400, lines: LINES, held_until: '2027-08-14T23:59:59-04:00', last_day: '2027-08-14',
    modes: ['deposit', 'full'], summary: SUMMARY,
    plans: { deposit: [{ kind: 'deposit', label: 'Retainer', amount_cents: 37700, due_on: null }, { kind: 'balance', label: 'Balance', amount_cents: 37700, due_on: '2027-11-12' }],
      full: [{ kind: 'full', label: '', amount_cents: 75400, due_on: null }] } }, over || {});
}
const AGREEMENT = { version: 'stay-v-test-7', text: '# Stay agreement\n\n## In short\n\nA made-up short version of a made-up agreement. **A short liability waiver.**\n\n## Payment\n\nMade-up terms about payment.\n\n**You release Loxley Forest from made-up claims.**\n' };
const STAY = { status: 'reserved', check_in: '2027-12-12', check_out: '2027-12-13', guests: 2, total_cents: 75400, paid_cents: 37700,
  payments: [{ kind: 'deposit', amount_cents: 37700, status: 'succeeded' }, { kind: 'balance', amount_cents: 37700, status: 'scheduled', due_on: '2027-11-12' }],
  can_move: false, can_cancel: true, reschedules_used: 0, change_until: '2027-11-12', manage_token: 'T-manage' };
const SECRETS = [TOKEN, SESSION, NAME, 'Testperson'];

let fails = 0;
function check(ok, what) { console.log((ok ? '  ok   ' : '  FAIL ') + what); if (!ok) fails++; }
const has = (s, t) => String(s || '').indexOf(t) >= 0;
const money = (c) => '$' + (c / 100).toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
const long = (iso) => { const [y, m, d] = iso.split('-').map(Number); return new Date(Date.UTC(y, m - 1, d)).toLocaleDateString('en-US', { weekday: 'long', month: 'long', day: 'numeric', year: 'numeric', timeZone: 'UTC' }); };
const fill = (s, v) => String(s || '').replace(/\{\{(\w+)\}\}/g, (m, k) => (v[k] !== undefined ? v[k] : m));

// ---- the file
console.log('the file');
{
  check(!!WORDS && SLOTS.every((k) => typeof WORDS[k] === 'string' && WORDS[k]), 'the words block carries every slot a1 to a13');
  const hashed = {}; SLOTS.forEach((k) => { hashed[k] = WORDS[k]; });
  console.log('  words sha256: ' + crypto.createHash('sha256').update(py(hashed), 'utf8').digest('hex') + (WORDS.ready ? ' (approved)' : ' (not yet Mick\'s)'));
  check(WORDS.ready === false || WORDS.ready === true, 'the block says whether the words are Mick\'s');
  check(WORDS.not_ready === NOT_READY, 'the closed line is /book\'s own');
  check(/<meta name="robots" content="noindex/.test(PAGE), 'noindex');
  check(PAGE.indexOf('Booking keys: out of the address bar') < PAGE.indexOf('GTM-5N4BX66K') && PAGE.indexOf('Booking keys') > 0, 'the keys script runs before Tag Manager');
  check(/js\/gatehouse\.js/.test(PAGE) && /js\/anniversary\.js/.test(PAGE), 'the booking script and the page\'s own script');
  check(!/anniversary/.test(fs.readFileSync(path.join(ROOT, 'sitemap.xml'), 'utf8')), 'not in sitemap.xml');
  const linked = fs.readdirSync(ROOT).filter((f) => f.endsWith('.html') && f !== 'anniversary.html' && /href="\/?anniversary(\.html)?[#"?]/.test(fs.readFileSync(path.join(ROOT, f), 'utf8')));
  check(linked.length === 0, 'linked from no page' + (linked.length ? ' (' + linked.join(', ') + ')' : ''));
  check(WORDS.ready ? /<title>Your night · Loxley Forest<\/title>/.test(PAGE) : /<title>Loxley Forest<\/title>/.test(PAGE), WORDS.ready ? 'the title is the page\'s own' : 'as built, closed: the title plain until Mick\'s yes');
  check(!!block(BOOKED) && block(BOOKED).paid_h1 === WORDS.paid_h1, '/booked carries the same words block, for its paid heading');
  check(!/\bvenue\b/i.test(JSON.stringify(WORDS)), 'never "venue"');
}

function statics() {}
function serve() {
  const srv = http.createServer((req, res) => {
    let p = decodeURIComponent(req.url.split(/[?#]/)[0]);
    if (p === '/') p = '/index.html';
    let f = path.join(ROOT, p);
    if (!path.extname(f) && fs.existsSync(f + '.html')) f += '.html';
    fs.readFile(f, (e, data) => {
      if (e) { res.writeHead(404); return res.end('not found'); }
      res.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' });
      res.end(data);
    });
  });
  return new Promise((ok) => srv.listen(0, '127.0.0.1', () => ok(srv)));
}

async function main() {
  const srv = await serve();
  const BASE = 'http://127.0.0.1:' + srv.address().port;
  const browser = await chromium.launch({ executablePath: EXE, args: ['--no-sandbox'] });
  const errors = [];

  // engine: {read: night | 404, agreement: object | 404 | fn, claim: 'ok' | {status, error}, booked: stay, ready, width}
  async function open(name, engine) {
    engine = Object.assign({ ready: true, read: night(), agreement: AGREEMENT, claim: 'ok', booked: STAY, width: 390 }, engine || {});
    const ctx = await browser.newContext({ viewport: { width: engine.width, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
    const rec = { reads: [], agreements: 0, claims: [], booked: [], outside: [], beacons: [] };
    await ctx.route('**/*', async (route) => {
      const req = route.request(), u = new URL(req.url());
      if (u.hostname === '127.0.0.1' && (u.pathname === '/anniversary' || u.pathname === '/booked')) {
        const res = await route.fetch();
        const words = JSON.stringify(Object.assign({}, WORDS, { ready: !!engine.ready })).replace(/<\//g, '<\\/');
        return route.fulfill({ response: res, body: (await res.text()).replace(BLOCK, () => '<script type="application/json" id="lf-anniversary-words">' + words + '</script>') });
      }
      if (u.hostname === '127.0.0.1') return route.continue();
      if (u.hostname === 'book.loxleyforest.com') {
        const json = (o, s) => route.fulfill({ status: s || 200, contentType: 'application/json', headers: { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': 'Content-Type' }, body: JSON.stringify(o) });
        if (req.method() === 'OPTIONS') return json({});
        let b = {}; try { b = JSON.parse(req.postData() || '{}'); } catch (e) {}
        if (u.pathname === '/v1/funnel') { rec.beacons.push(req.postData() || ''); return json({ ok: true }); }
        if (u.pathname === '/v1/anniversary' && req.method() === 'GET') {
          rec.reads.push(u.searchParams.get('token'));
          const r = engine.read;
          if (r === 404 || u.searchParams.get('token') !== TOKEN) return json({ error: 'not found' }, 404);
          return json(r);
        }
        if (u.pathname === '/v1/agreement') {
          rec.agreements++;
          const r = typeof engine.agreement === 'function' ? engine.agreement(rec.agreements) : engine.agreement;
          return r === 404 ? json({ error: 'not found' }, 404) : json(r);
        }
        if (u.pathname === '/v1/anniversary/claim') {
          rec.claims.push(b);
          if (engine.claim !== 'ok') return json({ error: engine.claim.error }, engine.claim.status);
          return json({ stay: 'sty_ann', hold_until: '2027-08-14T23:59:59-04:00', total_cents: 75400, later: [], summary: SUMMARY[b.mode] || SUMMARY.full,
            client_secret: 'cs_test_secret_ann', confirmed: false, due_now_cents: (SUMMARY[b.mode] || SUMMARY.full).today_cents });
        }
        if (u.pathname === '/v1/booked') { rec.booked.push(u.searchParams.get('session_id')); return json(engine.booked); }
        if (u.pathname === '/v1/stay') return json({ error: 'not found' }, 404);
        return json({ error: 'not found' }, 404);
      }
      rec.outside.push(req.url() + ' ' + (req.postData() || ''));
      if (u.hostname === 'js.stripe.com') {
        return route.fulfill({ status: 200, contentType: 'text/javascript',
          body: 'window.Stripe=function(k){window.__stripeKey=k;return{initEmbeddedCheckout:function(o){return (o.fetchClientSecret?o.fetchClientSecret():Promise.resolve(o.clientSecret)).then(function(s){window.__clientSecret=s;return{mount:function(t){document.querySelector(t).textContent="stripe test mount"},destroy:function(){}}})}}};' });
      }
      return route.fulfill({ status: 200, contentType: /\.js|gtm|gtag/.test(u.pathname) ? 'text/javascript' : 'text/plain', body: '' });
    });
    const page = await ctx.newPage();
    page.on('pageerror', (e) => errors.push(name + ': ' + e.message));
    page.on('console', (m) => { if (m.type() === 'error' && !/Failed to load resource/.test(m.text())) errors.push(name + ': ' + m.text()); });
    return { ctx, page, rec };
  }
  async function until(fn, n) { for (let i = 0; i < (n || 60) && !(await fn()); i++) await new Promise((r) => setTimeout(r, 100)); return fn(); }
  async function shot(page, file) { if (!SHOTS) return; fs.mkdirSync(SHOTS, { recursive: true }); await page.screenshot({ path: path.join(SHOTS, file), fullPage: true }); }
  const text = (page, sel) => page.evaluate((s) => { const n = document.querySelector(s); return n ? n.textContent : ''; }, sel);
  const visible = (page, sel) => page.evaluate((s) => { const n = document.querySelector(s); return !!n && !n.closest('[hidden]') && n.getClientRects().length > 0; }, sel);
  const eoText = (page) => page.evaluate(() => document.getElementById('an').innerText);
  const noSideways = (page) => page.evaluate(() => document.scrollingElement.scrollWidth <= window.innerWidth);
  function clean(rec, label) {
    const bad = rec.outside.concat(rec.beacons).filter((x) => SECRETS.some((s) => has(x, s)));
    check(bad.length === 0, label + ': no request but our own engine\'s carries the token, the session or a name');
  }
  const V = { night_long: long('2027-12-12'), check_out_long: long('2027-12-13'), year: '1', year_word: 'first', price: money(65000), all_in: money(75400), last_day_long: long('2027-08-14') };

  // ---- as built: not ready
  console.log('as built (words waiting for Mick)');
  {
    const { ctx, page, rec } = await open('closed', { ready: false });
    await page.goto(BASE + '/anniversary#token=' + TOKEN);
    await until(async () => has(await text(page, '[data-an-wait]'), NOT_READY));
    check(has(await text(page, '[data-an-wait]'), NOT_READY) && !(await visible(page, '[data-an-body]')), 'shows only /book\'s line');
    await page.waitForTimeout(400);
    check(rec.reads.length === 0 && rec.agreements === 0, 'never asks the engine, shows nothing of the night');
    check(!has(page.url(), TOKEN), 'the token is out of the address bar');
    clean(rec, 'not ready');
    await ctx.close();
  }

  // ---- held
  console.log('a held night');
  {
    const { ctx, page, rec } = await open('held');
    await page.goto(BASE + '/anniversary#token=' + TOKEN);
    await until(() => visible(page, '#an-paybtn'));
    check(rec.reads.length === 1 && rec.reads[0] === TOKEN && rec.agreements === 1, 'reads the night by GET with its token, and the agreement as /book does');
    check(!has(page.url(), TOKEN), 'the token is out of the address bar');
    check((await text(page, '[data-an-h1]')) === WORDS.held_h1, 'the headline: a1');
    check((await text(page, '[data-an-lead]')) === fill(WORDS.held_lead, V), 'the lead: a3 with the night and the year word');
    check((await text(page, '[data-an-eyebrow]')) === V.night_long, 'the night over the photograph');
    check((await text(page, '.eo-night')) === fill(WORDS.night_line, V), 'the night line: a5');
    const dts = await page.$$eval('#an-summary dt', (l) => l.map((x) => x.textContent));
    const dds = await page.$$eval('#an-summary dd', (l) => l.map((x) => x.textContent));
    check(dts.slice(0, 3).join('|') === LINES.map((l) => l.label).join('|') && dds[3] === money(75400) && dts[3] === 'Total', 'the quote\'s own lines and the total');
    check(dts[4] === 'Due today' && dds[4] === money(37700) && /Balance, will be charged on/.test(dts[5]) && dds[5] === money(37700), 'due today and the balance, from the engine\'s summary for the deposit');
    check((await text(page, '.eo-sub')) === fill(WORDS.price_line, V), 'the price line: a6');
    check((await text(page, '.an-until')) === fill(WORDS.held_until, V), 'the held-until line: a7');
    const ways = await page.$$eval('.eo-way', (l) => l.map((x) => x.textContent));
    check(ways.length === 2 && has(ways[0], 'Reserve with ' + money(37700) + ' today') && has(ways[0], 'A retainer deposit, non-refundable. The rest, ' + money(37700) + ', will be charged on ' + long('2027-11-12') + '.') && has(ways[1], 'Pay in full, ' + money(75400)) && has(ways[1], 'Nothing more to pay.'),
      'the two ways to pay, in /book\'s own titles and lines');
    check(await page.$eval('#an-way-deposit', (n) => n.checked), 'the deposit chosen first');
    check((await text(page, '#an-paybtn')) === fill(WORDS.pay, { today_amount: money(37700) }), 'the button: a9 with the deposit due today');
    check((await page.$$eval('#an-form select', (l) => l.map((x) => x.name))).join() === 'guests,dogs' && (await page.$$eval('#an-form input[type=text], #an-form input[type=email], #an-form input[type=tel]', (l) => l.map((x) => x.name))).join() === 'typed_name',
      'guests and dogs, the signature, and no name, email or phone: the engine knows them by the token');
    check((await text(page, 'label[for=an-guests]')) === 'Guests, up to 6' && (await text(page, 'label[for=an-dogs]')) === 'Dogs, up to 2', 'the fields in /book\'s words');
    check(await visible(page, '.gh-agreement-short') && has(await text(page, '.gh-agreement-short'), 'A made-up short version') && (await text(page, '.gh-agreement-full summary')) === 'Read the full agreement' && has(await text(page, '.gh-terms .gh-fine'), 'In short, in the agreement\'s own words.'),
      'the agreement\'s short box first, the full text one tap away, /book\'s fine line');
    check(await page.$eval('.gh-waiver-line', (n) => /liability waiver/i.test(n.textContent)), 'the waiver line marked in the short box');
    check((await text(page, 'label.gh-agree')) === "I'm 18 or older and have read and agree to the stay agreement, liability waiver included." && (await text(page, 'label[for=an-typed_name]')) === 'Type your full name to sign', 'the tick and the signature in /book\'s words');
    check(has(await eoText(page), 'Payment is by Stripe, on this page.'), 'the Stripe fine print');
    check(!/\{\{|\[WRITER/.test(await page.evaluate(() => document.body.innerText)), 'no merge field or placeholder left on the page');
    check(await noSideways(page), 'no sideways scroll at 390');
    await shot(page, 'anniversary-held-390.png');
    // full
    await page.click('#an-way-full');
    await until(async () => (await text(page, '#an-paybtn')) === fill(WORDS.pay, { today_amount: money(75400) }));
    const dts2 = await page.$$eval('#an-summary dt', (l) => l.map((x) => x.textContent)), dds2 = await page.$$eval('#an-summary dd', (l) => l.map((x) => x.textContent));
    check((await text(page, '#an-paybtn')) === fill(WORDS.pay, { today_amount: money(75400) }) && dds2[4] === money(75400) && dts2.length === 5, 'all of it today: the button and the summary follow, no balance line');
    // validation
    await page.click('#an-paybtn');
    check((await text(page, '#an-error')) === 'Please choose how many guests are coming, up to 6.' && rec.claims.length === 0, 'no guests: /book\'s sentence, nothing posted');
    await page.selectOption('#an-guests', '2');
    await page.click('#an-paybtn');
    check((await text(page, '#an-error')) === 'Please tick the box to accept the stay agreement.' && rec.claims.length === 0, 'no tick: nothing posted');
    await page.check('#an-agree');
    await page.click('#an-paybtn');
    check((await text(page, '#an-error')) === 'Please type your full name to sign the agreement.' && rec.claims.length === 0, 'no name: nothing posted');
    await page.fill('#an-typed_name', NAME);
    await page.click('#an-paybtn');
    await until(async () => has(await text(page, '#an-pay'), 'stripe test mount'));
    check(rec.claims.length === 1 && Object.keys(rec.claims[0]).sort().join() === 'agreement_version,dogs,guests,mode,token,typed_name', 'the claim posts the contract\'s six fields and nothing else');
    check(rec.claims[0].token === TOKEN && rec.claims[0].mode === 'full' && rec.claims[0].guests === 2 && rec.claims[0].dogs === 0 && rec.claims[0].agreement_version === AGREEMENT.version && rec.claims[0].typed_name === NAME, 'the token, all of it today, two guests, no dogs, the agreement\'s version and the typed name');
    check(has(await text(page, '#an-pay'), 'stripe test mount') && (await page.evaluate(() => window.__clientSecret)) === 'cs_test_secret_ann', 'Stripe mounted with the engine\'s client secret');
    check(!(await visible(page, '#an-form')) && has(await text(page, '#an-paying'), 'Secure payment') && has(await text(page, '#an-paying'), money(75400) + ' due today, of ' + money(75400) + '.'), 'the form steps aside for the payment, /book\'s own head');
    clean(rec, 'held');
    await ctx.close();
  }

  // ---- offered other
  console.log('the other night offered');
  {
    const { ctx, page } = await open('offered', { read: night({ state: 'offered_other', night: '2027-12-14', check_out: '2027-12-15' }) });
    await page.goto(BASE + '/anniversary#token=' + TOKEN);
    await until(() => visible(page, '#an-paybtn'));
    const V2 = Object.assign({}, V, { night_long: long('2027-12-14'), check_out_long: long('2027-12-15') });
    check((await text(page, '[data-an-h1]')) === WORDS.offered_h1 && (await text(page, '[data-an-lead]')) === fill(WORDS.offered_lead, V2), 'the headline a2 and the lead a4 with the other night');
    check((await text(page, '.an-until')) === fill(WORDS.offer_until, V2) && (await text(page, '.eo-night')) === fill(WORDS.night_line, V2), 'the offer-until line a8, the night line on the other night');
    await ctx.close();
  }

  // ---- the ends
  console.log('the closed states');
  for (const [name, engine, where] of [['a 404 (used, ended, released, or the switch off)', { read: 404 }, '#token=' + TOKEN], ['no key in the link', {}, '']]) {
    const { ctx, page, rec } = await open(name, engine);
    await page.goto(BASE + '/anniversary' + where);
    await until(async () => has(await text(page, '[data-an-wait]'), WORDS.closed));
    check(has(await text(page, '[data-an-wait]'), WORDS.closed) && !(await visible(page, '#an-paybtn')), name + ': the closed line a11, no button');
    if (!where) check(rec.reads.length === 0, 'no key: the engine never asked');
    await ctx.close();
  }

  // ---- refusals
  console.log('a claim refused');
  async function claimWith(engine) {
    const o = await open('refused', engine);
    await o.page.goto(BASE + '/anniversary#token=' + TOKEN);
    await until(() => visible(o.page, '#an-paybtn'));
    await o.page.selectOption('#an-guests', '2');
    await o.page.check('#an-agree');
    await o.page.fill('#an-typed_name', NAME);
    await o.page.click('#an-paybtn');
    return o;
  }
  {
    const { ctx, page, rec } = await claimWith({ claim: { status: 409, error: 'That night was just booked.' } });
    await until(async () => has(await text(page, '[data-an-wait]'), WORDS.taken));
    check(has(await text(page, '[data-an-wait]'), WORDS.taken) && !(await visible(page, '#an-form')) && rec.claims.length === 1, '409: the taken line a12, the form gone, nothing mounted');
    check(!(await page.evaluate(() => window.__clientSecret)), '409: no Stripe, so nothing was charged');
    await ctx.close();
  }
  {
    const { ctx, page } = await claimWith({ claim: { status: 422, error: 'That anniversary night cannot be booked this way.' } });
    await until(async () => has(await text(page, '[data-an-wait]'), WORDS.cannot));
    check(has(await text(page, '[data-an-wait]'), WORDS.cannot) && !(await visible(page, '#an-form')), '422 cannot be booked this way: the cannot line a13');
    await ctx.close();
  }
  {
    const fresh = Object.assign({}, AGREEMENT, { version: 'stay-v-test-8', text: AGREEMENT.text.replace('made-up short version', 'newer short version') });
    const { ctx, page, rec } = await claimWith({ claim: { status: 422, error: 'Please accept the current rental agreement.' }, agreement: (n) => (n >= 2 ? fresh : AGREEMENT) });
    await until(async () => rec.agreements >= 2 && has(await text(page, '.gh-agreement-short'), 'newer short version'));
    check((await text(page, '#an-error')) === 'Please accept the current rental agreement.' && rec.agreements === 2 && has(await text(page, '.gh-agreement-short'), 'newer short version') && (await visible(page, '#an-paybtn')),
      '422 agreement: the engine\'s sentence, the agreement read again to sign what it says now, the button back');
    await ctx.close();
  }
  {
    const { ctx, page } = await claimWith({ claim: { status: 503, error: 'agreement_unpublished' } });
    await until(async () => has(await text(page, '[data-an-wait]'), 'Something went wrong just now.'));
    check(has(await text(page, '[data-an-wait]'), 'Something went wrong just now. Please try again in a moment.') && has(await text(page, '[data-an-wait]'), 'Questions? Call or text Mick at 706-502-4823.'), '503: the failure line and the number');
    await ctx.close();
  }
  {
    const { ctx, page } = await claimWith({ claim: { status: 404, error: 'not found' } });
    await until(async () => has(await text(page, '[data-an-wait]'), WORDS.closed));
    check(has(await text(page, '[data-an-wait]'), WORDS.closed), '404 on the claim: the closed line');
    await ctx.close();
  }

  // ---- back from Stripe, on /booked
  console.log('back from Stripe');
  {
    const { ctx, page, rec } = await open('booked anniversary', { booked: Object.assign({}, STAY, { occasion: 'anniversary' }) });
    await page.goto(BASE + '/booked?session_id=' + SESSION);
    await until(async () => (await text(page, '#gh-title')) === WORDS.paid_h1);
    check((await text(page, '#gh-title')) === WORDS.paid_h1 && rec.booked.length >= 1 && rec.booked[0] === SESSION, 'an anniversary stay: the paid heading a10, the session asked of our engine');
    check(has(await page.evaluate(() => document.getElementById('gatehouse-stay').innerText), fill(WORDS.paid, V)), 'and the paid line a10 with the night');
    check(!has(page.url(), SESSION), 'the session is out of the address bar');
    clean(rec, 'booked anniversary');
    await ctx.close();
  }
  {
    const { ctx, page } = await open('booked plain', { booked: STAY });
    await page.goto(BASE + '/booked?session_id=' + SESSION);
    await until(async () => /booked/i.test(await text(page, '#gh-title')));
    check((await text(page, '#gh-title')) === "You're booked." && !has(await page.evaluate(() => document.body.innerText), WORDS.paid), 'any other stay: the usual welcome, none of the anniversary words');
    await ctx.close();
  }

  check(errors.length === 0, 'no script errors' + (errors.length ? ': ' + errors.join(' | ') : ''));
  await browser.close();
  srv.close();
  console.log('\n' + (SLOTS.length ? '' : '') + `check_anniversary: ${fails ? fails + ' failed' : '0 failed'}`);
  process.exit(fails ? 1 : 0);
}

main().catch((e) => { console.error(e); process.exit(1); });
