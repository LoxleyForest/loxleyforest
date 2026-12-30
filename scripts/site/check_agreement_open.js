#!/usr/bin/env node
/* THE AGREEMENT IS UNMISTAKABLE on a couple's private page (/elopement/offer). Mick, 2026-12-30, on his iPhone: "The
   agreement sat inside a scroll box right below my signature with no visual cue, so it looked missing at first glance."
   The box opened with his own letter, so an iPhone showed his sign-off and cut there, with no scroll bar.

     node scripts/site/check_agreement_open.js [old site root]      (SHOTS=dir keeps phone pictures)

   The engine's own agreement text (its canon on this machine, by git show), filled with a made-up couple. The hold step,
   the sign step and the confirmed page, outside and inside thirty days, and an offer on the older terms, at two iPhone
   sizes with a finger's swipe. With an old site root, the words, the order of the parts and what is posted are compared
   with it. Nothing leaves this machine (with SHOTS, the two Google font hosts). NOT SAFARI: Chromium with an iPhone's size, touch
   and name; there is no WebKit on this box. */
'use strict';
const http = require('http'), fs = require('fs'), path = require('path'), os = require('os');
const { spawnSync } = require('child_process');
let pw;
for (const p of [process.env.PLAYWRIGHT_CORE, path.join(__dirname, '..', 'logo', 'node_modules', 'playwright-core'), path.join(os.homedir(), 'work/loxleyforest/scripts/logo/node_modules/playwright-core'), 'playwright-core']) {
  if (!p) continue;
  try { pw = require(p); break; } catch (e) {}
}
if (!pw) { console.error('playwright-core not found (set PLAYWRIGHT_CORE)'); process.exit(2); }
const EXE = process.env.CHROME || path.join(os.homedir(), '.cache/ms-playwright/chromium-1243/chrome-linux64/chrome');
const ROOT = path.resolve(__dirname, '..', '..'), OLD = process.argv[2] ? path.resolve(process.argv[2]) : null, SHOTS = process.env.SHOTS || '';
const TYPES = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.png': 'image/png', '.jpg': 'image/jpeg' };
let ok = 0, bad = 0;
const check = (c, what) => { if (c) { ok++; console.log('  ok   ' + what); } else { bad++; console.log('  FAIL ' + what); } };
const C = JSON.parse(fs.readFileSync(path.join(__dirname, 'counsel_hold.json'), 'utf8')), N = C.numbers;

// ---- the agreement, the engine's canon, made-up fills
const g = spawnSync('git', ['-C', path.join(os.homedir(), 'work', 'loxley-rescue'), 'show', 'origin/main:canon/agreements/elopement-hosting.md'], { encoding: 'utf8' });
if (g.status !== 0) { console.error('the engine\'s agreement is not on this machine'); process.exit(2); }
const LETTER = 'Dear Ana and Luis,\n\nA made-up opening letter, as long as a real one tends to be. The bridge will be strung with lights, the laurel will be deep green, and the two of you will have the forest to yourselves.\n\nEverything we talked about is below, in plain words.\n\nWe cannot wait to meet you.\n\nMick';
const LAST = 'We will see you in the trees on';
const AG = { version: 'v-open', choices: [{ id: 'marketing-release', question: 'May we?', options: ['Yes, and we would be proud to', 'Yes, but please leave our names out of it', 'Not for now, ask us again when we have seen them'], default: 'Yes, and we would be proud to' }],
  text: g.stdout.replace('{{opening_letter}}', () => LETTER).replace('{{package_included}}', '- A made-up line\n- Another made-up line').replace(/May we\? `[^\n]*`/, 'May we? [[choice:marketing-release]]').replace(/\{\{(\w+)\}\}/g, (m, k) => 'made-up ' + k.replace(/_/g, ' ')) };
