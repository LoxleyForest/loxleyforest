#!/usr/bin/env node
/* THE OPEN WEEKENDS, April to December 2027, THE TAP AND THE PRICE LINE (scripts/site/weekend_strip.py; js/holiday-banner.js
   draws the strip). Holds before and after his yes.

     node scripts/site/check_weekend_strip.js      (REAL=1 also reads the live server once and times it; SHOTS=dir keeps pictures)

   The page as committed, and a private copy with the switch on, each on /elopements (the home page must stay as it is), phone and wide,
   against made-up answers from the booking server: open days, a weekend taken, the server down, slow, wrong or empty. Then the
   price line on its three pages, and a tapped weekend sent from here (nothing leaves this machine), with and without the
   one question of form_question.py beside it. */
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
const M = JSON.parse(spawnSync('python3', ['-c', 'import sys, json; sys.path.insert(0, "scripts/site"); import weekend_strip as W; print(json.dumps({"words": W.WORDS, "was": W.WAS, "approved": W.approved(), "set": W.APPROVED_SHA256, "sha": W.sha256(), "page": W.hash_page(), "file": W.HASH_PAGE, "line": W.line(), "price": W.price_html(), "priced": W.PRICE_PAGES}))'], { cwd: ROOT, encoding: 'utf8' }).stdout.trim().split('\n').pop());
const serve = (root) => new Promise((done) => { const s = http.createServer((q, r) => {
  let p = decodeURIComponent(q.url.split(/[?#]/)[0]); if (p === '/') p = '/index.html'; if (!path.extname(p)) p += '.html';
  fs.readFile(path.join(root, p), (e, d) => { if (e) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': TYPES[path.extname(p)] || 'application/octet-stream' }); r.end(d); }); }).listen(0, '127.0.0.1', () => done(s)); });

const every = []; for (let t = Date.UTC(2027, 0, 13); t <= Date.UTC(2027, 11, 31); t += 864e5) every.push(new Date(t).toISOString().slice(0, 10));
const D = (l) => ({ package: 'the-vow', dates: l.map((d) => ({ check_in: d, check_out: new Date(Date.parse(d) + 1728e5).toISOString().slice(0, 10) })) });
const fridays = every.filter((d) => d >= '2027-04-01' && new Date(d + 'T00:00:00Z').getUTCDay() === 5);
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
  check(differ === (M.approved ? '' : [...M.priced].sort().join()), 'on, only these change, the home page is the same byte for byte (' + (differ || 'nothing') + ')');
  check(M.priced.every((f) => rd(copy, f).split(M.price).length === 2) && names.filter((f) => !M.priced.includes(f)).every((f) => !rd(copy, f).includes('id="el-from"')), 'the price line is on those three pages, once each, and on no other');
  if (!M.approved) check(M.priced.filter((f) => f !== 'elopements.html').every((f) => rd(copy, f).replace(M.price, '') === rd(ROOT, f)), 'the two search pages change by that line and not a byte else');

  const py = (code) => spawnSync('python3', ['-c', 'import sys\nsys.path.insert(0,"scripts/site")\nimport weekend_strip as W, ladder2027 as L\n' + code], { cwd: ROOT, encoding: 'utf8' });
  const cards = [...rd(copy, 'elopements.html').matchAll(/lf-pkg__name">([^<]+)<[\s\S]*?(\$[\d,]+)/g)].map((m) => [m[1], m[2]]), card = (n) => (cards.find((c) => c[0] === n) || [])[1], said = M.line.match(/\$[\d,]+/g);
  check(said.length === 2 && said[0] === card('Firelight') && said[1] === card('The Vow'), 'its prices are the cards\' on /elopements: Firelight ' + card('Firelight') + ', The Vow ' + card('The Vow'));
  const moved = py('h=W.sha256(); L.P["firelight"]["price_cents"]=310000; L.P["the-vow"]["price_cents"]=525000; print(W.line()); print(h==W.sha256())').stdout.split('\n');
  check(/\$3,100 .*\$5,250 /.test(moved[0]) && moved[1] === 'True', 'a price moved on the sheet moves the line, and his yes still holds');
  for (const [what, code] of [['a card with no flowers', 'for c in L.CARDS:\n  c["items"]=[i for i in c["items"] if "lower" not in i[0].lower() and "loral" not in i[0].lower()]'], ['Firelight opened on a Friday', 'L.P["firelight"]["check_in_days"].append("fri")'], ['The Falls at one weekend a month', 'L.P["the-falls"]["weekends_per_month"]=1']])
    check(/is stale/.test(py(code + '\nW.line()').stderr), what + ': the site refuses to build it');
  const rule = spawnSync('python3', ['-c', `
import sys
sys.path[:0]=['scripts/site','scripts/site/pages']
import build_v2, weekend_strip as W, pages.pseo as P
p={'slug':'elope-in-dahlonega','form':'elopement'}
bad=lambda h:any(c=='price' for c,_ in P.rendered_rules(p,h))
h=open('elope-in-dahlonega.html').read()
print(bad(h), bad(h.replace('Both plus tax','Both plus $5')), bad(h.replace('</form>','</form><p>$99</p>')), bad(h.replace(W.price_html(),W.price_html()*2)))`], { cwd: copy, env: { ...process.env, LF_PREVIEW_WEEKENDS: '1' }, encoding: 'utf8' });
  check(rule.stdout.trim().split('\n').pop() === 'False True True True', 'the rule "no price on a landing page without Mick\'s yes" still refuses any price but this line, word for word, once' + (rule.status ? ': ' + rule.stderr.slice(-200) : ''));
  const both = path.join(tmp, 'both', 'site'); fs.mkdirSync(path.dirname(both));
  const pb = spawnSync('sh', [path.join(__dirname, 'preview_copy.sh'), both, 'LF_PREVIEW_WEEKENDS=1', 'LF_PREVIEW_QUESTION=1'], { encoding: 'utf8' });
  check(pb.status === 0 && rd(both, 'elopements.html').includes('name="picturing"') && rd(both, 'elopements.html').includes(M.price), 'it builds with the one question on beside it');

  for (const f of ['index.html', 'elopements.html']) check(!/2027-0[6-9]-\d\d"[^}]*,\s*"20|Jun 4|Fri 4/.test(rd(copy, f)) && /id="lf-hb" hidden><\/aside>/.test(rd(copy, f)), f + ': the box ships empty and hidden, no weekend typed in it');

  const srv = { live: await serve(ROOT), on: await serve(copy), both: await serve(both) }, browser = await pw.chromium.launch({ executablePath: EXE });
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
    const s = await page.evaluate(() => { const b = document.getElementById('lf-hb') || document.createElement('div'), r = b.getBoundingClientRect(), t = (n) => n && n.textContent; return { shown: r.height > 0 && !b.hidden, html: b.innerHTML, h: t(b.querySelector('.lf-hb__h')), label: t(b.querySelector('.lf-hb__label')), go: b.querySelector('.lf-hb__go') && [t(b.querySelector('.lf-hb__go')), b.querySelector('.lf-hb__go').getAttribute('href')],
      months: [...b.querySelectorAll('.lf-hb__month')].map((m) => t(m.querySelector('.lf-hb__m')) + ': ' + [...m.querySelectorAll('li')].map((x) => x.textContent).join(', ')), days: [...b.querySelectorAll('[data-day]')].map((x) => x.dataset.day), flat: [...b.querySelectorAll('.lf-hb__dates li')].map((x) => x.textContent),
      text: b.innerText, height: Math.round(r.height), at: Math.round(window.__at || 0), side: document.scrollingElement.scrollWidth > innerWidth }; });
    return { ctx, page, rec, s };
  }
  const jobs = [];
  for (const [url, href] of [['/elopements', '#inquiry']]) for (const wide of [false, true]) {
    const at = url + (wide ? ' wide' : ' phone') + ': ';
    jobs.push(async () => { const { ctx, s, rec } = await open('on', url, D(some), wide);
      const want = fridays.filter((d) => !TAKEN.includes(d));
      check(s.shown && s.h === 'Weekends open, April to December 2027' && s.label === M.words.dates_label && s.go[0] === M.words.button && s.go[1] === href, at + 'the title "' + s.h + '", the line saying whose weekends they are, and the live button to the form');
      check(s.days.join() === want.join() && want.length === fridays.length - 4, at + 'one Friday to a weekend, every open one, in order (' + s.days.length + '); the taken Fridays are not there, nor are their Saturdays, nor any day before April');
      check(s.months.length === 9 && s.months[0] === 'Apr: Fri 2, Fri 9, Fri 16, Fri 23, Fri 30' && s.months[2] === 'Jun: Fri 4, Fri 18, Fri 25' && s.months[8] === 'Dec: Fri 3, Fri 10, Fri 17', at + 'by month: "' + s.months[0] + '" to "' + s.months[8] + '"');
      check(!/\+ ?\d|\bopen$|reserved|\$|left/im.test(s.text.replace(s.h, '').replace(M.words.dates_label, '')), at + 'no count, no "Open" on a row, no "Reserved", no price');
      check(!s.side && rec.reads === 1 && !rec.errors.length, at + 'nothing runs off the side, one read of the server, no script error');
      await ctx.close(); });
    for (const [engine, what] of [['down', 'down'], [500, 'answering 500'], [404, 'answering 404'], ['<html>', 'answering nonsense'], [D([]), 'with nothing open'], [D(every.filter((d) => d < '2027-04-01')), 'with nothing open from April on'], [D(['2027-06-05', '2027-06-07']), 'with only a Saturday and a Monday open']])
      jobs.push(async () => { const { ctx, s, rec } = await open('on', url, engine, wide); check(!s.shown && s.html === '' && !rec.errors.length, at + 'the server ' + what + ': nothing shows, the box is empty'); await ctx.close(); });
  }
  jobs.push(async () => { const half = D(['2027-07-02', '2027-07-09']); half.dates[1].check_out = '2027-07-10'; const { ctx, s } = await open('on', '/elopements', half, false); check(s.days.join() === '2027-07-02', 'a half-open weekend (Friday night alone) drops out (' + s.days.join() + ')'); await ctx.close(); });
  jobs.push(async () => { const { ctx, s } = await open('on', '/elopements', 'never', false); check(!s.shown && s.html === '', 'the server never answering: nothing shows, and it stops waiting'); await ctx.close(); });
  for (const [which, url] of [['on', '/']].concat(M.approved ? [] : [['live', '/'], ['live', '/elopements']])) for (const wide of [false, true]) jobs.push(async () => { const { ctx, s } = await open(which, url, D(some), wide); check(s.shown && s.h === M.was && s.flat.join('|') === 'Fri, Feb 5|Sat, Feb 6|Fri, Feb 12|Sat, Feb 13|Fri, Feb 19|Sat, Feb 20|+ 10' && !s.months.length, 'switch ' + (which === 'on' ? 'on' : 'off') + ', ' + url + (wide ? ' wide' : ' phone') + ': the February and March strip is drawn as today (' + s.flat.join(', ') + ')'); await ctx.close(); });

  // The title's months are the open weekends' own.
  for (const [l, want] of [[['2027-05-07', '2027-10-01'], 'May to October'], [['2027-12-03', '2027-12-10'], 'December']]) jobs.push(async () => { const { ctx, s } = await open('on', '/elopements', D(l), false); check(s.h === 'Weekends open, ' + want + ' 2027', 'the first and last open weekends name the title: "' + s.h + '"'); await ctx.close(); });
  const settle = async (page) => { let last = -1; for (let i = 0; i < 40; i++) { await page.waitForTimeout(250); const y = await page.evaluate(() => scrollY); if (y === last && y > 0) break; last = y; } await page.waitForTimeout(900); };
  const F = 'form[name="elopement-inquiry"] ';
  const land = (page) => page.evaluate(() => { const h = document.querySelector('.lf-hdr').getBoundingClientRect().bottom, see = (n) => { if (!n || n.hidden) return false; const r = n.getBoundingClientRect(), t = document.elementFromPoint(r.left + r.width / 2, r.bottom - 8); return r.top >= Math.max(0, h) && r.bottom <= innerHeight && (t === n || n.contains(t)) && +getComputedStyle(n.closest('.lf-rise') || n).opacity > .95; };
    const g = (n) => { const f = document.querySelector('form[name="elopement-inquiry"] [name="' + n + '"]'); return f && f.value; }, p = document.getElementById('el-from'), s = document.getElementById('lf-hb-said'), d = document.getElementById('el-date'), c = document.createElement('canvas').getContext('2d'), st = getComputedStyle(d); c.font = st.fontSize + ' ' + st.fontFamily;
    return { price: see(p) && p.textContent, above: p && p.parentNode.contains(d), said: see(s) ? s.textContent : '', date: g('preferred_date'), pkg: g('package'), day: g('check_in'), list: g('list'), fits: c.measureText(d.value).width <= d.clientWidth - parseFloat(st.paddingLeft) - parseFloat(st.paddingRight), side: document.scrollingElement.scrollWidth > innerWidth }; });
  for (const f of M.priced) for (const width of [320, 390, 1280]) jobs.push(async () => {
    const { ctx, page, rec } = await open('on', '/' + f.replace('.html', ''), D(some), width > 700); await page.setViewportSize({ width, height: 844 });
    await page.evaluate(() => document.fonts.ready); await page.click('main a[href="#inquiry"]'); await settle(page); const l = await land(page);
    check(l.price === M.line && !l.said && !l.date && !l.side && !rec.errors.length, '/' + f.replace('.html', '') + ' ' + width + ' px: after "Inquire about your date" the price line is whole on the screen above the form; nothing is filled');
    await ctx.close(); });
  for (const which of ['on', 'both']) for (const width of [320, 390, 1280]) jobs.push(async () => {
    const at = which + ', ' + width + ' px: ', { ctx, page, rec } = await open(which, '/elopements', D(some), width > 700), sent = []; await page.setViewportSize({ width, height: 844 });
    await page.route((u) => u.hostname === '127.0.0.1', (r) => { if (r.request().method() !== 'POST') return r.fallback(); sent.push(new URLSearchParams(r.request().postData() || '')); return r.fulfill({ status: 200, contentType: 'text/html', body: '<title>sent</title>' }); });
    const tap = await page.evaluate(() => [...document.querySelectorAll('.lf-hb__month a')].map((a) => a.getBoundingClientRect()).every((r) => r.width >= 44 && r.height >= 44));
    const name = await page.getAttribute('[data-day="2027-04-30"] a', 'aria-label'), dates = 'Friday, April 30 to Sunday, May 2, 2027';
    await page.click('[data-day="2027-04-30"] a'); await settle(page); let l = await land(page);
    check(tap && name === dates, at + 'every weekend is a link at least 44 px each way, read aloud as "' + name + '"');
    check(l.price === M.line && l.said === M.words.chosen.replace('{weekend}', dates), at + 'a tapped weekend lands with the price line and "' + l.said + '" on the screen');
    check(l.date === dates && l.pkg === 'the-vow' && l.day === '2027-04-30' && l.list === '' && (l.fits || width < 375 && l.said.includes(dates)) && !l.side, at + 'the form holds the dates, The Vow, and the exact day beside them; the dates read whole ' + (l.fits ? 'in the field' : 'in the line above (the field is too narrow at this width)'));
    await page.evaluate(() => scrollTo({ top: 0, behavior: 'instant' })); await page.click('[data-day="2027-06-04"] a'); await settle(page); l = await land(page);
    check(l.day === '2027-06-04' && /June 4 to Sunday, June 6/.test(l.date) && /June 4 to Sunday, June 6/.test(l.said), at + 'another weekend takes the first one\'s place');
    await page.fill(F + '[name=names]', 'Made Up'); await page.fill(F + '[name=email]', 'made-up@example.test');
    if (width === 390) { await page.fill(F + '[name=preferred_date]', 'October'); await page.selectOption(F + '[name=package]', 'the-crossing'); l = await land(page); check(l.day === '' && l.said === '' && l.date === 'October' && l.pkg === 'the-crossing', at + 'their own date and package win: the exact day is cleared and the line above goes'); }
    await Promise.all([page.waitForURL(/success-elopement/), page.click(F + 'button[type=submit]')]);
    const g = (k) => sent[0].get(k);
    check(sent.length === 1 && g('form-name') === 'elopement-inquiry' && (width === 390 ? g('preferred_date') === 'October' && g('package') === 'the-crossing' && g('check_in') === '' : g('preferred_date') === 'Friday, June 4 to Sunday, June 6, 2027' && g('package') === 'the-vow' && g('check_in') === '2027-06-04') && (g('picturing') === (which === 'both' ? '' : null)) && !rec.errors.length, at + 'it sends just that');
    await ctx.close(); });
  const q = jobs.slice(); await Promise.all([0, 1, 2].map(async () => { while (q.length) await q.shift()(); }));
  if (REAL) for (const [url, n] of [['/', 'home'], ['/elopements', 'elopements']]) for (const which of ['live', 'on']) {
    const { ctx, page, s } = await open(which, url, 'real', false);
    console.log('  note ' + which + ' ' + url + ', the real server: ' + (s.months.length ? s.days.length + ' weekends; ' + s.months.join(' | ') : s.flat.join(', ')) + '; ' + s.height + ' px tall, on the page ' + (s.at / 1000).toFixed(2) + ' s after opening');
    if (SHOTS) { fs.mkdirSync(SHOTS, { recursive: true }); await page.evaluate(() => { const b = document.getElementById('lf-hb'); scrollTo({ top: b.getBoundingClientRect().top + scrollY - 90, behavior: 'instant' }); }); await page.waitForTimeout(700); await page.screenshot({ path: path.join(SHOTS, n + (which === 'on' ? '-after' : '-before') + '.png') });
      if (which === 'on' && n === 'elopements') { await page.evaluate(() => scrollTo({ top: 0, behavior: 'instant' })); await page.waitForTimeout(700); await page.screenshot({ path: path.join(SHOTS, 'elopements-top.png') }); await page.click('.lf-hb__month:nth-child(2) a'); await settle(page); await page.screenshot({ path: path.join(SHOTS, 'elopements-after-a-tap.png') }); } }
    await ctx.close();
  }
  await browser.close(); Object.values(srv).forEach((s) => s.close()); fs.rmSync(tmp, { recursive: true, force: true });
  console.log('\n' + ok + ' passed, ' + bad + ' failed'); process.exit(bad ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(1); });
