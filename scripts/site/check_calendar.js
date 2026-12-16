#!/usr/bin/env node
/* The calendar's opening month (the presentation route's G1; js/gatehouse.js, behind the mark body data-lf-pr), in a real
   browser, the engine answered here, nothing leaving this machine.

   OFF, against main:   MAIN_ROOT=<a checkout of main> node scripts/site/check_calendar.js
     Opens /book, /treehouses and the home page from main's files and from this tree's (the committed, switched-off
     build) with the same three calendars from the engine (a thin month, a full month, a month with one night left) and
     requires, byte for byte: the months shown; every day's class, whether it can be tapped, and its price; and, after a
     tap on a first night and a last, the note, the link and the quote the page asked the engine for.
   ON:                  PR_ROOT=<a copy built with LF_PREVIEW_PRESENTATION=1> node scripts/site/check_calendar.js
     Five or fewer open nights left this month: the calendar opens on next month, the arrow back to this one. Six or
     more: this month. A day already past is plain and not tappable; a taken night ahead is still struck. A month or
     dates in the link still decide. A date pick in the opened month prices as ever. /manage's move calendar is not
     touched (it is not one of the pages named). */
'use strict';
const http = require('http'), fs = require('fs'), path = require('path');
let chromium;
for (const p of [process.env.PLAYWRIGHT_CORE, path.join(__dirname, '..', 'logo', 'node_modules', 'playwright-core'), 'playwright-core']) { if (!p) continue; try { chromium = require(p).chromium; break; } catch (e) {} }
if (!chromium) { console.error('playwright-core not found (set PLAYWRIGHT_CORE)'); process.exit(2); }
const HERE = path.resolve(__dirname, '..', '..');
const EXE = process.env.CHROME || path.join(process.env.HOME, '.cache/ms-playwright/chromium-1243/chrome-linux64/chrome');
const TYPES = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.png': 'image/png', '.jpg': 'image/jpeg' };
let ok = 0, bad = 0;
function check(c, what) { if (c) { ok++; console.log('  ok   ' + what); } else { bad++; console.log('  FAIL ' + what); } }

// The house's day, as js/gatehouse.js reads it (America/New_York).
const TODAY = new Intl.DateTimeFormat('en-CA', { timeZone: 'America/New_York', year: 'numeric', month: '2-digit', day: '2-digit' }).format(new Date());
const iso = (d) => d.toISOString().slice(0, 10);
const addDays = (s, n) => { const d = new Date(s + 'T12:00:00Z'); d.setUTCDate(d.getUTCDate() + n); return iso(d); };
const monthEnd = (s) => { const d = new Date(s.slice(0, 8) + '01T12:00:00Z'); d.setUTCMonth(d.getUTCMonth() + 1); d.setUTCDate(0); return iso(d); };
const END = monthEnd(TODAY), NEXT1 = addDays(END, 1);
const LEFT = Math.round((new Date(END + 'T12:00:00Z') - new Date(TODAY + 'T12:00:00Z')) / 864e5) + 1;   // days left this month, today counted
// A calendar with `open` nights left this month (the last ones) and every night of the months after.
function nights(open) {
  const out = [];
  for (let i = 0; i < Math.min(open, LEFT); i++) out.push({ night: addDays(END, -i), rate_cents: 41900, min_stay: 1 });
  for (let i = 0; i < 200; i++) out.push({ night: addDays(NEXT1, i), rate_cents: 38300 + (i % 7 >= 5 ? 6000 : 0), min_stay: 1 });
  return { nights: out.sort((a, b) => a.night < b.night ? -1 : 1) };
}
const QUOTE = (ci, co) => { const n = Math.round((new Date(co) - new Date(ci)) / 864e5), t = n * 38300 + 9000; return { quote: { nights: n, total_cents: t, lines: [{ label: n + ' nights', cents: n * 38300 }, { label: 'Cleaning and taxes', cents: 9000 }] }, modes: ['full'], plans: { full: [{ amount_cents: t }] }, summary: {} }; };

