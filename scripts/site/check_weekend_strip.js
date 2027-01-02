#!/usr/bin/env node
/* THE WEEKEND STRIP, June to December 2027 (scripts/site/weekend_strip.py; js/holiday-banner.js draws it). Holds before
   and after his yes.

     node scripts/site/check_weekend_strip.js      (REAL=1 also reads the live server once and times it; SHOTS=dir keeps pictures)

   The page as committed, and a private copy with the switch on, each on /elopements (the home page must stay as it is), phone and wide,
   against made-up answers from the booking server: open days, a weekend taken, the server down, slow, wrong or empty. */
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
const ROOT = path.resolve(__dirname, '..', '..'), SHOTS = process.env.SHOTS || '', REAL = process.env.REAL === '1';
const TYPES = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.png': 'image/png', '.jpg': 'image/jpeg' };
let ok = 0, bad = 0;
const check = (c, what) => { if (c) { ok++; console.log('  ok   ' + what); } else { bad++; console.log('  FAIL ' + what); } };
const M = JSON.parse(spawnSync('python3', ['-c', 'import sys, json; sys.path.insert(0, "scripts/site"); import weekend_strip as W; print(json.dumps({"words": W.WORDS, "was": W.WAS, "approved": W.approved(), "set": W.APPROVED_SHA256, "sha": W.sha256(), "page": W.hash_page(), "file": W.HASH_PAGE}))'], { cwd: ROOT, encoding: 'utf8' }).stdout.trim().split('\n').pop());
const serve = (root) => new Promise((done) => { const s = http.createServer((q, r) => {
  let p = decodeURIComponent(q.url.split(/[?#]/)[0]); if (p === '/') p = '/index.html'; if (!path.extname(p)) p += '.html';
  fs.readFile(path.join(root, p), (e, d) => { if (e) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': TYPES[path.extname(p)] || 'application/octet-stream' }); r.end(d); }); }).listen(0, '127.0.0.1', () => done(s)); });

const every = []; for (let t = Date.UTC(2027, 0, 13); t <= Date.UTC(2027, 11, 31); t += 864e5) every.push(new Date(t).toISOString().slice(0, 10));
const D = (l) => ({ package: 'the-vow', dates: l.map((d) => ({ check_in: d, check_out: new Date(Date.parse(d) + 1728e5).toISOString().slice(0, 10) })) });
const fridays = every.filter((d) => d >= '2027-06-01' && new Date(d + 'T00:00:00Z').getUTCDay() === 5);
const TAKEN = ['2027-06-11', '2027-10-15', '2027-12-24', '2027-12-31'];      // their Fridays gone; the Saturdays stay in the answer on purpose
const some = every.filter((d) => !TAKEN.includes(d));

(async () => {
  check(M.set === null || M.set === M.sha, 'no hash is set, or the one set is the words\' own (' + M.sha.slice(0, 12) + '...)');
  check(fs.existsSync(M.file) && fs.readFileSync(M.file, 'utf8') === M.page, 'the hash page on disk is the one the words make');
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'lf-weekends-')), copy = path.join(tmp, 'site');
  const pc = spawnSync('sh', [path.join(__dirname, 'preview_copy.sh'), copy, 'LF_PREVIEW_WEEKENDS=1'], { encoding: 'utf8' });
  check(pc.status === 0, 'the private copy builds' + (pc.status ? ': ' + (pc.stdout + pc.stderr).slice(-300) : ''));
  if (pc.status) process.exit(1);
  const rd = (r, f) => fs.readFileSync(path.join(r, f), 'utf8'), names = fs.readdirSync(copy).filter((f) => /\.(html|txt|xml)$/.test(f)).concat(['css/v2-pages.css', 'js/holiday-banner.js']);
  const differ = names.filter((f) => !fs.existsSync(path.join(ROOT, f)) || rd(copy, f) !== rd(ROOT, f)).sort().join();
  check(differ === (M.approved ? '' : 'elopements.html'), 'on, only /elopements changes, the home page is the same byte for byte (' + (differ || 'nothing') + ')');
  for (const f of ['index.html', 'elopements.html']) check(!/2027-0[6-9]-\d\d"[^}]*,\s*"20|Jun 4|Fri 4/.test(rd(copy, f)) && /id="lf-hb" hidden><\/aside>/.test(rd(copy, f)), f + ': the box ships empty and hidden, no weekend typed in it');

  const srv = { live: await serve(ROOT), on: await serve(copy) }, browser = await pw.chromium.launch({ executablePath: EXE });
  async function open(which, url, engine, wide) {
    const base = 'http://127.0.0.1:' + srv[which].address().port, rec = { reads: 0, errors: [] };
    const ctx = await browser.newContext(wide ? { viewport: { width: 1280, height: 900 } } : Object.assign({}, pw.devices['iPhone 14'], { defaultBrowserType: undefined, deviceScaleFactor: 2 }));
    await ctx.route('**/*', async (route) => {
      const u = new URL(route.request().url());
      if (u.origin === base || SHOTS && /fonts\.(googleapis|gstatic)\.com$/.test(u.hostname)) return route.continue();
      if (u.hostname === 'book.loxleyforest.com' && /\/dates$/.test(u.pathname)) {
        rec.reads++;
        const h = { 'Access-Control-Allow-Origin': '*' };
        if (engine === 'real') { const r = await fetch(u.href); return route.fulfill({ status: r.status, headers: h, contentType: 'application/json', body: await r.text() }); }
        if (engine === 'down') return route.abort();
        if (engine === 'never') return;
        if (typeof engine === 'number') return route.fulfill({ status: engine, headers: h, body: '{}' });
        return route.fulfill({ status: 200, headers: h, contentType: 'application/json', body: typeof engine === 'string' ? engine : JSON.stringify(engine) });
      }
      return route.fulfill({ status: 200, contentType: 'text/plain', headers: { 'Access-Control-Allow-Origin': '*' }, body: '' });
    });
    const page = await ctx.newPage(); page.on('pageerror', (e) => rec.errors.push(String(e)));
    await page.addInitScript(() => { const t = setInterval(() => { const b = document.getElementById('lf-hb'); if (b && !b.hidden) { window.__at = performance.now(); clearInterval(t); } }, 10); });
    await page.goto(base + url, { waitUntil: 'load' }); await page.waitForTimeout(engine === 'never' ? 9000 : 500);
    const s = await page.evaluate(() => { const b = document.getElementById('lf-hb'), r = b.getBoundingClientRect(), t = (n) => n && n.textContent; return { shown: r.height > 0 && !b.hidden, html: b.innerHTML, h: t(b.querySelector('.lf-hb__h')), label: t(b.querySelector('.lf-hb__label')), go: b.querySelector('a') && [t(b.querySelector('a')), b.querySelector('a').getAttribute('href')],
      months: [...b.querySelectorAll('.lf-hb__month')].map((m) => t(m.querySelector('.lf-hb__m')) + ': ' + [...m.querySelectorAll('li')].map((x) => x.textContent).join(', ')), days: [...b.querySelectorAll('[data-day]')].map((x) => x.dataset.day), flat: [...b.querySelectorAll('.lf-hb__dates li')].map((x) => x.textContent),
      text: b.innerText, height: Math.round(r.height), at: Math.round(window.__at || 0), side: document.scrollingElement.scrollWidth > innerWidth }; });
    return { ctx, page, rec, s };
  }
  const jobs = [];
  for (const [url, href] of [['/elopements', '#inquiry']]) for (const wide of [false, true]) {
    const at = url + (wide ? ' wide' : ' phone') + ': ';
    jobs.push(async () => { const { ctx, s, rec } = await open('on', url, D(some), wide);
      const want = fridays.filter((d) => !TAKEN.includes(d));
      check(s.shown && s.h === M.words.headline && s.label === M.words.dates_label && s.go[0] === M.words.button && s.go[1] === href, at + 'the title "' + M.words.headline + '", the line saying whose weekends they are, and the live button to the form');
      check(s.days.join() === want.join() && want.length === 27, at + 'one Friday to a weekend, every open one, in order (' + s.days.length + '); the taken Fridays are not there, nor are their Saturdays, nor any day before June');
      check(s.months.length === 7 && s.months[0] === 'Jun: Fri 4, Fri 18, Fri 25' && s.months[6] === 'Dec: Fri 3, Fri 10, Fri 17', at + 'by month: "' + s.months[0] + '" to "' + s.months[6] + '"');
      check(!/\+ ?\d|\bopen$|reserved|\$|left/im.test(s.text.replace(M.words.headline, '').replace(M.words.dates_label, '')), at + 'no count, no "Open" on a row, no "Reserved", no price');
      check(!s.side && rec.reads === 1 && !rec.errors.length, at + 'nothing runs off the side, one read of the server, no script error');
      await ctx.close(); });
    for (const [engine, what] of [['down', 'down'], [500, 'answering 500'], [404, 'answering 404'], ['<html>', 'answering nonsense'], [D([]), 'with nothing open'], [D(every.filter((d) => d < '2027-06-01')), 'with nothing open from June on'], [D(['2027-06-05', '2027-06-07']), 'with only a Saturday and a Monday open']])
      jobs.push(async () => { const { ctx, s, rec } = await open('on', url, engine, wide); check(!s.shown && s.html === '' && !rec.errors.length, at + 'the server ' + what + ': nothing shows, the box is empty'); await ctx.close(); });
  }
  jobs.push(async () => { const half = D(['2027-07-02', '2027-07-09']); half.dates[1].check_out = '2027-07-10'; const { ctx, s } = await open('on', '/elopements', half, false); check(s.days.join() === '2027-07-02', 'a half-open weekend (Friday night alone) drops out (' + s.days.join() + ')'); await ctx.close(); });
  jobs.push(async () => { const { ctx, s } = await open('on', '/elopements', 'never', false); check(!s.shown && s.html === '', 'the server never answering: nothing shows, and it stops waiting'); await ctx.close(); });
  for (const [which, url] of [['on', '/']].concat(M.approved ? [] : [['live', '/'], ['live', '/elopements']])) for (const wide of [false, true]) jobs.push(async () => { const { ctx, s } = await open(which, url, D(some), wide); check(s.shown && s.h === M.was && s.flat.join('|') === 'Fri, Feb 5|Sat, Feb 6|Fri, Feb 12|Sat, Feb 13|Fri, Feb 19|Sat, Feb 20|+ 10' && !s.months.length, 'switch ' + (which === 'on' ? 'on' : 'off') + ', ' + url + (wide ? ' wide' : ' phone') + ': the February and March strip is drawn as today (' + s.flat.join(', ') + ')'); await ctx.close(); });
  const q = jobs.slice(); await Promise.all([0, 1, 2].map(async () => { while (q.length) await q.shift()(); }));
  if (REAL) for (const [url, n] of [['/', 'home'], ['/elopements', 'elopements']]) for (const which of ['live', 'on']) {
    const { ctx, page, s } = await open(which, url, 'real', false);
    console.log('  note ' + which + ' ' + url + ', the real server: ' + (s.months.length ? s.days.length + ' weekends; ' + s.months.join(' | ') : s.flat.join(', ')) + '; ' + s.height + ' px tall, on the page ' + (s.at / 1000).toFixed(2) + ' s after opening');
    if (SHOTS) { fs.mkdirSync(SHOTS, { recursive: true }); await page.evaluate(() => { const b = document.getElementById('lf-hb'); scrollTo({ top: b.getBoundingClientRect().top + scrollY - 90, behavior: 'instant' }); }); await page.waitForTimeout(700); await page.screenshot({ path: path.join(SHOTS, n + (which === 'on' ? '-after' : '-before') + '.png') }); }
    await ctx.close();
  }
  await browser.close(); srv.live.close(); srv.on.close(); fs.rmSync(tmp, { recursive: true, force: true });
  console.log('\n' + ok + ' passed, ' + bad + ' failed'); process.exit(bad ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(1); });
