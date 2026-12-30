#!/usr/bin/env node
/* THE CARD FORM CANNOT OPEN on "Hold our date": the couple must SEE the page's own line about it (2026-12-30). The page
   took the Hold step off the screen to make room for Stripe's form and, when the form failed, wrote its error line inside
   the part it had just taken away: nothing at all was on the screen.

     node scripts/site/check_hold_error.js [another site root]      (SHOTS=dir keeps phone pictures)

   A made offer's Hold step and a Hold Invitation, four ways Stripe can fail, at two iPhone sizes: the line is on the
   screen, the step is back, the button works, and a second press opens the card form once Stripe answers. A refusal by
   the engine and a form that opens are held as before. Made-up people; Stripe and the engine are stubs; nothing leaves
   this machine. Run at an older site root it must FAIL: that is how the fault was shown. Not Safari: Chromium. */
'use strict';
const http = require('http'), fs = require('fs'), path = require('path'), os = require('os');
let pw;
for (const p of [process.env.PLAYWRIGHT_CORE, path.join(__dirname, '..', 'logo', 'node_modules', 'playwright-core'), path.join(os.homedir(), 'work/loxleyforest/scripts/logo/node_modules/playwright-core'), 'playwright-core']) {
  if (!p) continue;
  try { pw = require(p); break; } catch (e) {}
}
if (!pw) { console.error('playwright-core not found (set PLAYWRIGHT_CORE)'); process.exit(2); }
const EXE = process.env.CHROME || path.join(os.homedir(), '.cache/ms-playwright/chromium-1243/chrome-linux64/chrome');
const ROOT = path.resolve(process.argv[2] || path.join(__dirname, '..', '..')), SHOTS = process.env.SHOTS || '';
const C = JSON.parse(fs.readFileSync(path.join(__dirname, 'counsel_hold.json'), 'utf8')), N = C.numbers;
const TYPES = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.png': 'image/png' };
let ok = 0, bad = 0;
const check = (c, what) => { if (c) { ok++; console.log('  ok   ' + what); } else { bad++; console.log('  FAIL ' + what); } };

const LINE = /^Something went wrong just now\. Please try again in a moment\. Questions\? Call or text Mick/;
const TOKEN = 'tok-err-AbC123xyz789', INVITE = 'inv-err-AbC123xyz789', TERMS = { deposit_pct: N.deposit_pct, hold_cents: N.hold_cents, hold_hours: N.hold_hours };
const LONG = '# Elopement Hosting Agreement\n\n' + Array(30).fill('A made-up paragraph, as long as a real one tends to be, so the step is several screens tall on a phone.').join('\n\n') + '\n';
const both = { package: { key: 'the-vow', name: 'The Vow', includes: ['A made-up line'] }, check_in: '2027-05-14', check_out: '2027-05-16', nights: 2, party: 2, extras: [], modes: ['deposit'],
  lines: [{ label: 'The Vow', cents: 495000 }, { label: 'Taxes', cents: 80200 }], total_cents: 575200, retainer_cents: 148500, balance_cents: 426700, balance_due: '2027-04-14', check_in_time: '3:00 p.m.', staged_terms: TERMS };
const KINDS = {
  offer: { what: 'a made offer', hash: 'offer=' + TOKEN, btn: '#eo-holdbtn', post: '/v1/offer/hold', step: ['.gh-agreement', '#eo-hold-h', '#eo-holdbtn'],
    data: Object.assign({ status: 'open', greeting: 'Ana and Luis', due_today_cents: 73500, clearing: false, agreement: { text: LONG, version: 'v-err', choices: [] }, sms: { phone_on_file: false }, hold: { state: 'none', until: null, hours: 48 } }, both) },
  invite: { what: 'a Hold Invitation', hash: 'invite=' + INVITE + '&for=' + encodeURIComponent('Ana and Luis'), btn: '#eo-askbtn', post: '/v1/invitation/hold', step: ['.eo-payterms', '#eo-hold-h', '#eo-askbtn'],
    data: Object.assign({ days: [], open_dates: [], hold: { mode: 'hold', hours: 48, until: null }, payment_paragraph: 'A made-up payment paragraph.', payment_paragraph_label: C.payment_label }, both) } };
const GOOD = 'window.Stripe=function(){return{initEmbeddedCheckout:function(){return Promise.resolve({mount:function(t){document.querySelector(t).innerHTML="<div style=\\"height:600px\\">stripe test mount</div>"},destroy:function(){}})}}};';
const FAILS = { 'Stripe refuses to open the form': 'window.Stripe=function(){return{initEmbeddedCheckout:function(){return Promise.reject(new Error("x"))}}};',
  'the form breaks as it is put on the page': 'window.Stripe=function(){return{initEmbeddedCheckout:function(){return Promise.resolve({mount:function(){throw new Error("x")},destroy:function(){}})}}};',
  'Stripe\'s script never arrives': null, 'Stripe\'s script arrives empty': '' };

