#!/usr/bin/env node
/* Weekends kept for couples on the plain-stay picker (js/gatehouse.js, scripts/site/kept.py), in a real browser on a local
   copy, the engine answered here (its "kept" list beside "nights", and a 409 kept_for_couples on a quote), nothing leaving
   this machine. Run: node scripts/site/check_kept.js   (SHOTS=dir saves a phone screenshot)
   Proves, at 390 px on /book:
   OFF, the committed build (no lf-kept-words block): no page carries the block; with the engine sending "kept" a kept night
   is still a closed day, untappable, and no "kept" beacon is sent: the page is today's.
   ON (the block injected here, as the build writes it once Mick's hash names the Writer's line; the line used is a marked
   placeholder, not words): a kept night is tappable; a tap shows the line with the release day written as a date, sends
   quote_refused with reason kept and the night (no name, no address), prices nothing and asks no quote; an open night
   still prices; a kept night as a check-out morning ends a stay as any other; a stay through a kept night is refused with
   the line; a quote the engine refuses with kept_for_couples shows the line and is counted; with the engine's list absent
   nothing is kept. */
'use strict';
const http = require('http'), fs = require('fs'), path = require('path');
let chromium;
for (const p of [process.env.PLAYWRIGHT_CORE, path.join(__dirname, '..', 'logo', 'node_modules', 'playwright-core'), 'playwright-core']) { if (!p) continue; try { chromium = require(p).chromium; break; } catch (e) {} }
if (!chromium) { console.error('playwright-core not found (set PLAYWRIGHT_CORE)'); process.exit(2); }
const ROOT = path.resolve(__dirname, '..', '..');
const EXE = process.env.CHROME || path.join(process.env.HOME, '.cache/ms-playwright/chromium-1243/chrome-linux64/chrome');
const SHOTS = process.env.SHOTS || '';
const TYPES = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.png': 'image/png' };
let ok = 0, bad = 0;
function check(c, what) { if (c) { ok++; console.log('  ok   ' + what); } else { bad++; console.log('  FAIL ' + what); } }
const LINE = '[SLOT] kept for weddings, opens {{until}}';
const BLOCK = '  <script type="application/json" id="lf-kept-words">' + JSON.stringify({ line: LINE }) + '</script>\n';
function day(n) { const d = new Date(); d.setHours(12, 0, 0, 0); d.setDate(d.getDate() + n); return d.toISOString().slice(0, 10); }
const dow = (s) => new Date(s + 'T12:00:00').getDay();
let F = 20; while (dow(day(F)) !== 5) F++;           // a Friday about three weeks out, and its Saturday: the kept weekend
const FRI = day(F), SAT = day(F + 1), THU = day(F - 1), WED = day(F - 2), SUN = day(F + 2), REL = day(F - 14);
const long = (s) => new Date(s + 'T12:00:00').toLocaleDateString('en-US', { weekday: 'long', month: 'long', day: 'numeric', year: 'numeric' });
function nights(withKept) {
  const out = [];
  for (let i = 1; i <= 90; i++) { const n = day(i); if (n === FRI || n === SAT) continue; out.push({ night: n, rate_cents: 39900, min_stay: 1 }); }
  const r = { nights: out };
  if (withKept) r.kept = [{ night: FRI, release: REL }, { night: SAT, release: REL }];
  return r;
}
function quote(ci, co) { const n = Math.round((new Date(co) - new Date(ci)) / 864e5), t = n * 39900 + 9000; return { quote: { nights: n, total_cents: t, lines: [{ label: n + ' nights', cents: n * 39900 }] }, modes: ['full'], promise: {}, plans: { full: [{ amount_cents: t }] }, summary: {} }; }

const built = fs.readdirSync(ROOT).filter((n) => n.endsWith('.html')).filter((n) => /lf-kept-words/.test(fs.readFileSync(path.join(ROOT, n), 'utf8')));
check(built.length === 0 || process.env.LF_PREVIEW_KEPT === '1', 'no built page carries the kept block while the slot is empty (' + built.length + ')');

