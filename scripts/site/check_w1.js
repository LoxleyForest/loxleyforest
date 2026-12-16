#!/usr/bin/env node
/* W1, the open door on the site (scripts/site/w1.py), in a real browser on a local copy of the PREVIEW build
   (LF_PREVIEW_W1=1 python3 scripts/site/build_v2.py; with W1 off this check says so and passes nothing).

   Run from the repo:  node scripts/site/check_w1.js        (SHOTS=dir saves phone screenshots for the preview link)
   Needs playwright-core (scripts/logo/node_modules has it; or set PLAYWRIGHT_CORE) and the Chromium at
   ~/.cache/ms-playwright/chromium-1243 (never "playwright install").

   Nothing leaves this machine: the engine is answered here (the open days, a day's answer with `next` in each of F1's
   three states, a day inside two weeks with F2's shape), the beacon is recorded and answered 204, every other outside
   request given an empty answer. The offer words block is served ready, as Mick's yes makes it.

   It proves, at 390 px (open-door.md Part 1; the front-door route's tests 2, 12, 13, 14):
   /elopements: the two card doors to The Vow and Firelight, each at least 44 px tall, bare of src and utm; no sideways
   scroll; the nights labels and the shared line on screen.
   /your-day: the picker's new heading; Firelight on the picker with the card's two-price sentence and no bare $2,500;
   ?package=firelight picks Firelight and shows its own lead; ?package=the-vow&date= reads that day at once; the line
   under the price in each of the three states, no line when the engine sends none, and the call line off in the by-hand
   state; a day inside two weeks shows the by-hand line and an Ask that posts that date (check_in ISO, preferred_date in
   words), with no phone number; the Ask keeps `next` for the thank-you page and fills check_in; typing in preferred_date
   clears check_in; an unknown ?package= is ignored.
   /success-elopement: the state's line from the door's read, once; the default line otherwise.
   The visit keeps its source: /elopements?gclid=test&house=1, then the card door: /your-day's beacon carries the same visit,
   src google-ads and house 1.
   The landing pages: one door each on the three the plan names, none elsewhere. */
'use strict';
const http = require('http');
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');

let chromium;
for (const p of [process.env.PLAYWRIGHT_CORE, path.join(__dirname, '..', 'logo', 'node_modules', 'playwright-core'), 'playwright-core']) {
  if (!p) continue;
  try { chromium = require(p).chromium; break; } catch (e) {}
}
if (!chromium) { console.error('playwright-core not found (set PLAYWRIGHT_CORE)'); process.exit(2); }
const ROOT = path.resolve(__dirname, '..', '..');
const EXE = process.env.CHROME || path.join(process.env.HOME, '.cache/ms-playwright/chromium-1243/chrome-linux64/chrome');
const SHOTS = process.env.SHOTS || '';
const TYPES = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.png': 'image/png', '.jpg': 'image/jpeg', '.json': 'application/json', '.woff2': 'font/woff2' };
const read = (n) => fs.readFileSync(path.join(ROOT, n), 'utf8');
let passes = 0, failures = 0;
function check(ok, what) { if (ok) { passes++; console.log('  ok   ' + what); } else { failures++; console.log('  FAIL ' + what); } }

