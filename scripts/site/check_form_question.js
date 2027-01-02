#!/usr/bin/env node
/* The check for the price line and the one question on the elopement form (scripts/site/form_question.py).
     node scripts/site/check_form_question.js [picture folder]
   Both sides are built on every tree and opened in a browser on this machine only; nothing leaves it. It proves: only the
   four pages differ, by those rows; the line's prices are the cards' own and move with the sheet; the line refuses to build
   if a card stops listing what it promises; after the "Inquire about your date" tap the line is on a phone's screen; the
   form sends with the question answered and skipped, and everything else it sends is the same as today's. */
'use strict';
const http = require('http'), fs = require('fs'), os = require('os'), path = require('path');
const { spawnSync } = require('child_process');
let chromium;
for (const p of [process.env.PLAYWRIGHT_CORE, path.join(__dirname, '..', 'logo', 'node_modules', 'playwright-core'), 'playwright-core']) {
  if (!p) continue;
  try { chromium = require(p).chromium; break; } catch (e) {}
}
if (!chromium) { console.error('playwright-core not found (set PLAYWRIGHT_CORE)'); process.exit(2); }
const ROOT = path.resolve(__dirname, '..', '..'), PICS = process.argv[2];
const EXE = process.env.CHROME || path.join(process.env.HOME, '.cache/ms-playwright/chromium-1243/chrome-linux64/chrome');
const TYPES = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.png': 'image/png', '.json': 'application/json', '.woff2': 'font/woff2' };
let fails = 0;
const check = (ok, what) => { console.log((ok ? '  ok   ' : '  FAIL ') + what); if (!ok) fails++; };
const read = (d, f) => fs.readFileSync(path.join(d, f), 'utf8');
const py = (code) => spawnSync('python3', ['-c', 'import sys,json\nsys.path.insert(0,"scripts/site")\nimport form_question as Q, ladder2027 as L\n' + code], { cwd: ROOT, encoding: 'utf8' });
const Q = JSON.parse(py('print(json.dumps({"row":Q.row(),"price":Q.price_html(),"line":Q.line(),"label":Q.LABEL,"options":Q.OPTIONS,"sha":Q.sha256(),"on":Q.approved(),"field":Q.FIELD,"pages":Q.PAGES,"priced":Q.PRICE_PAGES,"page":Q.hash_page()}))').stdout);
const bare = (f, t) => t.replace(Q.row, '').replace(Q.price, '');