const serve = (root) => new Promise((done) => { const s = http.createServer((q, r) => {
  let p = decodeURIComponent(q.url.split(/[?#]/)[0]); if (p === '/elopement/offer') p = '/elopement-offer.html';
  fs.readFile(path.join(root, p), (e, d) => { if (e) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': TYPES[path.extname(p)] || 'application/octet-stream' }); r.end(d); }); }).listen(0, '127.0.0.1', () => done(s)); });

(async () => {
  const browser = await pw.chromium.launch({ executablePath: EXE }), srv = await serve(ROOT), origin = 'http://127.0.0.1:' + srv.address().port;
  async function open(phone, K, state) {
    const rec = { posts: 0, errors: [] }, ctx = await browser.newContext(Object.assign({}, pw.devices[phone], { defaultBrowserType: undefined, deviceScaleFactor: 2 }));
    await ctx.route('**/*', (route) => {
      const q = route.request(), u = new URL(q.url());
      if (u.origin === origin || SHOTS && /fonts\.(googleapis|gstatic)\.com$/.test(u.hostname)) return route.continue();
      const json = (o, s) => route.fulfill({ status: s || 200, contentType: 'application/json', headers: { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': 'Content-Type' }, body: JSON.stringify(o) });
      if (u.hostname === 'book.loxleyforest.com') {
        if (q.method() === 'OPTIONS' || u.pathname === '/v1/funnel') return json({ ok: true });
        if (u.pathname === '/v1/offer' && K === KINDS.offer || u.pathname === '/v1/invitation' && K === KINDS.invite) return json(K.data);
        if (u.pathname === K.post) { rec.posts++; return state.refuse ? json({ error: 'hold_unavailable' }, 503) : json({ token: TOKEN, client_secret: 'cs_test_err' }); }
        return json({ error: 'not found' }, 404);
      }
      if (u.hostname === 'js.stripe.com') return state.js === null ? route.abort() : route.fulfill({ contentType: 'text/javascript', body: state.js });
      return route.fulfill({ contentType: 'text/plain', body: '' });
    });
    const page = await ctx.newPage();
    page.on('pageerror', (e) => rec.errors.push(String(e)));
    await page.goto(origin + '/elopement/offer#' + K.hash);
    await page.waitForSelector(K.btn, { state: 'visible', timeout: 15000 });
    await page.waitForTimeout(200);
    return { ctx, page, rec };
  }
  const press = async (page, K) => { await page.tap(K.btn, { timeout: 3000 }); await page.waitForTimeout(600);
    let y = -1; for (let i = 0; i < 20; i++) { const n = await page.evaluate(() => scrollY); if (n === y) break; y = n; await page.waitForTimeout(150); } };   // the page has stopped moving
  const look = (page, K) => page.evaluate(([step, btn]) => {
    const drawn = (n) => !!n && n.getClientRects().length > 0, e = document.getElementById('eo-error'), r = e && e.getBoundingClientRect();
    return { line: e ? e.textContent.trim() : '', seen: drawn(e) && r.height > 0 && r.top >= 0 && r.bottom <= innerHeight, step: step.every((s) => drawn(document.querySelector(s))), gone: step.every((s) => !drawn(document.querySelector(s))),
      works: !document.querySelector(btn).disabled, form: document.getElementById('eo-pay').textContent, top: Math.round(document.getElementById('eo-pay').getBoundingClientRect().top), h: innerHeight };
  }, [K.step, K.btn]);
  const jobs = [], out = [];
  for (const phone of ['iPhone SE', 'iPhone 14']) for (const k of Object.keys(KINDS)) for (const f of Object.keys(FAILS).concat(['refused', 'opens'])) jobs.push([phone, k, f]);
  async function one(j) {
    const [phone, k, f] = j, K = KINDS[k], rows = out[jobs.indexOf(j)] = [], say = (c, w) => rows.push([!!c, phone + ', ' + K.what + ', ' + f + ': ' + w]);
    const state = f === 'refused' ? { js: GOOD, refuse: true } : { js: f === 'opens' ? GOOD : FAILS[f] };
    const { ctx, page, rec } = await open(phone, K, state);
    try {
      await press(page, K);
      const s = await look(page, K);
      if (f === 'opens') say(s.form === 'stripe test mount' && s.gone && !s.line && s.top >= -1 && s.top < s.h, 'the card form is on the screen, the step is put away, no error line ' + JSON.stringify(s));
      else {
        say(LINE.test(s.line) && s.seen, 'THE LINE IS ON THE SCREEN, whole' + (s.seen ? '' : ' (not seen; it reads "' + s.line + '")'));
        say(s.step && s.works && !s.form, 'the step is back on the page and its button works' + (s.step && s.works && !s.form ? '' : ' ' + JSON.stringify(s)));
        if (SHOTS && phone === 'iPhone 14') { fs.mkdirSync(SHOTS, { recursive: true }); await page.screenshot({ path: path.join(SHOTS, k + '-' + f.replace(/[^a-z]+/gi, '-') + '.png') }); }
        // the couple tries again and Stripe answers
        state.js = GOOD; state.refuse = false;
        await page.evaluate(() => { try { delete window.Stripe; } catch (e) {} });
        await press(page, K);
        const t = await look(page, K);
        say(t.form === 'stripe test mount' && t.gone && !t.line && rec.posts === 2, 'pressed again with Stripe answering: the card form opens, one request a press');
      }
      say(rec.errors.length === 0, 'no script error' + (rec.errors[0] ? ': ' + rec.errors[0] : ''));
    } catch (e) { say(false, 'could not go on: ' + String(e.message).split('\n')[0]); }
    await ctx.close();
  }
  const queue = jobs.slice();
  await Promise.all([0, 1, 2].map(async () => { while (queue.length) await one(queue.shift()); }));
  out.forEach((rows) => rows.forEach(([c, w]) => check(c, w)));
  await browser.close(); srv.close();
  console.log('\n' + ok + ' passed, ' + bad + ' failed'); process.exit(bad ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(1); });