const TOKEN = 'tok-open-AbC123xyz789', TERMS = { deposit_pct: N.deposit_pct, hold_cents: N.hold_cents, hold_hours: N.hold_hours };
const base = (over) => Object.assign({ status: 'open', package: { key: 'the-vow', name: 'The Vow', includes: ['A made-up line'] }, check_in: '2027-05-14', check_out: '2027-05-16', nights: 2, greeting: 'Ana and Luis', extras: [], party: 2,
  lines: [{ label: 'The Vow', cents: 495000 }, { label: 'Taxes', cents: 80200 }], total_cents: 575200, modes: ['deposit'], retainer_cents: 148500, balance_cents: 426700, balance_due: '2027-04-14', due_today_cents: 73500,
  check_in_time: '3:00 p.m.', clearing: false, agreement: AG, sms: { phone_on_file: false } }, over);
const inside = { modes: ['full'], check_in: '2027-01-15', check_out: '2027-01-17', due_today_cents: 500200, balance_cents: 0, balance_due: null };
const hold = (state) => ({ staged_terms: TERMS, hold: { state, until: state === 'authorized' ? '2027-01-10T17:00:00+00:00' : null, hours: 48 } });
const STEPS = [
  ['hold-outside-30', 'hold', base(hold('none'))], ['hold-inside-30', 'hold', base(Object.assign({}, inside, hold('none')))],
  ['sign-outside-30', 'sign', base(hold('authorized'))], ['sign-inside-30', 'sign', base(Object.assign({}, inside, hold('authorized')))],
  ['sign-older-terms-outside-30', 'sign', base({ modes: ['deposit', 'full'], due_today_cents: undefined, sms: undefined })], ['sign-older-terms-inside-30', 'sign', base(Object.assign({}, inside, { due_today_cents: undefined, sms: undefined }))],
  ['confirmed-outside-30', 'done', base({ status: 'booked' })], ['confirmed-inside-30', 'done', base(Object.assign({}, inside, { status: 'booked' }))]];