const srv = http.createServer((req, res) => { let p = decodeURIComponent(req.url.split(/[?#]/)[0]); let f = path.join(ROOT, p); if (!path.extname(f) && fs.existsSync(f + '.html')) f += '.html'; fs.readFile(f, (e, d) => { if (e) { res.writeHead(404); return res.end(); } res.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); res.end(d); }); });
srv.listen(0, '127.0.0.1', async () => {
  const BASE = 'http://127.0.0.1:' + srv.address().port;
  const browser = await chromium.launch({ executablePath: EXE, args: ['--no-sandbox'] });
  const errors = [];
  async function visitor(o) {
    const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, deviceScaleFactor: 2 });
    const rec = { beacons: [], quotes: [] };
    await ctx.route('**/*', async (route) => {
      const req = route.request(), u = new URL(req.url());
      if (u.origin === BASE) {
        if (o.words && u.pathname === '/book') { const r = await route.fetch(); return route.fulfill({ response: r, body: (await r.text()).replace('</body>', BLOCK + '</body>') }); }
        return route.continue();
      }
      if (u.hostname === 'book.loxleyforest.com') {
        const json = (x, s) => route.fulfill({ status: s || 200, contentType: 'application/json', headers: { 'Access-Control-Allow-Origin': '*' }, body: JSON.stringify(x) });
        if (u.pathname === '/v1/funnel') { try { rec.beacons.push(JSON.parse(req.postData() || '{}')); } catch (e) {} return route.fulfill({ status: 204, body: '' }); }
        if (u.pathname === '/v1/availability') return json(nights(o.kept));
        if (u.pathname === '/v1/quote') { const ci = u.searchParams.get('check_in'), co = u.searchParams.get('check_out'); rec.quotes.push(ci + '/' + co);
          if (o.refuse && ci === o.refuse) return json({ error: long(SUN) + ' is not open for booking.', code: 'kept_for_couples', night: SUN, release: REL }, 409);
          return json(quote(ci, co)); }
        return json({}, 404);
      }
      return route.fulfill({ status: 200, contentType: /\.js|gtm|gtag/.test(u.pathname) ? 'text/javascript' : 'text/plain', body: '' });
    });
    const page = await ctx.newPage();
    page.on('pageerror', (e) => errors.push(e.message));
    await page.goto(BASE + '/book' + (o.query || ''), { waitUntil: 'load' });
    await page.waitForSelector('#gatehouse:not(.gh-loading)', { timeout: 15000 });
    await page.waitForTimeout(500);
    return { ctx, page, rec };
  }
  async function show(page, d) { for (let i = 0; i < 6; i++) { if (await page.$eval('.gh-calendar [data-day="' + d + '"]', (b) => b.getClientRects().length > 0).catch(() => false)) return; await page.click('.gh-arrow[aria-label="Later months"]'); await page.waitForTimeout(150); } }
  const btn = (page, d) => page.$eval('.gh-calendar [data-day="' + d + '"]', (b) => ({ off: b.disabled, cls: b.className }));
  const note = (page) => page.$eval('.gh-note', (n) => n.textContent);
  const kept = (rec) => rec.beacons.filter((b) => b.step === 'quote_refused' && b.reason === 'kept');

  console.log('off: the engine sends "kept", the page has no words');
  { const { ctx, page, rec } = await visitor({ kept: true, words: false });
    await show(page, FRI); const b = await btn(page, FRI);
    check(b.off && /gh-day--taken/.test(b.cls) && !/gh-day--kept/.test(b.cls), 'a kept night is a closed day, untappable, as today');
    check(kept(rec).length === 0, 'no "kept" beacon'); await ctx.close(); }

  console.log('on: the words on the page, the engine sends "kept"');
  { const { ctx, page, rec } = await visitor({ kept: true, words: true });
    await show(page, FRI); const b = await btn(page, FRI);
    check(!b.off && /gh-day--kept/.test(b.cls) && /gh-day--taken/.test(b.cls), 'a kept night is tappable and still drawn as not open');
    await page.click('.gh-calendar [data-day="' + FRI + '"]'); await page.waitForTimeout(400);
    check((await note(page)) === LINE.replace('{{until}}', long(REL)), 'the tap shows the line, the release day as a date (' + long(REL) + ')');
    const k = kept(rec);
    check(k.length === 1 && k[0].check_in === FRI && !!k[0].visit && !('name' in k[0]) && !('email' in k[0]) && Object.keys(k[0]).every((x) => ['visit', 'step', 'unit', 'src', 'check_in', 'reason', 'house'].includes(x)), 'one quote_refused, reason kept, the night, the visit; no name, no address (' + Object.keys(k[0] || {}).join(',') + ')');
    check(rec.quotes.length === 0 && !(await page.$('dd.gh-total')), 'nothing priced, no quote asked (' + rec.quotes.length + ' quotes)');
    if (SHOTS) await page.screenshot({ path: path.join(SHOTS, 'kept-390.png') });
    await page.click('.gh-calendar [data-day="' + SAT + '"]'); await page.waitForTimeout(300);
    check(kept(rec).length === 2 && kept(rec)[1].check_in === SAT, 'the Saturday the same');
    // an open stay that ends on the kept Friday morning: Thursday to Friday
    await page.click('.gh-calendar [data-day="' + THU + '"]'); await page.waitForTimeout(200);
    await page.click('.gh-calendar [data-day="' + FRI + '"]'); await page.waitForTimeout(700);
    check(rec.quotes.join() === THU + '/' + FRI && kept(rec).length === 2, 'a stay may end on the kept Friday morning: Thursday to Friday is priced, not turned away');
    // a stay through the kept night: Wednesday, then Sunday
    await page.click('.gh-clear'); await page.waitForTimeout(200);
    await page.click('.gh-calendar [data-day="' + WED + '"]'); await page.waitForTimeout(200);
    const sun = await btn(page, SUN);
    check(sun.off || !/endable/.test(sun.cls), 'a check-out past the kept weekend is not offered from a Wednesday');
    await ctx.close(); }

  console.log('on: a link whose dates run through a kept night');
  { const { ctx, page, rec } = await visitor({ kept: true, words: true, query: '?checkIn=' + THU + '&checkOut=' + SUN });
    const n = await note(page);
    check(n.indexOf(LINE.replace('{{until}}', long(REL))) >= 0 && rec.quotes.length === 0, 'the dates in the link are refused with the line');
    check(kept(rec).length === 1 && kept(rec)[0].check_in === FRI, 'and counted once, for the first kept night'); await ctx.close(); }

  console.log('on: the engine refuses a quote with kept_for_couples');
  { const { ctx, page, rec } = await visitor({ kept: false, words: true, refuse: SUN });
    await show(page, SUN);
    await page.click('.gh-calendar [data-day="' + SUN + '"]'); await page.waitForTimeout(200);
    await page.click('.gh-calendar [data-day="' + day(F + 3) + '"]'); await page.waitForTimeout(800);
    check((await note(page)) === LINE.replace('{{until}}', long(REL)), 'the refused quote shows the line, read from the code, not the sentence');
    check(kept(rec).length === 1 && kept(rec)[0].check_in === SUN, 'and is counted with the night the engine named'); await ctx.close(); }

  console.log('on: the engine\'s switch off (no "kept" key)');
  { const { ctx, page, rec } = await visitor({ kept: false, words: true });
    await show(page, FRI); const b = await btn(page, FRI);
    check(b.off && !/gh-day--kept/.test(b.cls) && kept(rec).length === 0, 'nothing is kept: the Friday is a closed day'); await ctx.close(); }

  // /manage, a guest's own move (the Chief, 2026-12-15): the same slot line at the tap and on the engine's refusal.
  console.log('on: a guest\'s own move on /manage');
  for (const words of [true, false]) {
    const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, deviceScaleFactor: 2 });
    const STAY = { status: 'reserved', check_in: day(F + 9), check_out: day(F + 11), guests: 2, total_cents: 150000, paid_cents: 37500, payments: [],
      can_move: true, can_cancel: true, reschedules_used: 0, change_until: day(F + 2), manage_token: 'T' };
    const beacons = [];
    await ctx.route('**/*', async (route) => {
      const req = route.request(), u = new URL(req.url());
      if (u.origin === BASE) {
        if (words && u.pathname === '/manage') { const r = await route.fetch(); return route.fulfill({ response: r, body: (await r.text()).replace('</body>', BLOCK + '</body>') }); }
        return route.continue();
      }
      if (u.hostname === 'book.loxleyforest.com') {
        const json = (x, st) => route.fulfill({ status: st || 200, contentType: 'application/json', headers: { 'Access-Control-Allow-Origin': '*' }, body: JSON.stringify(x) });
        if (u.pathname === '/v1/funnel') { try { beacons.push(JSON.parse(req.postData() || '{}')); } catch (e) {} return route.fulfill({ status: 204, body: '' }); }
        if (u.pathname === '/v1/stay') return json(STAY);
        if (u.pathname === '/v1/availability') return json(nights(true));
        if (u.pathname === '/v1/move/quote') return json({ error: long(SUN) + ' is not open for booking.', code: 'kept_for_couples', night: SUN, release: REL }, 409);
        return json({ error: 'not found' }, 404);
      }
      return route.fulfill({ status: 200, contentType: /\.js|gtm|gtag/.test(u.pathname) ? 'text/javascript' : 'text/plain', body: '' });
    });
    const page = await ctx.newPage();
    page.on('pageerror', (e) => errors.push('manage: ' + e.message));
    await page.goto(BASE + '/manage#token=T', { waitUntil: 'load' });
    await page.waitForSelector('#gh-move button', { timeout: 15000 });
    await page.click('#gh-move button');
    await page.waitForSelector('#gh-move .gh-calendar', { timeout: 15000 });
    await show(page, FRI);
    const b = await btn(page, FRI);
    if (words) {
      check(!b.off && /gh-day--kept/.test(b.cls), '/manage: a kept night is tappable on the move calendar');
      await page.click('#gh-move .gh-calendar [data-day="' + FRI + '"]'); await page.waitForTimeout(300);
      check((await page.$eval('#gh-move .gh-note', (n) => n.textContent)) === LINE.replace('{{until}}', long(REL)), '/manage: the tap shows the same line');
      await page.click('#gh-move .gh-calendar [data-day="' + SUN + '"]'); await page.waitForTimeout(200);
      await page.click('#gh-move .gh-calendar [data-day="' + day(F + 3) + '"]'); await page.waitForTimeout(800);
      check((await page.$eval('#gh-move .gh-error', (n) => n.textContent).catch(() => '')) === LINE.replace('{{until}}', long(REL)), '/manage: a move the engine refuses as kept shows the line, read from the code');
      check(beacons.filter((x) => x.reason === 'kept').length === 0, '/manage: no beacon from a move (the count is the plain-stay picker\'s)');
    } else {
      check(b.off && !/gh-day--kept/.test(b.cls), '/manage without the words: a kept night is a closed day, as today');
    }
    await ctx.close();
  }

  check(errors.length === 0, 'no script errors' + (errors.length ? ' (' + errors.join('; ') + ')' : ''));
  await browser.close(); srv.close();
  console.log('check_kept: ' + ok + ' ok, ' + bad + ' failed');
  process.exit(bad ? 1 : 0);
});
