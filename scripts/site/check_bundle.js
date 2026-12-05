#!/usr/bin/env node
/* Checks the stay with the Dawn Table inside (GATEHOUSE-SPEC 41; pages/bundle.py, js/gatehouse.js,
   js/gatehouse-stay.js; the Chief's route of 2026-12-05) in a real browser on a local copy of the site,
   against a booking engine answered here.

   Run from the repo:  node scripts/site/check_bundle.js   (SHOTS=dir saves phone screenshots)
   Needs playwright-core (scripts/logo/node_modules has it; or set PLAYWRIGHT_CORE) and the Chromium at
   ~/.cache/ms-playwright/chromium-1243 (never "playwright install").

   Nothing leaves this machine: the engine is answered here with made-up nights, quotes, a stay and its
   mornings; the checkout is refused here on purpose after its body is read; every other outside request
   gets an empty answer.

   It proves: the words block on /book, /booked and /manage with its hash as the build prints it; as built
   (the words not Mick's) /book asks one quote and shows one plan, /manage shows a bundle stay no panel; the
   words forced ready: /book asks a second quote with plan "dawn" and shows the two plans, plain first and
   chosen, each with its own whole all-in total, the Writer's line under the second; choosing the second
   moves the total, the ways to pay and the button, puts the Writer's summary line above the agreement and
   sends plan "dawn" in the checkout; a 422 on the second quote leaves the plain stay alone and the checkout
   without a plan; /manage with a bundle stay shows "Choose your morning" with its four lines, the open
   mornings (another stay's hidden, one past the line closed), the Sunday ask kept, the set button posting
   the token and the morning, the set line with the change line and button, a change reopening the list, a
   409 as the Writer's taken line with the mornings read again, the house-set line, no change past the line,
   and a plain stay's own pay panel untouched; /booked with plan "dawn" carries the Writer's line and a plain
   stay none; no script errors; no sideways scroll at 390. */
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