function serve(dir, plain) {
  const srv = http.createServer((req, res) => {
    const u = req.url.split(/[?#]/)[0];
    let f = path.join(dir, decodeURIComponent(u === '/' ? '/index.html' : u));
    if (!path.extname(f) && fs.existsSync(f + '.html')) f += '.html';
    fs.readFile(f, (e, data) => { if (e) { res.writeHead(404); return res.end(); } res.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); res.end(plain && f.endsWith('.html') ? bare(f, data.toString()) : data); });
  });
  return new Promise((ok) => srv.listen(0, '127.0.0.1', () => ok(srv)));
}

(async () => {
  console.log((Q.on ? 'APPROVED, as committed' : 'OFF, as committed') + '  ' + Q.sha);
  check(read(ROOT, 'docs/briefs/2027-01-02-form-question-hash-page.md') === Q.page, 'the hash page is what the module writes');
  const has = (d, f) => [read(d, f).split(Q.row).length - 1, read(d, f).split(Q.price).length - 1].join();
  const want = (f) => '1,' + (Q.priced.includes(f) ? 1 : 0);
  check(Q.pages.every((f) => has(ROOT, f) === (Q.on ? want(f) : '0,0')), 'this tree carries ' + (Q.on ? 'the line and the question' : 'neither the line nor the question'));

  console.log('THE PRICES');
  const cards = [...read(ROOT, 'elopements.html').matchAll(/lf-pkg__name">([^<]+)<[\s\S]*?(\$[\d,]+)/g)].map((m) => [m[1], m[2]]);
  const card = (n) => (cards.find((c) => c[0] === n) || [])[1], said = Q.line.match(/\$[\d,]+/g);
  check(said.length === 2 && said[0] === card('Firelight') && said[1] === card('The Vow'), 'the line says what the cards on /elopements print: Firelight ' + card('Firelight') + ', The Vow ' + card('The Vow'));
  const moved = py('h=Q.sha256(); L.P["firelight"]["price_cents"]=310000; L.P["the-vow"]["price_cents"]=525000; print(Q.line()); print(h==Q.sha256())').stdout.split('\n');
  check(/\$3,100 .*\$5,250 /.test(moved[0]) && moved[1] === 'True', 'a price moved on the sheet moves the line, and his yes still holds');
  for (const [what, code] of [['a card with no flowers', 'for c in L.CARDS:\n  c["items"]=[i for i in c["items"] if "lower" not in i[0].lower() and "loral" not in i[0].lower()]'], ['Firelight opened on a Friday', 'L.P["firelight"]["check_in_days"].append("fri")']])
    check(/price line is stale/.test(py(code + '\nQ.line()').stderr), what + ': the site refuses to build the line');

  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'lf-question-')), dir = path.join(tmp, 'site');
  const env = Object.fromEntries(Object.entries(process.env).filter(([k]) => !k.startsWith('LF_PREVIEW_')));
  console.log('THE PAGES');
  const b = spawnSync('sh', [path.join(__dirname, 'preview_copy.sh'), dir, 'LF_PREVIEW_QUESTION=1'], { env, encoding: 'utf8' });
  check(b.status === 0, 'it builds in a private copy' + (b.status ? ': ' + b.stdout.slice(-300) : ''));
  if (b.status) process.exit(1);
  const files = fs.readdirSync(ROOT).filter((f) => /\.(html|txt|xml)$/.test(f));
  check(files.filter((f) => !Q.pages.includes(f) && read(dir, f) !== read(ROOT, f)).length === 0, 'no page but the four differs (' + files.length + ' files)');
  check(Q.pages.every((f) => has(dir, f) === want(f) && bare(f, read(dir, f)) === bare(f, read(ROOT, f))), 'each of the four by these rows and not a byte else; the Christmas page by the question only');

  const rule = spawnSync('python3', ['-c', `
import sys
sys.path[:0]=['scripts/site','scripts/site/pages']
import build_v2, form_question as Q, pages.pseo as P
p={'slug':'elope-in-dahlonega','form':'elopement'}
bad=lambda h:any(c=='price' for c,_ in P.rendered_rules(p,h))
h=open('elope-in-dahlonega.html').read()
print(bad(h), bad(h.replace('Both plus tax','Both plus $5')), bad(h.replace('</form>','</form><p>$99</p>')), bad(h.replace(Q.price_html(),Q.price_html()*2)))`], { cwd: dir, env: { ...env, LF_PREVIEW_QUESTION: '1' }, encoding: 'utf8' });
  check(rule.stdout.trim().split('\n').pop() === 'False True True True', 'the rule "no price on a landing page without Mick\'s yes" still refuses any price but this line, word for word, once' + (rule.status ? ': ' + rule.stderr.slice(-200) : ''));

  const browser = await chromium.launch({ executablePath: EXE, args: ['--no-sandbox'] });
  async function open(name, width, plain, height) {
    const srv = await serve(dir, plain), ctx = await browser.newContext({ viewport: { width, height: height || 844 }, deviceScaleFactor: 2, isMobile: width < 700, hasTouch: width < 700 });
    const sent = [], errors = [];
    await ctx.route('**/*', (route) => {
      const r = route.request(), u = new URL(r.url());
      if (r.method() === 'POST' && u.hostname === '127.0.0.1') { sent.push(new URLSearchParams(r.postData() || '')); return route.fulfill({ status: 200, contentType: 'text/html', body: '<title>sent</title>' }); }
      if (u.hostname === '127.0.0.1' || /^fonts\./.test(u.hostname)) return route.continue();
      if (u.hostname === 'book.loxleyforest.com') return route.fulfill({ status: 200, contentType: 'application/json', headers: { 'Access-Control-Allow-Origin': '*' }, body: '{"ok":true}' });
      return route.fulfill({ status: 200, contentType: 'text/javascript', body: '' });
    });
    const page = await ctx.newPage();
    page.on('pageerror', (e) => errors.push(e.message));
    await page.goto('http://127.0.0.1:' + srv.address().port + '/' + name, { waitUntil: 'load' });
    return { page, sent, errors, done: async () => { await ctx.close(); srv.close(); } };
  }
  async function send(name, plain, answer) {      // made-up words only
    const v = await open(name, 390, plain), F = 'form[name="elopement-inquiry"] ';
    await v.page.fill(F + '[name=names]', 'Made Up'); await v.page.fill(F + '[name=email]', 'made-up@example.test'); await v.page.fill(F + '[name=vision]', 'Made-up words');
    if (answer) await v.page.selectOption(F + '[name=' + Q.field + ']', answer);
    await Promise.all([v.page.waitForURL(/success-elopement/), v.page.click(F + 'button[type=submit]')]);
    await v.done();
    return [...v.sent[0]];
  }
  const flat = (rows) => rows.filter(([k]) => k !== Q.field).map((r) => r.join('=')).sort().join('\n');

  await Promise.all(Q.pages.map(async (f) => {
    const name = f.replace('.html', ''), priced = Q.priced.includes(f), out = [], say = (ok, what) => out.push([ok, '/' + name + ' ' + what]);
    for (const width of [320, 390, 1280]) {
      const v = await open(name, width);
      await v.page.evaluate(() => document.fonts.ready);
      await v.page.click('main a[href="#inquiry"]');
      let last = -1;
      for (let i = 0; i < 40; i++) { await v.page.waitForTimeout(250); const y = await v.page.evaluate(() => scrollY); if (y === last && y > 0) break; last = y; }
      await v.page.waitForTimeout(900);
      const got = await v.page.evaluate((f) => {
        const s = document.querySelector('select[name=' + f + ']'), p = document.querySelector('#el-from'), a = s.getBoundingClientRect(), r = document.querySelector('#el-referral').getBoundingClientRect(), b = p && p.getBoundingClientRect();
        const h = document.querySelector('.lf-hdr').getBoundingClientRect(), c = document.createElement('canvas').getContext('2d'), st = getComputedStyle(s); c.font = st.fontWeight + ' ' + st.fontSize + ' ' + st.fontFamily;
        const top = b && document.elementFromPoint(b.left + b.width / 2, b.bottom - 8);
        return { next: s.closest('.lf-form__row').nextElementSibling.contains(document.querySelector('#el-vision')), label: document.querySelector('label[for=' + s.id + ']').textContent, opts: [...s.options].map((o) => [o.value, o.textContent]), req: s.required,
          same: Math.abs(a.width - r.width) < 1 && Math.abs(a.height - r.height) < 1, room: Math.max(...[...s.options].map((o) => c.measureText(o.textContent).width)) < s.clientWidth - 40, wide: document.documentElement.scrollWidth <= innerWidth,
          line: p && p.textContent, form: p && p.nextElementSibling === s.form, seen: b && b.top >= Math.max(0, h.bottom) && b.bottom <= innerHeight && (top === p || p.contains(top)) && +getComputedStyle(p.closest('.lf-rise')).opacity > 0.95 };
      }, Q.field);
      say(got.next && got.label === Q.label && JSON.stringify(got.opts.slice(1)) === JSON.stringify(Q.options) && !got.req && got.same && got.room && got.wide, width + ' px: the question right above "Tell us your vision", as hashed, not required, the size of the other selects, nothing cut off');
      say(priced ? got.line === Q.line && got.form && got.seen : got.line === null, width + ' px: ' + (priced ? 'after the tap the price line is whole on the screen, right above the form' : 'no price line here, on purpose'));
      say(!v.errors.length, width + ' px: no script error' + (v.errors.length ? ': ' + v.errors[0] : ''));
      if (PICS && width === 390) { fs.mkdirSync(PICS, { recursive: true }); await v.page.screenshot({ path: path.join(PICS, 'after-the-tap-' + name + '-390.png') });
        await v.page.evaluate((f) => { document.querySelector('select[name=' + f + ']').scrollIntoView({ block: 'center', behavior: 'instant' }); }, Q.field); await v.page.waitForTimeout(600); if (f === 'elopements.html') await v.page.screenshot({ path: path.join(PICS, 'question-390.png') }); }
      await v.done();
    }
    const base = await send(name, true), blank = await send(name), told = await send(name, false, Q.options[0][0]);
    say(base.every(([k]) => k !== Q.field) && flat(blank) === flat(base) && blank.some(([k, v]) => k === Q.field && v === ''), 'skipped: it sends, the answer empty, every other field as today (' + base.length + ')');
    say(flat(told) === flat(base) && told.some(([k, v]) => k === Q.field && v === Q.options[0][0]), 'answered: it sends ' + Q.field + '=' + Q.options[0][0] + ', every other field as today');
    out.forEach((o) => check(...o));
  }));
  await browser.close();
  fs.rmSync(tmp, { recursive: true, force: true });
  console.log('\ncheck_form_question: ' + fails + ' failed');
  process.exit(fails ? 1 : 0);
})();