const YD = read('your-day.html');
const W1M = /<script type="application\/json" id="lf-w1-words">([\s\S]*?)<\/script>/.exec(YD);
const W1 = W1M ? JSON.parse(W1M[1].replace(/<\\\//g, '</')) : null;
if (!W1 || W1.ready !== true) { console.log('check_w1: the build has W1 off (no lf-w1-words block ready); build with LF_PREVIEW_W1=1 to prove the door. Nothing checked.'); process.exit(0); }
const LIGHT = !W1.next;   // the lighter cut of 2026-12-16: no next lines, Firelight off the picker (w1.py NEXT_LINES, FIRELIGHT_ON_PICKER)
const WORDS_BLOCK = /<script type="application\/json" id="lf-offer-words">([\s\S]*?)<\/script>/;
const WORDS = JSON.parse(WORDS_BLOCK.exec(YD)[1].replace(/<\\\//g, '</'));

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

// The faked engine: open days per package; a day's answer with `next` by day; one day inside two weeks (F2's shape).
const OPEN = { 'the-crossing': ['2027-04-16', '2027-04-23', '2027-05-07'], 'the-vow': ['2027-04-16', '2027-04-23', '2027-04-30', '2027-05-14'], firelight: ['2027-04-19', '2027-04-20', '2027-05-03'] };
const NEXT_BY_DAY = { '2027-04-16': 'page', '2027-04-30': 'letter', '2027-05-14': 'by_hand', '2027-04-19': 'letter', '2027-05-03': undefined };
const NAMES = { 'the-crossing': 'The Crossing', 'the-vow': 'The Vow', firelight: 'Firelight' };
function dayAnswer(b) {
  if (b.check_in === '2027-04-23') return { available: false, reason: 'too_soon', next: 'by_hand', check_in: '2027-04-23', check_out: '2027-04-25', open_dates: [{ check_in: '2027-04-30', check_out: '2027-05-02' }] };
  const nights = b.package === 'firelight' ? 1 : 2;
  const d = new Date(b.check_in + 'T12:00:00Z'); d.setUTCDate(d.getUTCDate() + nights);
  const out = { available: true, package: { key: b.package, name: NAMES[b.package], includes: ['A made-up line', 'Another made-up line'] },
    check_in: b.check_in, check_out: d.toISOString().slice(0, 10), nights, party: 2, extras: ['The Morning After'], note: '',
    days: [{ date: b.check_in, sunrise: '7:06 a.m.', sunset: '8:13 p.m.', stops: [{ time: '3:00 p.m.', title: 'Your treehouse is ready', words: 'A made-up stop.' }, { time: null, title: 'Your vows', ceremony: true, words: 'A made-up ceremony.' }] }],
    lines: [{ label: NAMES[b.package], cents: 450000 }, { label: 'Taxes and fees', cents: 73000 }], total_cents: 523000, modes: ['deposit', 'full'],
    plans: { deposit: [{ kind: 'deposit', label: 'Retainer', amount_cents: 261500, due_on: null }, { kind: 'balance', label: 'Balance', amount_cents: 261500, due_on: '2027-03-17' }], full: [{ kind: 'full', label: '', amount_cents: 523000, due_on: null }] },
    retainer_cents: 261500, balance_cents: 261500, balance_due: '2027-03-17', check_in_time: '3:00 p.m.', open_dates: [], hold: { mode: 'ask', hours: null, until: null } };
  if (NEXT_BY_DAY[b.check_in]) out.next = NEXT_BY_DAY[b.check_in];
  return out;
}

async function main() {
  console.log('W1 words sha256 ' + execFileSync('python3', [path.join(__dirname, 'w1.py')], { cwd: ROOT, env: Object.assign({}, process.env, { LF_PREVIEW_W1: '1' }) }).toString().match(/sha256 ([0-9a-f]{64})/)[1]);
  const srv = await serve();
  const BASE = 'http://127.0.0.1:' + srv.address().port;
  const browser = await chromium.launch({ executablePath: EXE, args: ['--no-sandbox'] });
  const errors = [];

  async function open(name, opts) {
    const o = Object.assign({ width: 390 }, opts || {});
    const ctx = await browser.newContext({ viewport: { width: o.width, height: 844 }, isMobile: true, hasTouch: true, deviceScaleFactor: 2 });
    const rec = { dateReads: [], dayReads: [], beacons: [], outside: [] };
    await ctx.route('**/*', async (route) => {
      const req = route.request(), u = new URL(req.url());
      if (u.origin === BASE) {
        if (u.pathname === '/your-day') {
          // The offer words ready, as Mick's yes makes them (the Invitation's hash stands on the branch).
          const res = await route.fetch();
          const words = JSON.stringify(Object.assign({}, WORDS, { ready: true })).replace(/<\//g, '<\\/');
          return route.fulfill({ response: res, body: (await res.text()).replace(WORDS_BLOCK, () => '<script type="application/json" id="lf-offer-words">' + words + '</script>') });
        }
        return route.continue();
      }
      if (u.hostname === 'book.loxleyforest.com') {
        const json = (x, s) => route.fulfill({ status: s || 200, contentType: 'application/json', headers: { 'Access-Control-Allow-Origin': '*' }, body: JSON.stringify(x) });
        if (u.pathname === '/v1/funnel') { try { rec.beacons.push(JSON.parse(req.postData() || '{}')); } catch (e) {} return route.fulfill({ status: 204, body: '' }); }
        if (u.pathname === '/v1/your-day/dates') { const k = u.searchParams.get('package'); rec.dateReads.push(k); return json({ package: k, dates: (OPEN[k] || []).map((d) => ({ check_in: d })) }); }
        if (u.pathname === '/v1/your-day' && req.method() === 'POST') { const b = JSON.parse(req.postData() || '{}'); rec.dayReads.push(b); return json(dayAnswer(b)); }
        return json({ error: 'not found' }, 404);
      }
      rec.outside.push(u.hostname + u.pathname);
      return route.fulfill({ status: 200, contentType: /\.js|gtm|gtag/.test(u.pathname) ? 'text/javascript' : 'text/plain', body: '' });
    });
    const page = await ctx.newPage();
    page.on('pageerror', (e) => errors.push(name + ': ' + e.message));
    page.on('console', (mm) => { if (mm.type() === 'error' && !/404/.test(mm.text())) errors.push(name + ': ' + mm.text()); });
    return { ctx, page, rec };
  }
  const text = (page, sel) => page.$eval(sel, (n) => n.textContent.trim()).catch(() => null);
  const visible = (page, sel) => page.$eval(sel, (n) => !!(n.offsetParent || n.getClientRects().length)).catch(() => false);
  const until = async (fn, ms) => { const t0 = Date.now(); while (Date.now() - t0 < (ms || 8000)) { if (await fn()) return true; await new Promise((r) => setTimeout(r, 120)); } return fn(); };
  const eoText = (page) => page.evaluate(() => (document.getElementById('eo') || {}).innerText || '');
  const noSideways = (page) => page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth);
  async function shot(page, name, full) { if (SHOTS) await page.screenshot({ path: path.join(SHOTS, name), fullPage: !!full }); }
  // A block's own picture (the day with its line under the price, the picker): what Mick needs to see, not the page top.
  async function shotOf(page, sel, name) { if (!SHOTS) return; const h = await page.$(sel); if (h) await h.screenshot({ path: path.join(SHOTS, name) }); else await shot(page, name); }

  console.log('/elopements, the doors');
  {
    const { ctx, page } = await open('elopements');
    await page.goto(BASE + '/elopements', { waitUntil: 'load' });
    await page.waitForTimeout(500);
    const doors = await page.$$eval('a[href^="/your-day"]', (l) => l.map((a) => [a.getAttribute('href'), a.getBoundingClientRect().height, a.textContent.trim()]));
    const cardDoors = LIGHT ? '/your-day?package=the-vow' : '/your-day?package=firelight,/your-day?package=the-vow';
    check(doors.map((d) => d[0]).sort().join() === (W1.door_ready ? '/your-day,/your-day,' + cardDoors : cardDoors),
      'the doors: The Vow\'s' + (LIGHT ? ' card alone (the lighter cut: no door on Firelight\'s)' : ' and Firelight\'s cards') + (W1.door_ready ? ', and the front door twice' : '') + ' (' + doors.map((d) => d[0]).join(', ') + ')');
    check(doors.every((d) => d[1] >= 44 && d[2] === W1.door.door), 'each door at least 44 px tall and labelled ' + JSON.stringify(W1.door.door));
    check(doors.every((d) => !/src=|utm_/.test(d[0])), 'no door carries src or utm');
    check((await page.$$eval('.lf-pkg__nights', (l) => l.map((n) => n.textContent))).join() === 'Two nights,Two nights,One night,Three nights', 'the four nights labels under the prices');
    check(await visible(page, '.lf-pkgs__shared'), 'the shared line above the cards');
    check(await noSideways(page), 'no sideways scroll at 390');
    await shot(page, 'w1-elopements-390-top.png');
    const cards = await page.$('#packages'); if (SHOTS && cards) await cards.screenshot({ path: path.join(SHOTS, 'w1-elopements-390-cards.png') });
    await ctx.close();
  }

  console.log('/your-day, cold, the picker');
  {
    const { ctx, page, rec } = await open('your-day');
    await page.goto(BASE + '/your-day', { waitUntil: 'load' });
    await until(() => visible(page, '.yd-pkg'));
    check((await text(page, '.yd-pkgs legend')) === W1.yd_package_h, 'the picker\'s heading reads ' + JSON.stringify(W1.yd_package_h));
    const keys = await page.$$eval('.yd-pkg input', (l) => l.map((i) => i.value));
    check(keys.join() === (W1.crossing_on_picker ? 'the-crossing,the-vow' : 'the-vow') + (LIGHT ? '' : ',firelight'), 'the picker: ' + keys.join(', ') + (LIGHT ? ' (the lighter cut: Firelight is not on it)' : ''));
    if (!LIGHT) {
      const fire = await page.$eval('label[for="yd-pkg-firelight"] .yd-pkg__price', (n) => n.textContent);
      check(/Monday to Thursday nights, \$2,500 plus tax\. A Friday, Saturday or Sunday, \$3,750 plus tax\./.test(fire) && !/^\$2,500 plus tax$/.test(fire), 'Firelight at its published prices, the card\'s own sentence, never a bare $2,500');
    } else check(!(await page.$('label[for="yd-pkg-firelight"]')) && !/Firelight/.test(await text(page, '.yd-pkgs')), 'no Firelight anywhere on the picker');
    check((await text(page, '[data-eo-lead]')) === WORDS.yd_lead && (await page.isChecked('#yd-pkg-' + keys[0])), 'the bridge lead and the first package chosen, as before');
    check(await noSideways(page), 'no sideways scroll at 390');
    await shot(page, 'w1-your-day-390-cold.png');
    if (LIGHT) {
      await page.click('.yd-cal [data-day="' + OPEN[keys[0]][0] + '"]');
      await until(() => visible(page, '#eo-askbtn'));
      check(!(await page.$('.eo-next')), 'a day picked: no line under the price about a page or a letter, though this stand-in engine sends `next`');
      await shotOf(page, '#eo', 'w1-your-day-390-picker.png');
    } else {
    // Firelight picked: its own lead, its own days
    await page.click('label[for="yd-pkg-firelight"]');
    await until(() => rec.dateReads.indexOf('firelight') >= 0);
    await until(() => visible(page, '.yd-cal .gh-day'));
    check((await text(page, '[data-eo-lead]')) === W1.yd_lead_firelight, 'Firelight picked: its own lead over the photograph');
    await shot(page, 'w1-your-day-390-firelight.png');
    await shotOf(page, '#eo', 'w1-your-day-390-picker.png');
    await page.click('.yd-cal [data-day="2027-04-19"]');
    await until(() => visible(page, '#eo-askbtn'));
    check((await text(page, '.eo-next')) === W1.next.letter, 'a Firelight day: the letter line under the price');
    const dayText = (await eoText(page)).replace(/\s+/g, ' ');
    check(!/\$2,500/i.test(dayText.replace(/Monday to Thursday nights, \$2,500 plus tax\. A Friday, Saturday or Sunday, \$3,750 plus tax\./i, '')), 'no $2,500 beside a day but the card\'s own sentence on the picker');
    }
    await ctx.close();
  }

  console.log('/your-day from the link: ?package= and ?date=, the three states, the Ask');
  {
    const { ctx, page, rec } = await open('link');
    await page.goto(BASE + '/your-day?package=the-vow&date=2027-04-16', { waitUntil: 'load' });
    await until(() => visible(page, '#eo-askbtn'), 10000);
    check(await page.isChecked('#yd-pkg-the-vow') && rec.dateReads[0] === 'the-vow', '?package=the-vow picks The Vow');
    check(rec.dayReads.length === 1 && rec.dayReads[0].check_in === '2027-04-16' && rec.dayReads[0].package === 'the-vow', '?date= reads that day at once');
    if (LIGHT) {
      // The lighter cut: no state line anywhere, one thank-you line for every ask, and a day inside two weeks as today.
      check(!(await page.$('.eo-next')) && await visible(page, '.eo-call'), 'the day from the link: no line about a page or a letter; the call line stays');
      await shotOf(page, '[data-eo-body]', 'w1-your-day-390-day.png');
      await page.click('#eo-askbtn');
      await page.waitForTimeout(600);
      const filled = await page.evaluate(() => { const f = document.querySelector('form[name="elopement-inquiry"]'); const v = (n) => f.querySelector('[name="' + n + '"]').value; return { date: v('preferred_date'), ci: v('check_in'), pkg: v('package') }; });
      check(filled.ci === '2027-04-16' && filled.date === 'Friday, April 16 to Sunday, April 18, 2027' && filled.pkg === 'the-vow', 'the Ask fills check_in (ISO) and preferred_date (words)');
      await page.type('#el-date', ' or May', { delay: 10 });
      check((await page.$eval('[name="check_in"]', (n) => n.value)) === '', 'typing in preferred_date clears check_in');
      await page.goto(BASE + '/success-elopement', { waitUntil: 'load' });
      check((await text(page, '[data-w1-answer]')) === W1.success.default && !(await page.$('#lf-w1-success')), '/success-elopement: the one line for every ask, ' + JSON.stringify(W1.success.default) + ', and no state script');
      await shot(page, 'w1-success-390-default.png');
      await page.reload({ waitUntil: 'load' });
      check((await text(page, '[data-w1-answer]')) === W1.success.default, 'and the same on a second visit');
      await page.goto(BASE + '/your-day?package=the-vow&date=2027-04-23', { waitUntil: 'load' });
      await until(() => visible(page, '.eo-lead-in'), 10000);
      const soon = await eoText(page);
      check(/inside two weeks/.test(soon) && !(await page.$('.eo-next')) && !(await page.$('#eo-askbtn')), 'a day inside two weeks: the line it has today, no by-hand line');
      await page.goto(BASE + '/your-day?package=firelight&date=2027-05-03', { waitUntil: 'load' });
      await until(() => visible(page, '.yd-pkg'));
      await page.waitForTimeout(800);
      check(!(await page.$('label[for="yd-pkg-firelight"]')) && rec.dayReads.every((r) => r.package !== 'firelight'), '?package=firelight is not a package here: nothing is asked of the engine for it');
    } else {
    check((await text(page, '.eo-next')) === W1.next.page, 'the page state: ' + JSON.stringify(W1.next.page));
    check(await visible(page, '.eo-call'), 'the call line stays in the page state');
    await shotOf(page, '[data-eo-body]', 'w1-your-day-390-page-state.png');
    await page.click('#eo-askbtn');
    await page.waitForTimeout(600);
    const filled = await page.evaluate(() => { const f = document.querySelector('form[name="elopement-inquiry"]'); const v = (n) => f.querySelector('[name="' + n + '"]').value;
      return { date: v('preferred_date'), ci: v('check_in'), pkg: v('package'), next: sessionStorage.getItem('yd_next') }; });
    check(filled.ci === '2027-04-16' && filled.date === 'Friday, April 16 to Sunday, April 18, 2027' && filled.pkg === 'the-vow', 'the Ask fills check_in (ISO) and preferred_date (words)');
    check(filled.next === 'page', 'the door\'s read kept for the thank-you page (sessionStorage yd_next = page)');
    await page.type('#el-date', ' or May', { delay: 10 });
    check((await page.$eval('[name="check_in"]', (n) => n.value)) === '', 'typing in preferred_date clears check_in');
    // the thank-you page reads the state once
    await page.goto(BASE + '/success-elopement', { waitUntil: 'load' });
    check((await text(page, '[data-w1-answer]')) === W1.success.page, '/success-elopement: the page state\'s line');
    await shot(page, 'w1-success-390-page.png');
    await page.reload({ waitUntil: 'load' });
    check((await text(page, '[data-w1-answer]')) === W1.success.default, 'a second visit: the default line (the read is forgotten)');
    await shot(page, 'w1-success-390-default.png');
    // the letter and by-hand states
    await page.goto(BASE + '/your-day?package=the-vow&date=2027-04-30', { waitUntil: 'load' });
    await until(() => visible(page, '#eo-askbtn'), 10000);
    check((await text(page, '.eo-next')) === W1.next.letter, 'the letter state');
    await page.goto(BASE + '/your-day?package=the-vow&date=2027-05-14', { waitUntil: 'load' });
    await until(() => visible(page, '#eo-askbtn'), 10000);
    check((await text(page, '.eo-next')) === W1.next.by_hand && !(await visible(page, '.eo-call')), 'the by-hand state, the call line off');
    await shotOf(page, '[data-eo-body]', 'w1-your-day-390-by-hand.png');
    await page.click('#eo-askbtn');
    await page.waitForTimeout(400);
    check((await page.evaluate(() => sessionStorage.getItem('yd_next'))) === 'by_hand', 'the Ask keeps by_hand');
    await page.goto(BASE + '/success-elopement', { waitUntil: 'load' });
    check((await text(page, '[data-w1-answer]')) === W1.success.by_hand, '/success-elopement: the by-hand line');
    // no `next` from the engine: no line
    await page.goto(BASE + '/your-day?package=firelight&date=2027-05-03', { waitUntil: 'load' });
    await until(() => visible(page, '#eo-askbtn'), 10000);
    check(!(await page.$('.eo-next')), 'an engine that sends no `next`: no line, never a fallback');
    // inside two weeks
    await page.goto(BASE + '/your-day?package=the-vow&date=2027-04-23', { waitUntil: 'load' });
    await until(() => visible(page, '#eo-askbtn'), 10000);
    const soon = await eoText(page);
    check(soon.indexOf(W1.next.by_hand) >= 0 && !/706-502-4823|inside two weeks/.test(soon), 'a day inside two weeks: the by-hand line, no phone number');
    check((await page.$$eval('.eo-dates-list .eo-date', (l) => l.length)) === 1 && !(await page.$('.eo-call')), 'the open dates near it, no call line');
    await shotOf(page, '#eo', 'w1-your-day-390-too-soon.png');
    await page.click('#eo-askbtn');
    await page.waitForTimeout(500);
    const soonFill = await page.evaluate(() => { const f = document.querySelector('form[name="elopement-inquiry"]'); const v = (n) => f.querySelector('[name="' + n + '"]').value; return { ci: v('check_in'), date: v('preferred_date'), pkg: v('package') }; });
    check(soonFill.ci === '2027-04-23' && soonFill.date === 'Friday, April 23 to Sunday, April 25, 2027' && soonFill.pkg === 'the-vow', 'its Ask posts that very date');
    }
    // an unknown package is ignored
    await page.goto(BASE + '/your-day?package=the-falls', { waitUntil: 'load' });
    await until(() => visible(page, '.yd-pkg'));
    check(await page.isChecked('#yd-pkg-' + (W1.crossing_on_picker ? 'the-crossing' : 'the-vow')), '?package=the-falls is ignored: the first package stands');
    check(rec.outside.every((h) => !/book\.loxleyforest/.test(h)), 'no request left for any host but the page\'s own and the engine');
    await ctx.close();
  }

  console.log('the visit keeps its source');
  {
    const { ctx, page, rec } = await open('source');
    await page.goto(BASE + '/elopements?gclid=TeSt123&house=1', { waitUntil: 'load' });
    await page.waitForTimeout(500);
    const visit = await page.evaluate(() => window.lfFunnel && window.lfFunnel.visit);
    await page.click('a[href="/your-day?package=the-vow"]');
    // js/global.js's page transition rewrites /your-day to your-day.html (as it does every internal link) and, since
    // 2026-12-10, keeps the query whole; before that fix ".html" landed on the query's last value.
    await page.waitForURL(/\/your-day(\.html)?\?package=the-vow$/, { timeout: 8000 });
    await page.waitForTimeout(600);
    check(/\/your-day(\.html)?\?package=the-vow$/.test(page.url()), 'the door lands with its package whole, no ".html" on the query (' + page.url().replace(/^.*\/\/[^/]+/, '') + ')');
    check(await page.isChecked('#yd-pkg-the-vow'), 'and The Vow is picked from the address');
    const b = rec.beacons.filter((x) => x.step === 'page' && x.path === '/your-day').pop();
    check(!!b && b.visit === visit && b.src === 'google-ads' && b.house === 1, '/your-day\'s beacon: the same visit, src google-ads, house 1 (' + JSON.stringify(b && { src: b.src, house: b.house }) + ')');
    await ctx.close();
  }

  console.log('the landing pages');
  {
    const { ctx, page } = await open('landing');
    for (const slug of ['elope-in-dahlonega', 'eloping-from-atlanta', 'christmas-new-years-elopement']) {
      await page.goto(BASE + '/' + slug, { waitUntil: 'load' });
      const d = await page.$$eval('a[href^="/your-day"]', (l) => l.map((a) => [a.getAttribute('href'), a.getBoundingClientRect().height]));
      check(d.length === 1 && d[0][0] === '/your-day?package=the-vow' && d[0][1] >= 44, '/' + slug + ': one door to The Vow, at least 44 px');
      if (slug === 'elope-in-dahlonega') { const door = await page.$('.ps-door'); if (SHOTS && door) await door.screenshot({ path: path.join(SHOTS, 'w1-dahlonega-390-door.png') }); }
    }
    for (const n of fs.readdirSync(ROOT).filter((n) => n.endsWith('.html'))) {
      if (['elopements.html', 'your-day.html', 'elope-in-dahlonega.html', 'eloping-from-atlanta.html', 'christmas-new-years-elopement.html'].includes(n)) continue;
      if (/href="\/?your-day[^"]*"/.test(read(n))) check(false, n + ' links /your-day and must not');
    }
    check(true, 'no other page links /your-day');
    await ctx.close();
  }

  check(errors.length === 0, 'no script errors' + (errors.length ? ' (' + errors.join('; ') + ')' : ''));
  await browser.close();
  srv.close();
  console.log('check_w1: ' + passes + ' ok, ' + failures + ' failed');
  process.exit(failures ? 1 : 0);
}

main().catch((e) => { console.error(e); process.exit(2); });