const BLOCK = /<script type="application\/json" id="lf-bundle-words">([\s\S]*?)<\/script>/;
const block = (html) => { const m = html.match(BLOCK); return m ? JSON.parse(m[1].replace(/<\\\//g, '</')) : null; };
function py(v) {
  if (Array.isArray(v)) return '[' + v.map(py).join(', ') + ']';
  if (v && typeof v === 'object') return '{' + Object.keys(v).sort().map((k) => JSON.stringify(k) + ': ' + py(v[k])).join(', ') + '}';
  return JSON.stringify(v);
}
const PAGES = { book: fs.readFileSync(path.join(ROOT, 'book.html'), 'utf8'), booked: fs.readFileSync(path.join(ROOT, 'booked.html'), 'utf8'), manage: fs.readFileSync(path.join(ROOT, 'manage.html'), 'utf8') };
const W = block(PAGES.book);
const SLOTS = ['plan_plain', 'plan_dawn', 'plan_dawn_line', 'summary_line', 'booked_line', 'panel_h', 'lead', 'set_button', 'change_line', 'change_button', 'house_set', 'taken'];

const day = (n) => { const d = new Date(); d.setUTCHours(12, 0, 0, 0); d.setUTCDate(d.getUTCDate() + n); return d.toISOString().slice(0, 10); };
const NIGHTS = { nights: Array.from({ length: 430 }, (_, i) => ({ night: day(i + 1), rate_cents: 39900, min_stay: 2 })) };
const CI = day(40), CO = day(42);
const QUOTE = { quote: { nights: 2, total_cents: 98765, lines: [{ label: '2 nights', cents: 79800 }, { label: 'Cleaning and taxes', cents: 18965 }] },
  modes: ['deposit', 'full'], promise: { retainer_pct: 50 },
  summary: { deposit: { today_cents: 49383, balance_cents: 49382, balance_on: day(10), change_until: day(33) }, full: { today_cents: 98765, balance_cents: 0, balance_on: null, change_until: day(33) } } };
const QUOTE_DAWN = { plan: 'dawn', quote: { nights: 2, total_cents: 127228, lines: [{ label: '2 nights', cents: 79800 }, { label: 'The Dawn Table', cents: 24537 }, { label: 'Cleaning and taxes', cents: 22891 }] },
  modes: ['deposit', 'full'], promise: { retainer_pct: 50 },
  summary: { deposit: { today_cents: 63614, balance_cents: 63614, balance_on: day(10), change_until: day(33) }, full: { today_cents: 127228, balance_cents: 0, balance_on: null, change_until: day(33) } } };
const AGREEMENT = '# Stay agreement\n\n## In short\n\nA made-up short version. **A short liability waiver.**\n\n## Payment\n\nMade-up terms.\n\n**You release Loxley Forest from made-up claims.**\n';
const EMAIL = 'ana.testperson@example.com', NAME = 'Ana Testperson';

const M1 = day(21), M2 = day(22), M3 = day(23), SUN = day(24);
const STAY = { status: 'reserved', check_in: day(20), check_out: day(25), guests: 2, total_cents: 150000, paid_cents: 37500,
  payments: [{ kind: 'deposit', amount_cents: 37500, status: 'succeeded' }, { kind: 'balance', amount_cents: 112500, status: 'scheduled', due_on: day(5) }],
  can_move: true, can_cancel: true, reschedules_used: 0, change_until: day(13), manage_token: 'T' };
const future = (d) => d + 'T10:00:00-05:00';
function view(over) {
  return Object.assign({ check_in: day(20), check_out: day(25), item: 'Dawn Table', price_cents: 0, tax_included: true, served_at: '10:00 AM', plan: 'dawn',
    included: true, morning: '', set_by: '', change_until: '', house_sets_on: day(16), default_morning: M1,
    mornings: [{ date: M1, state: 'available', included: true, order_until: future(M1) }, { date: M2, state: 'taken', included: true, order_until: future(M2) },
      { date: M3, state: 'past the line', included: true, order_until: '2020-01-01T10:00:00-05:00' }],
    sunday_askable: [SUN] }, over || {});
}
const VIEW_OPEN = view();
const VIEW_CHOSEN = view({ morning: M1, set_by: 'guest', change_until: future(M1), mornings: [{ date: M1, state: 'chosen', included: true, order_until: future(M1) }, { date: M2, state: 'taken', included: true, order_until: future(M2) }, { date: M3, state: 'past the line', included: true, order_until: '2020-01-01T10:00:00-05:00' }] });
const VIEW_HOUSE = Object.assign({}, VIEW_CHOSEN, { set_by: 'house' });
const VIEW_LOCKED = Object.assign({}, VIEW_CHOSEN, { change_until: '2020-01-01T10:00:00-05:00' });
const VIEW_PLAIN = { check_in: day(20), check_out: day(25), item: 'Dawn Table', price_cents: 26500, tax_included: true, served_at: '10:00 AM',
  mornings: [{ date: M1, state: 'available', cancel: false, order_until: future(M1), refund_until: future(M1) }], sunday_askable: [] };
const SECRETS = ['T', EMAIL, NAME, 'Testperson'];

let fails = 0;
function check(ok, what) { console.log((ok ? '  ok   ' : '  FAIL ') + what); if (!ok) fails++; }
const has = (s, t) => String(s || '').indexOf(t) >= 0;
const money = (c) => '$' + (c / 100).toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 });

console.log('the file');
{
  check(!!W && SLOTS.every((k) => W[k] && (typeof W[k] === 'string' || Array.isArray(W[k]))), 'the words block on /book carries every slot b1 to b6 and c1 to c6');
  const hashed = {}; SLOTS.forEach((k) => { hashed[k] = W[k]; });
  console.log('  words sha256: ' + crypto.createHash('sha256').update(py(hashed), 'utf8').digest('hex') + (W.ready ? ' (approved)' : ' (not yet Mick\'s)'));
  check(!!block(PAGES.booked) && !!block(PAGES.manage) && block(PAGES.manage).panel_h === W.panel_h, 'the same block on /booked and /manage');
  check(Array.isArray(W.lead) && W.lead.length === 4, 'the panel\'s lead is four lines');
  check(!/\bvenue\b/i.test(JSON.stringify(W)) && !/\+\s*\$285/.test(JSON.stringify(W)), 'never "venue", never "+$285"');
}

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

  // engine: {ready, dawn: 'ok' | {status, error}, view, choose: 'ok' | {status, error}, after (the view after a choose), booked}
  async function open(name, engine) {
    engine = Object.assign({ ready: true, dawn: 'ok', view: VIEW_OPEN, choose: 'ok', after: VIEW_CHOSEN, booked: STAY }, engine || {});
    const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
    const rec = { quotes: [], checkouts: [], extras: 0, chooses: [], asks: [], booked: [], outside: [], beacons: [] };
    await ctx.route('**/*', async (route) => {
      const req = route.request(), u = new URL(req.url());
      if (u.hostname === '127.0.0.1' && ['/book', '/booked', '/manage'].indexOf(u.pathname) >= 0) {
        const res = await route.fetch();
        const words = JSON.stringify(Object.assign({}, W, { ready: !!engine.ready })).replace(/<\//g, '<\\/');
        return route.fulfill({ response: res, body: (await res.text()).replace(BLOCK, () => '<script type="application/json" id="lf-bundle-words">' + words + '</script>') });
      }
      if (u.hostname === '127.0.0.1') return route.continue();
      if (u.hostname === 'fonts.googleapis.com' || u.hostname === 'fonts.gstatic.com') return route.continue();
      if (u.hostname === 'book.loxleyforest.com') {
        const json = (o, s) => route.fulfill({ status: s || 200, contentType: 'application/json', headers: { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': 'Content-Type' }, body: JSON.stringify(o) });
        if (req.method() === 'OPTIONS') return json({});
        let b = {}; try { b = JSON.parse(req.postData() || '{}'); } catch (e) {}
        if (u.pathname === '/v1/funnel') { rec.beacons.push(req.postData() || ''); return json({ ok: true }); }
        if (u.pathname === '/v1/lead') return json({ ok: true });
        if (u.pathname === '/v1/availability') return json(NIGHTS);
        if (u.pathname === '/v1/quote') {
          const plan = u.searchParams.get('plan') || '';
          rec.quotes.push(plan);
          if (!plan) return json(QUOTE);
          if (engine.dawn !== 'ok') return json({ error: engine.dawn.error }, engine.dawn.status);
          return json(QUOTE_DAWN);
        }
        if (u.pathname === '/v1/agreement') return json({ version: 'check', text: AGREEMENT });
        if (u.pathname === '/v1/checkout') { rec.checkouts.push(b); return json({ error: 'not in this check' }, 503); }
        if (u.pathname === '/v1/stay' && req.method() === 'GET') return json(STAY);
        if (u.pathname === '/v1/stay/extras' && req.method() === 'GET') { rec.extras++; return engine.view ? json(engine.view) : json({ error: 'not found' }, 404); }
        if (u.pathname === '/v1/stay/extras/choose') {
          rec.chooses.push(b);
          if (engine.choose !== 'ok') return json({ error: engine.choose.error }, engine.choose.status);
          engine.view = engine.after;
          return json(engine.after);
        }
        if (u.pathname === '/v1/stay/extras/ask') { rec.asks.push(b); return json({ ok: true }); }
        if (u.pathname === '/v1/booked') { rec.booked.push(u.searchParams.get('session_id')); return json(engine.booked); }
        return json({ error: 'not found' }, 404);
      }
      rec.outside.push(req.url() + ' ' + (req.postData() || ''));
      return route.fulfill({ status: 200, contentType: /\.js|gtm|gtag/.test(u.pathname) ? 'text/javascript' : 'text/plain', body: '' });
    });
    const page = await ctx.newPage();
    page.on('pageerror', (e) => errors.push(name + ': ' + e.message));
    page.on('console', (m) => {
      if (m.type() !== 'error') return;
      const from = (m.location() && m.location().url) || '';
      if (/\/v1\/checkout$/.test(from) && /status of 503/.test(m.text())) return;   // refused here on purpose
      if (/\/v1\/quote/.test(from) && /status of 4/.test(m.text())) return;         // the second plan refused here on purpose
      if (/\/v1\/stay\/extras\/choose$/.test(from) && /status of 4/.test(m.text())) return;
      if (/Failed to load resource/.test(m.text())) return;
      errors.push(name + ': ' + m.text());
    });
    return { ctx, page, rec };
  }
  async function until(fn, n) { for (let i = 0; i < (n || 60) && !(await fn()); i++) await new Promise((r) => setTimeout(r, 100)); return fn(); }
  async function shot(page, file) { if (!SHOTS) return; fs.mkdirSync(SHOTS, { recursive: true }); await page.screenshot({ path: path.join(SHOTS, file), fullPage: true }); }
  const text = (page, sel) => page.evaluate((s) => { const n = document.querySelector(s); return n ? n.textContent : ''; }, sel);
  const exists = (page, sel) => page.evaluate((s) => !!document.querySelector(s), sel);
  const visible = (page, sel) => page.evaluate((s) => { const n = document.querySelector(s); return !!n && !n.closest('[hidden]') && n.getClientRects().length > 0; }, sel);
  const noSideways = (page) => page.evaluate(() => document.scrollingElement.scrollWidth <= window.innerWidth);
  const cta = (page) => text(page, '#gatehouse button.gh-cta');
  function clean(rec, label) {
    const bad = rec.outside.concat(rec.beacons).filter((x) => SECRETS.some((s) => s.length > 2 && has(x, s)));
    check(bad.length === 0, label + ': no request but our own engine\'s carries the key, a name or an email');
  }

  // ---- /book
  console.log('/book, as built (words waiting for Mick)');
  {
    const { ctx, page, rec } = await open('book closed', { ready: false });
    await page.goto(BASE + '/book?checkIn=' + CI + '&checkOut=' + CO);
    await page.waitForSelector('#gatehouse button.gh-cta', { timeout: 15000 });
    await page.waitForTimeout(500);
    check(rec.quotes.length === 1 && rec.quotes[0] === '' && !(await exists(page, '#gh-plans2')), 'one quote, no plan asked, no second plan shown: the page as today');
    await ctx.close();
  }
  console.log('/book, the two plans');
  {
    const { ctx, page, rec } = await open('book plans');
    await page.goto(BASE + '/book?checkIn=' + CI + '&checkOut=' + CO);
    await page.waitForSelector('#gatehouse button.gh-cta', { timeout: 15000 });
    await until(() => exists(page, '#gh-plans2'));
    check(rec.quotes.length === 2 && rec.quotes[0] === '' && rec.quotes[1] === 'dawn', 'two quotes: plain, then plan "dawn"');
    const titles = await page.$$eval('#gh-plans2 .gh-plan__title', (l) => l.map((x) => x.textContent));
    const totals = await page.$$eval('#gh-plans2 .gh-plan__total', (l) => l.map((x) => x.textContent));
    check(titles.join('|') === '2 nights|2 nights with the Dawn Table', 'the plans in the Writer\'s words, nights as /book prints them, plain first');
    check(totals.join('|') === money(98765) + '|' + money(127228), 'each plan with its own whole all-in total, the engine\'s to the cent');
    check((await text(page, '#gh-plans2 legend')) === 'Your stay' && (await page.$$eval('#gh-plans2 .gh-plan__line', (l) => l.map((x) => x.textContent))).join() === W.plan_dawn_line, 'the legend /book\'s own; the Writer\'s line under the second plan only');
    check(await page.$eval('#gh-plan-plain', (n) => n.checked) && (await cta(page)) === 'Reserve for ' + money(49383), 'plain chosen first: the button reserves the plain stay');
    check(await noSideways(page), 'no sideways scroll at 390');
    await shot(page, 'book-plans-390.png');
    await page.click('#gh-plan-dawn');
    await until(async () => (await cta(page)) === 'Reserve for ' + money(63614));
    check((await cta(page)) === 'Reserve for ' + money(63614) && has(await page.evaluate(() => document.getElementById('gatehouse').innerText), 'Reserve with ' + money(63614) + ' today') && has(await page.evaluate(() => document.getElementById('gatehouse').innerText), 'Pay in full, ' + money(127228)),
      'the second plan chosen: the button and the ways to pay follow its total');
    check(has(await page.evaluate(() => document.getElementById('gatehouse').innerText), 'The Dawn Table') && has(await page.evaluate(() => document.getElementById('gatehouse').innerText), money(127228)), 'the quote\'s own lines show the Dawn Table and the total');
    await page.click('#gatehouse button.gh-cta');
    await page.waitForSelector('#gh-email', { timeout: 10000 });
    check((await text(page, '.gh-plan__summary')) === W.summary_line, 'above the agreement, the Writer\'s summary line for the breakfast stay');
    await page.fill('#gh-first_name', 'Ana'); await page.fill('#gh-last_name', 'Testperson'); await page.fill('#gh-email', EMAIL); await page.fill('#gh-phone', '4045550199');
    await page.selectOption('#gh-guests', '2');
    await page.check('#gh-agree');
    await page.fill('#gh-typed_name', NAME);
    await page.click('#gatehouse button[type=submit].gh-cta');
    await until(() => rec.checkouts.length >= 1);
    check(rec.checkouts.length === 1 && rec.checkouts[0].plan === 'dawn' && rec.checkouts[0].check_in === CI && rec.checkouts[0].check_out === CO, 'the checkout carries plan "dawn" with the dates');
    clean(rec, 'book plans');
    await ctx.close();
  }
  console.log('/book, the second plan refused');
  {
    const { ctx, page, rec } = await open('book refused', { dawn: { status: 422, error: 'A stay with the Dawn Table inside is not offered for these dates.' } });
    await page.goto(BASE + '/book?checkIn=' + CI + '&checkOut=' + CO);
    await page.waitForSelector('#gatehouse button.gh-cta', { timeout: 15000 });
    await until(() => rec.quotes.length >= 2);
    await page.waitForTimeout(400);
    check(rec.quotes.length === 2 && !(await exists(page, '#gh-plans2')) && (await cta(page)) === 'Reserve for ' + money(49383), 'a 422 on the second quote: the plain stay alone, nothing said');
    await page.click('#gatehouse button.gh-cta');
    await page.waitForSelector('#gh-email', { timeout: 10000 });
    check(!(await exists(page, '.gh-plan__summary')), 'no summary line for a plain stay');
    await page.fill('#gh-first_name', 'Ana'); await page.fill('#gh-last_name', 'Testperson'); await page.fill('#gh-email', EMAIL); await page.fill('#gh-phone', '4045550199');
    await page.selectOption('#gh-guests', '2'); await page.check('#gh-agree'); await page.fill('#gh-typed_name', NAME);
    await page.click('#gatehouse button[type=submit].gh-cta');
    await until(() => rec.checkouts.length >= 1);
    check(rec.checkouts.length === 1 && rec.checkouts[0].plan === undefined, 'the checkout carries no plan');
    await ctx.close();
  }

  // ---- /manage
  console.log('/manage, a plain stay');
  {
    const { ctx, page } = await open('manage plain', { view: VIEW_PLAIN });
    await page.goto(BASE + '/manage#token=T');
    await until(() => exists(page, '#gh-dawn-pay'));
    check((await exists(page, '#gh-dawn-pay')) && !(await exists(page, '#gh-bundle-set-btn')) && (await text(page, '#gh-dawn-pay')) === 'Pay $265', 'a stay without the bundle keeps the Dawn Table\'s own pay panel');
    await ctx.close();
  }
  console.log('/manage, a bundle stay, as built');
  {
    const { ctx, page, rec } = await open('manage closed', { ready: false });
    await page.goto(BASE + '/manage#token=T');
    await until(() => rec.extras >= 1);
    await page.waitForTimeout(500);
    check(!(await exists(page, '#gh-dawn')), 'the words not Mick\'s: a bundle stay shows no panel');
    await ctx.close();
  }
  console.log('/manage, choose your morning');
  {
    const { ctx, page, rec } = await open('manage choose');
    await page.goto(BASE + '/manage#token=T');
    await until(() => exists(page, '#gh-bundle-set-btn'));
    check((await text(page, '#gh-dawn-h')) === W.panel_h, 'the heading c1');
    check((await page.$$eval('.gh-bundle-lead', (l) => l.map((x) => x.textContent))).join('|') === W.lead.join('|'), 'the four lines of c2');
    const radios = await page.$$eval('.gh-mornings input[name=gh-morning]', (l) => l.map((x) => x.value + ':' + (x.disabled ? 'off' : 'on')));
    check(radios.join('|') === M1 + ':on|' + M3 + ':off', 'the open morning tappable, the one past the line off, another stay\'s not shown');
    check(has(await page.evaluate(() => document.getElementById('gh-dawn').innerText), 'Orders for this morning have closed.'), 'the closed morning says so in the approved words');
    check(has(await page.evaluate(() => document.getElementById('gh-dawn').innerText), 'Hoping for a Sunday?'), 'the Sunday ask stays (the Chief\'s call)');
    check((await text(page, '#gh-bundle-set-btn')) === W.set_button && (await page.$eval('#gh-bundle-set-btn', (n) => n.disabled)), 'the button c3, off until a morning is picked');
    check(!has(await page.evaluate(() => document.getElementById('gh-dawn').innerText), '$'), 'no price anywhere on the panel');
    await page.click('.gh-mornings input[value="' + M1 + '"]');
    await page.click('#gh-bundle-set-btn');
    await until(() => exists(page, '#gh-bundle-set'));
    check(rec.chooses.length === 1 && Object.keys(rec.chooses[0]).sort().join() === 'morning,token' && rec.chooses[0].token === 'T' && rec.chooses[0].morning === M1, 'the choose posts the token and the morning, nothing else');
    const set = await text(page, '#gh-bundle-set');
    check(/^Your Dawn Table is set for .+ at 10:00 AM\.$/.test(set) && has(set, String(Number(M1.slice(8)))), 'the set line in the approved words with the morning');
    check((await text(page, '.gh-bundle-change')) === W.change_line && (await text(page, '#gh-bundle-change')) === W.change_button, 'the change line c4 and its button');
    await shot(page, 'manage-bundle-set-390.png');
    await page.click('#gh-bundle-change');
    await until(() => exists(page, '#gh-bundle-set-btn'));
    const again = await page.$$eval('.gh-mornings input[name=gh-morning]', (l) => l.map((x) => x.value + ':' + (x.disabled ? 'off' : 'on')));
    check(again[0] === M1 + ':on' && (await exists(page, '#gh-bundle-set-btn')), 'a change reopens the list with the chosen morning tappable');
    check(await noSideways(page), 'no sideways scroll at 390');
    clean(rec, 'manage choose');
    await ctx.close();
  }
  {
    const { ctx, page, rec } = await open('manage taken', { choose: { status: 409, error: "That morning's Dawn Table is taken; please choose another." } });
    await page.goto(BASE + '/manage#token=T');
    await until(() => exists(page, '#gh-bundle-set-btn'));
    await page.click('.gh-mornings input[value="' + M1 + '"]');
    await page.click('#gh-bundle-set-btn');
    await until(async () => (await text(page, '#gh-bundle-err')) === W.taken);
    check((await text(page, '#gh-bundle-err')) === W.taken && rec.extras >= 2, 'a 409: the Writer\'s taken line c6, the mornings read again');
    await ctx.close();
  }
  {
    const { ctx, page } = await open('manage house', { view: VIEW_HOUSE });
    await page.goto(BASE + '/manage#token=T');
    await until(() => exists(page, '#gh-bundle-house'));
    const t = await text(page, '#gh-bundle-house');
    check(t.indexOf('We set your Dawn Table for ') === 0 && has(t, 'at 10:00 AM, the first morning of your stay that isn\'t a Sunday.') && (await exists(page, '#gh-bundle-change')) && !(await exists(page, '.gh-bundle-change')), 'set by the house: the line c5 with the morning, the change button, no second change line');
    await ctx.close();
  }
  {
    const { ctx, page } = await open('manage locked', { view: VIEW_LOCKED });
    await page.goto(BASE + '/manage#token=T');
    await until(() => exists(page, '#gh-bundle-set'));
    check((await exists(page, '#gh-bundle-set')) && !(await exists(page, '#gh-bundle-change')), 'past the morning\'s line: set, and no change offered');
    await ctx.close();
  }

  // ---- /booked
  console.log('/booked');
  {
    const { ctx, page } = await open('booked bundle', { booked: Object.assign({}, STAY, { plan: 'dawn' }) });
    await page.goto(BASE + '/booked?session_id=cs_test_bundle_1');
    await until(() => exists(page, '.gh-bundle-line'));
    check((await text(page, '.gh-bundle-line')) === W.booked_line && (await text(page, '#gh-title')) === "You're booked.", 'a breakfast stay: the Writer\'s line b6 under the card');
    await ctx.close();
  }
  {
    const { ctx, page } = await open('booked plain', { booked: STAY });
    await page.goto(BASE + '/booked?session_id=cs_test_bundle_2');
    await until(async () => (await text(page, '#gh-title')) === "You're booked.");
    check(!(await exists(page, '.gh-bundle-line')), 'a plain stay: none of it');
    await ctx.close();
  }

  check(errors.length === 0, 'no script errors' + (errors.length ? ': ' + errors.join(' | ') : ''));
  await browser.close();
  srv.close();
  console.log('\ncheck_bundle: ' + (fails ? fails + ' failed' : '0 failed'));
  process.exit(fails ? 1 : 0);
}

main().catch((e) => { console.error(e); process.exit(1); });