function serve(root) {
  const srv = http.createServer((req, res) => { let p = decodeURIComponent(req.url.split(/[?#]/)[0]); if (p === '/') p = '/index.html'; let f = path.join(root, p); if (!path.extname(f) && fs.existsSync(f + '.html')) f += '.html'; fs.readFile(f, (e, d) => { if (e) { res.writeHead(404); return res.end(); } res.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); res.end(d); }); });
  return new Promise((done) => srv.listen(0, '127.0.0.1', () => done(srv)));
}

async function main() {
  const browser = await chromium.launch({ executablePath: EXE, args: ['--no-sandbox'] });
  async function visit(srv, url, open, phone) {
    const BASE = 'http://127.0.0.1:' + srv.address().port;
    const ctx = await browser.newContext(phone === false ? { viewport: { width: 1280, height: 900 } } : { viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true });
    const rec = { quotes: [], steps: [] };
    await ctx.route('**/*', (route) => {
      const u = new URL(route.request().url());
      if (u.origin === BASE) return route.continue();
      const json = (x, s) => route.fulfill({ status: s || 200, contentType: 'application/json', headers: { 'Access-Control-Allow-Origin': '*' }, body: JSON.stringify(x) });
      if (u.pathname === '/v1/availability') return json(nights(open));
      if (u.pathname === '/v1/quote') { rec.quotes.push(u.searchParams.get('check_in') + '>' + u.searchParams.get('check_out')); return json(QUOTE(u.searchParams.get('check_in'), u.searchParams.get('check_out'))); }
      if (u.pathname === '/v1/funnel') { try { const b = JSON.parse(route.request().postData() || '{}'); if (b.step !== 'page') rec.steps.push(b.step + (b.check_in ? ':' + b.check_in : '')); } catch (e) {} return route.fulfill({ status: 204, body: '' }); }
      if (u.pathname === '/v1/agreement') return json({ version: 'check', text: 'check' });
      if (u.pathname.indexOf('/v1/') === 0) return json({});
      return route.abort();
    });
    const page = await ctx.newPage();
    await page.goto(BASE + url, { waitUntil: 'load' });
    await page.waitForSelector('#gatehouse .gh-calendar .gh-day', { timeout: 15000 });
    await page.waitForTimeout(300);
    return { ctx, page, rec };
  }
  // What a guest is shown: the months, and every day's class, state and price.
  const shown = (page) => page.evaluate(() => ({
    months: Array.prototype.map.call(document.querySelectorAll('#gatehouse .gh-month__name'), (h) => h.textContent),
    back: !document.querySelector('#gatehouse .gh-arrow').disabled,
    days: Array.prototype.map.call(document.querySelectorAll('#gatehouse .gh-day'), (b) => [b.getAttribute('data-day'), b.className, b.disabled ? 0 : 1, (b.querySelector('.gh-rate') || {}).textContent || '', b.querySelector('.gh-sr').textContent].join('|')),
  }));
  const tap = async (page, day) => { await page.evaluate((d) => document.querySelector('#gatehouse .gh-day[data-day="' + d + '"]').click(), day); await page.waitForTimeout(500); };
  const after = (page, rec) => page.evaluate(() => ({ note: (document.querySelector('#gatehouse .gh-note') || {}).textContent || '', search: location.search, path: location.pathname, edges: Array.prototype.map.call(document.querySelectorAll('#gatehouse .gh-day--edge'), (b) => b.getAttribute('data-day')).join(',') })).then((a) => Object.assign(a, { quotes: rec.quotes.slice(), steps: rec.steps.slice() }));
  const label = (s) => new Date(s.slice(0, 8) + '01T12:00:00').toLocaleDateString('en-US', { month: 'long', year: 'numeric' });
  const CI = addDays(NEXT1, 9), CO = addDays(NEXT1, 11);

  try {
    if (process.env.MAIN_ROOT) {
      // ---------------- OFF: this tree's committed build against main's files
      const A = await serve(path.resolve(process.env.MAIN_ROOT)), B = await serve(HERE);
      check(!/data-lf-pr/.test(fs.readFileSync(path.join(HERE, 'book.html'), 'utf8')), 'off: the built /book carries no mark');
      for (const url of ['/book', '/treehouses', '/']) {
        for (const open of [3, 12, 1]) {
          const out = [];
          for (const srv of [A, B]) {
            const v = await visit(srv, url, open);
            const first = await shown(v.page);
            await tap(v.page, CI); await tap(v.page, CO); await v.page.waitForTimeout(600);
            const then = await after(v.page, v.rec), second = await shown(v.page);
            out.push({ first, then, second });
            await v.ctx.close();
          }
          const same = (k) => JSON.stringify(out[0][k]) === JSON.stringify(out[1][k]);
          const what = url + ', ' + open + ' open night' + (open === 1 ? '' : 's') + ' left this month';
          check(same('first'), 'off = main, ' + what + ': the months shown (' + out[1].first.months.join(', ') + '), every day, every price (' + out[1].first.days.length + ' days)');
          check(same('then') && same('second') && out[1].then.quotes.length >= (url === '/book' ? 1 : 0), 'off = main, ' + what + ': a date pick (' + (out[1].then.quotes[0] || out[1].then.path + out[1].then.search) + '), its note, link, quote and steps');
          check(out[1].first.months[0] === label(TODAY) && !out[1].first.days.some((d) => /gh-day--past/.test(d)), 'off, ' + what + ': opens on this month, no day drawn plain');
        }
      }
      A.close(); B.close();
    }
    if (process.env.PR_ROOT) {
      // ---------------- ON: a switched-on preview copy
      const S = await serve(path.resolve(process.env.PR_ROOT));
      check(/data-lf-pr="1"/.test(fs.readFileSync(path.join(process.env.PR_ROOT, 'book.html'), 'utf8')), 'on: the built /book carries the mark');
      for (const url of ['/book', '/treehouses', '/']) {
        for (const [open, next] of [[0, true], [3, true], [5, true], [6, false], [12, false]]) {
          if (open > LEFT) { console.log('       (skipped ' + open + ' open nights: only ' + LEFT + ' days are left this month)'); continue; }
          const v = await visit(S, url, open), s = await shown(v.page);
          check(s.months[0] === label(next ? NEXT1 : TODAY) && s.back === next, 'on, ' + url + ', ' + open + ' open nights left: opens on ' + s.months[0] + (next ? ', the arrow back to this month' : ''));
          await v.ctx.close();
        }
      }
      let v = await visit(S, '/book', 3), page = v.page;
      await page.click('#gatehouse .gh-arrow'); await page.waitForTimeout(300);
      let s = await shown(page);
      check(s.months[0] === label(TODAY), 'on: the arrow goes back to this month');
      const past = s.days.filter((d) => d.split('|')[0] < TODAY), takenAhead = s.days.filter((d) => d.split('|')[0] >= TODAY && d.split('|')[0] <= END && /gh-day--taken/.test(d));
      check(past.length === 0 || past.every((d) => /gh-day--past/.test(d) && !/gh-day--taken/.test(d) && d.split('|')[2] === '0'), 'on: the ' + past.length + ' days already past are plain and cannot be tapped');
      check(takenAhead.length === LEFT - 3 && takenAhead.every((d) => d.split('|')[2] === '0'), 'on: the ' + takenAhead.length + ' taken nights ahead this month are still struck');
      const deco = await page.evaluate(() => { const p = document.querySelector('#gatehouse .gh-day--past .gh-num'), t = document.querySelector('#gatehouse .gh-day--taken .gh-num'); return [p ? getComputedStyle(p).textDecorationLine : 'none-to-see', t ? getComputedStyle(t).textDecorationLine : '']; });
      check((deco[0] === 'none' || deco[0] === 'none-to-see') && deco[1] === 'line-through', 'on: no line through a past day; a line through a taken night');
      await page.click('#gatehouse .gh-arrow:last-of-type'); await page.waitForTimeout(300);
      await tap(page, CI); await tap(page, CO); await page.waitForTimeout(600);
      const a = await after(page, v.rec);
      check(a.quotes[0] === CI + '>' + CO && a.edges === CI + ',' + CO, 'on: a date pick in the opened month prices as ever (' + a.quotes[0] + ')');
      await v.ctx.close();
      const far = iso(new Date(new Date(NEXT1 + 'T12:00:00Z').setUTCMonth(new Date(NEXT1 + 'T12:00:00Z').getUTCMonth() + 2))).slice(0, 7);
      v = await visit(S, '/book?month=' + far, 3);
      check((await shown(v.page)).months[0] === label(far + '-01'), 'on: a month in the link still decides (' + far + ')');
      await v.ctx.close();
      v = await visit(S, '/book?month=' + TODAY.slice(0, 7), 3);
      check((await shown(v.page)).months[0] === label(TODAY), 'on: this month in the link shows this month, thin or not');
      await v.ctx.close();
      v = await visit(S, '/book?checkIn=' + addDays(NEXT1, 40) + '&checkOut=' + addDays(NEXT1, 42), 3);
      check((await shown(v.page)).months[0] === label(addDays(NEXT1, 40)), 'on: dates in the link still decide');
      await v.ctx.close();
      v = await visit(S, '/book', 3, false);
      s = await shown(v.page);
      check(s.months.join(', ') === label(NEXT1) + ', ' + label(addDays(monthEnd(NEXT1), 1)), 'on: a desk shows next month and the one after (' + s.months.join(', ') + ')');
      await v.ctx.close();
      if (process.env.SHOTS) { v = await visit(S, '/book', 3); fs.mkdirSync(process.env.SHOTS, { recursive: true }); const el = await v.page.$('#gatehouse'); await el.screenshot({ path: path.join(process.env.SHOTS, 'calendar-phone-thin-month.png') }); await v.page.click('#gatehouse .gh-arrow'); await v.page.waitForTimeout(300); await (await v.page.$('#gatehouse')).screenshot({ path: path.join(process.env.SHOTS, 'calendar-phone-this-month.png') }); await v.ctx.close(); }
      S.close();
    }
    if (!process.env.MAIN_ROOT && !process.env.PR_ROOT) { console.error('set MAIN_ROOT (off, against main) and/or PR_ROOT (on)'); bad++; }
  } catch (e) { bad++; console.log('  FAIL the check itself: ' + (e && e.stack || e)); }
  await browser.close();
  console.log('check_calendar: ' + ok + ' passed, ' + bad + ' failed (today ' + TODAY + ', ' + LEFT + ' days left this month)');
  process.exit(bad ? 1 : 0);
}
main();