const serve = (root) => new Promise((done) => { const s = http.createServer((q, r) => {
  let p = decodeURIComponent(q.url.split(/[?#]/)[0]); if (p === '/elopement/offer') p = '/elopement-offer.html';
  fs.readFile(path.join(root, p), (e, d) => { if (e) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': TYPES[path.extname(p)] || 'application/octet-stream' }); r.end(d); }); }).listen(0, '127.0.0.1', () => done(s)); });

async function open(browser, srv, phone, offer, opts) {
  opts = opts || {};
  const origin = 'http://127.0.0.1:' + srv.address().port, rec = { posts: [], errors: [] };
  const ctx = await browser.newContext(Object.assign({}, pw.devices[phone], { defaultBrowserType: undefined, deviceScaleFactor: 2 }));
  await ctx.route('**/*', (route) => {
    const q = route.request(), u = new URL(q.url());
    if (u.origin === origin || SHOTS && /fonts\.(googleapis|gstatic)\.com$/.test(u.hostname)) return route.continue();
    const json = (o, s) => route.fulfill({ status: s || 200, contentType: 'application/json', headers: { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': 'Content-Type' }, body: JSON.stringify(o) });
    if (u.hostname === 'book.loxleyforest.com') {
      if (q.method() === 'OPTIONS' || u.pathname === '/v1/funnel') return json({ ok: true });
      if (u.pathname === '/v1/offer') return json(offer);
      if (/^\/v1\/offer\/(hold|checkout)$/.test(u.pathname)) { rec.posts.push([u.pathname, JSON.parse(q.postData())]); return opts.refuse ? json({ error: 'x' }, 500) : json({ client_secret: 'cs_test_open' }); }
      return json({ error: 'not found' }, 404);
    }
    if (u.hostname === 'js.stripe.com') return route.fulfill({ contentType: 'text/javascript', body: opts.noStripe ? 'window.Stripe=function(){return{initEmbeddedCheckout:function(){return Promise.reject(new Error("x"))}}};'
      : 'window.Stripe=function(){return{initEmbeddedCheckout:function(){return Promise.resolve({mount:function(t){document.querySelector(t).innerHTML="<div style=\\"height:600px\\">stripe test mount</div>"},destroy:function(){}})}}};' });
    return route.fulfill({ contentType: 'text/plain', body: '' });
  });
  const page = await ctx.newPage();
  page.on('pageerror', (e) => rec.errors.push(String(e)));
  await page.goto(origin + '/elopement/offer#offer=' + TOKEN);
  await page.waitForFunction(() => { const b = document.querySelector('[data-eo-body]'); return (b && !b.hidden) || document.querySelector('.eo-done'); }, null, { timeout: 15000 });
  await page.waitForTimeout(250);
  return { ctx, page, rec };
}
const words = (page) => page.evaluate(() => document.querySelector('main').textContent.replace(/\s+/g, ' ').trim());
const inView = (page, sel) => page.evaluate((s) => { const n = document.querySelector(s); if (!n || !n.getClientRects().length) return false; const r = n.getBoundingClientRect(); return r.bottom > 0 && r.top < innerHeight; }, sel);
async function press(page, kind) {
  if (kind === 'sign') { await page.fill('#eo-name', 'Ana Example'); await page.tap('label[for="eo-tick"]'); }
  await page.tap(kind === 'sign' ? '#eo-paybtn' : '#eo-holdbtn'); await page.waitForTimeout(900);
}

(async () => {
  const browser = await pw.chromium.launch({ executablePath: EXE }), srv = await serve(ROOT), old = OLD ? await serve(OLD) : null;
  const jobs = [];
  for (const phone of ['iPhone SE', 'iPhone 14']) for (const s of STEPS) jobs.push([phone, s]);
  const lines = [];
  async function one([phone, [name, kind, offer]]) {
    const out = [], say = (c, w) => out.push([c, phone + ', ' + name + ': ' + w]);
    const { ctx, page, rec } = await open(browser, srv, phone, offer), text = await words(page);
    let before = null;
    if (old) before = await open(browser, old, phone, offer);
    if (before) say((await words(before.page)) === text, 'every word on the page is the old page\'s, in the same order');
    if (kind === 'done') say(!(await page.$('.gh-agreement')) && !(await page.$('#eo-paybtn')), 'the confirmed page has no agreement box and no button, as before');
    else {
      const m = await page.evaluate((last) => {
        const b = document.querySelector('.gh-agreement'), act = document.querySelector('.eo-sign'), inner = [];
        for (let n = b; n && n !== document.body; n = n.parentElement) if (/auto|scroll|hidden/.test(getComputedStyle(n).overflowY)) inner.push(n.className);
        b.querySelectorAll('*').forEach((n) => { if (/auto|scroll/.test(getComputedStyle(n).overflowY)) inner.push(n.tagName); });
        const end = [...b.querySelectorAll('p')].filter((p) => p.textContent.indexOf(last) === 0)[0], r = b.getBoundingClientRect();
        return { inner, clipped: b.scrollHeight > b.clientHeight + 1, end: !!end && end.getBoundingClientRect().bottom <= r.bottom, above: r.bottom <= act.getBoundingClientRect().top, side: document.documentElement.scrollWidth <= innerWidth, screens: +(r.height / innerHeight).toFixed(1) };
      }, LAST);
      say(!m.inner.length && !m.clipped && m.end, 'the whole agreement is open on the page, first line to last, nothing scrolls inside it (' + m.screens + ' phone screens)');
      say(m.above, 'it stands wholly above ' + (kind === 'sign' ? 'the name, the tick and the pay button' : 'the Hold button'));
      say(m.side, 'no sideways scroll');
      // a finger's swipe that starts on the agreement moves the page
      const swipe = async (p) => { await p.evaluate(() => { const b = document.querySelector('.gh-agreement'); scrollTo({ top: b.getBoundingClientRect().top + scrollY - 80, behavior: 'instant' }); }); await p.waitForTimeout(150);
        const y = await p.evaluate(() => scrollY), cdp = await p.context().newCDPSession(p);
        // a finger, touch by touch (Chromium's one-call gesture moves nothing here, even on a blank page)
        const touch = (type, y2) => cdp.send('Input.dispatchTouchEvent', { type, touchPoints: y2 === null ? [] : [{ x: 180, y: y2 }] });
        await touch('touchStart', 420); for (let k = 405; k >= 150; k -= 15) { await touch('touchMove', k); await p.waitForTimeout(8); } await touch('touchEnd', null); await p.waitForTimeout(200);
        return (await p.evaluate(() => scrollY)) - y; };
      if (SHOTS) for (const [w, p] of [['before', before && before.page], ['after', page]]) if (p) {
        fs.mkdirSync(SHOTS, { recursive: true });
        await p.evaluate(() => { const b = document.querySelector('.gh-agreement'); scrollTo({ top: b.getBoundingClientRect().top + scrollY - 150, behavior: 'instant' }); }); await p.waitForTimeout(300);
        await p.screenshot({ path: path.join(SHOTS, name + '-' + phone.replace(/ /g, '') + '-' + w + '.png') });
        await p.evaluate(() => { const b = document.querySelector('.eo-sign'); scrollTo({ top: b.getBoundingClientRect().top + scrollY - 330, behavior: 'instant' }); }); await p.waitForTimeout(200);
        await p.screenshot({ path: path.join(SHOTS, name + '-' + phone.replace(/ /g, '') + '-button-' + w + '.png') });
      }
      const moved = await swipe(page);
      say(moved > 180, 'a swipe that starts on the agreement moves the page (' + Math.round(moved) + ' px)');
      if (before) { const m0 = await swipe(before.page); out.push([null, phone + ', ' + name + ': the same swipe on the old page moved the page ' + Math.round(m0) + ' px']); }
      await press(page, kind);
      say(rec.posts.length === 1 && (await inView(page, '#eo-pay')) && !(await inView(page, '.gh-agreement')), 'the button works: one request, the card form in view, the agreement put away');
      if (before) { await press(before.page, kind); say(JSON.stringify(before.rec.posts) === JSON.stringify(rec.posts), 'and what is posted is the old page\'s, to the letter'); }
      // the two ways it can fail: the couple must still see what the page says
      for (const [why, o] of [['the engine refuses', { refuse: true }], ['the card form cannot open', { noStripe: true }]]) {
        const f = await open(browser, srv, phone, offer, o); await press(f.page, kind);
        const seen = await inView(f.page, '#eo-error');
        let was = '';
        if (old) { const fo = await open(browser, old, phone, offer, o); await press(fo.page, kind); was = await inView(fo.page, '#eo-error'); await fo.ctx.close(); }
        if (seen || was !== false) say(seen, why + ': the page\'s line about it is on the screen');
        else out.push([null, phone + ', ' + name + ': ' + why + ': the page\'s line about it is NOT on the screen, and it was not on the old page either']);
        await f.ctx.close();
      }
    }
    say(rec.errors.length === 0, 'no script error');
    if (before) await before.ctx.close();
    await ctx.close();
    lines.push([jobs.findIndex((j) => j[0] === phone && j[1][0] === name), out]);
  }
  const queue = jobs.slice();
  await Promise.all([0, 1, 2, 3].map(async () => { while (queue.length) await one(queue.shift()); }));
  lines.sort((a, b) => a[0] - b[0]).forEach(([, o]) => o.forEach(([c, w]) => (c === null ? console.log('  note ' + w) : check(c, w))));
  await browser.close(); srv.close(); if (old) old.close();
  console.log('\n' + ok + ' passed, ' + bad + ' failed'); process.exit(bad ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(1); });
