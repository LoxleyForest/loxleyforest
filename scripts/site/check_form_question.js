#!/usr/bin/env node
/* The check for the one question on the elopement form (scripts/site/form_question.py).
     node scripts/site/check_form_question.js [picture folder]
   Each wording is built in a private copy and opened in a browser on this machine only; nothing leaves it. It proves:
   only /elopements differs, by that one row; the question sits right above "Tell us your vision" and fits a phone; the
   form sends with it answered and with it skipped, and everything else it sends is the same as today's form sends. */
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
const py = (code) => { const r = spawnSync('python3', ['-c', 'import sys,json;sys.path.insert(0,"scripts/site");import form_question as Q;' + code], { cwd: ROOT, encoding: 'utf8' }); if (r.status) throw new Error(r.stderr); return r.stdout; };
const Q = JSON.parse(py('print(json.dumps({"rows":{w:Q.row(w) for w in Q.WORDS},"words":Q.WORDS,"values":Q.VALUES,"sha":{w:Q.sha256(w) for w in Q.WORDS},"on":Q.showing(),"field":Q.FIELD,"page":Q.hash_page()}))'));

function serve(dir) {
  const srv = http.createServer((req, res) => {
    const u = req.url.split(/[?#]/)[0];
    let f = path.join(dir, decodeURIComponent(u === '/' ? '/index.html' : u));
    if (!path.extname(f) && fs.existsSync(f + '.html')) f += '.html';
    fs.readFile(f, (e, data) => { if (e) { res.writeHead(404); return res.end(); } res.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); res.end(data); });
  });
  return new Promise((ok) => srv.listen(0, '127.0.0.1', () => ok(srv)));
}

(async () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'lf-question-'));
  const env = Object.fromEntries(Object.entries(process.env).filter(([k]) => !k.startsWith('LF_PREVIEW_')));
  const plain = read(ROOT, 'elopements.html').replace(Q.on ? Q.rows[Q.on] : '\0', '');
  check(plain.indexOf('name="' + Q.field + '"') < 0, 'the page without the question: ' + (Q.on ? 'this tree carries wording ' + Q.on + ', set aside here' : 'this tree, the switch is off'));
  check(read(ROOT, 'docs/briefs/2027-01-02-form-question-hash-page.md') === Q.page, 'the hash page is what the module writes');
  const browser = await chromium.launch({ executablePath: EXE, args: ['--no-sandbox'] });

  async function open(dir, width) {
    const srv = await serve(dir), ctx = await browser.newContext({ viewport: { width, height: 844 }, deviceScaleFactor: 2, isMobile: width < 700, hasTouch: width < 700 });
    const sent = [], errors = [];
    await ctx.route('**/*', (route) => {
      const r = route.request(), u = new URL(r.url());
      if (r.method() === 'POST' && u.hostname === '127.0.0.1') { sent.push(new URLSearchParams(r.postData() || '')); return route.fulfill({ status: 200, contentType: 'text/html', body: '<title>sent</title>' }); }
      if (u.hostname === '127.0.0.1') return route.continue();
      if (/^fonts\./.test(u.hostname)) return route.continue();
      if (u.hostname === 'book.loxleyforest.com') return route.fulfill({ status: 200, contentType: 'application/json', headers: { 'Access-Control-Allow-Origin': '*' }, body: '{"ok":true}' });
      return route.fulfill({ status: 200, contentType: 'text/javascript', body: '' });
    });
    const page = await ctx.newPage();
    page.on('pageerror', (e) => errors.push(e.message));
    await page.goto('http://127.0.0.1:' + srv.address().port + '/elopements', { waitUntil: 'load' });
    return { page, sent, errors, done: async () => { await ctx.close(); srv.close(); } };
  }
  // Made-up words only. What the form posts, as sorted name=value lines.
  async function send(dir, answer) {
    const v = await open(dir, 390), F = 'form[name="elopement-inquiry"] ';
    await v.page.fill(F + '[name=names]', 'Made Up'); await v.page.fill(F + '[name=email]', 'made-up@example.test'); await v.page.fill(F + '[name=vision]', 'Made-up words');
    if (answer) await v.page.selectOption(F + '[name=' + Q.field + ']', answer);
    await Promise.all([v.page.waitForURL(/success-elopement/), v.page.click(F + 'button[type=submit]')]);
    await v.done();
    return { all: [...v.sent[0]], errors: v.errors };
  }
  const flat = (rows) => rows.filter(([k]) => k !== Q.field).map((r) => r.join('=')).sort().join('\n');
  fs.writeFileSync(path.join(tmp, 'plain.html'), plain);

  for (const w of Object.keys(Q.words)) {
    console.log('WORDING ' + w + '  ' + Q.sha[w]);
    const dir = path.join(tmp, w, 'site'); fs.mkdirSync(path.join(tmp, w));
    const b = spawnSync('sh', [path.join(__dirname, 'preview_copy.sh'), dir, 'LF_PREVIEW_QUESTION=' + w], { env, encoding: 'utf8' });
    check(b.status === 0, 'it builds in a private copy' + (b.status ? ': ' + b.stdout.slice(-200) : ''));
    if (b.status) continue;
    const files = fs.readdirSync(ROOT).filter((f) => /\.(html|txt|xml)$/.test(f)).filter((f) => read(dir, f) !== (f === 'elopements.html' ? plain : read(ROOT, f)));
    check(files.join() === 'elopements.html', 'only /elopements differs' + (files.join() === 'elopements.html' ? '' : ': ' + files.join()));
    const html = read(dir, 'elopements.html');
    check(html.replace(Q.rows[w], '') === plain && html.split(Q.rows[w]).length === 2, 'by that one row and not a byte else');
    for (const width of [320, 390, 1280]) {
      const v = await open(dir, width);
      const got = await v.page.evaluate((f) => {
        const s = document.querySelector('select[name=' + f + ']'), l = document.querySelector('label[for=' + s.id + ']'), t = document.querySelector('#el-vision'), a = s.getBoundingClientRect(), r = document.querySelector('#el-referral').getBoundingClientRect();
        const c = document.createElement('canvas').getContext('2d'), st = getComputedStyle(s); c.font = st.fontWeight + ' ' + st.fontSize + ' ' + st.fontFamily;
        return { next: s.closest('.lf-form__row').nextElementSibling.contains(t), label: l.textContent, opts: [...s.options].map((o) => o.textContent), vals: [...s.options].map((o) => o.value), req: s.required, same: Math.abs(a.width - r.width) < 1 && Math.abs(a.height - r.height) < 1,
          wide: document.documentElement.scrollWidth <= innerWidth, room: Math.max(...[...s.options].map((o) => c.measureText(o.textContent).width)) < s.clientWidth - 40, tall: a.height };
      }, Q.field);
      check(got.next && got.label === Q.words[w][0] && got.opts.slice(1).join('|') === Q.words[w][1].join('|') && got.vals.join() === ',' + Q.values.join() && !got.req, width + ' px: right above "Tell us your vision", the words and values as hashed, not required');
      check(got.same && got.wide && got.room && got.tall >= 40, width + ' px: the same size as the form\'s other selects (' + Math.round(got.tall) + ' px tall), every answer fits, nothing runs off the side');
      check(v.errors.length === 0, width + ' px: no script error' + (v.errors.length ? ': ' + v.errors[0] : ''));
      if (PICS && width === 390) {
        fs.mkdirSync(PICS, { recursive: true });
        await v.page.addStyleTag({ content: '*{animation:none!important;transition:none!important}.lf-rise{opacity:1!important;transform:none!important}' });
        await v.page.evaluate((f) => { document.querySelector('select[name=' + f + ']').closest('.lf-form__row').previousElementSibling.scrollIntoView({ block: 'start', behavior: 'instant' }); window.scrollBy({ top: -90, behavior: 'instant' }); }, Q.field);
        await v.page.evaluate(() => document.fonts.ready); await v.page.waitForTimeout(700);
        await v.page.screenshot({ path: path.join(PICS, 'question-' + w + '-390.png') });
      }
      await v.done();
    }
    const today = path.join(tmp, w, 'site-today'); fs.cpSync(dir, today, { recursive: true, verbatimSymlinks: true }); fs.writeFileSync(path.join(today, 'elopements.html'), plain);
    const base = await send(today), blank = await send(dir), said = await send(dir, Q.values[0]);
    check(base.all.every(([k]) => k !== Q.field) && base.all.some(([k, v]) => k === 'form-name' && v === 'elopement-inquiry'), 'today\'s form, sent here: ' + base.all.length + ' fields');
    check(flat(blank.all) === flat(base.all) && blank.all.filter(([k]) => k === Q.field).join() === Q.field + ',', 'skipped: the form sends, the answer is empty, every other field is as today');
    check(flat(said.all) === flat(base.all) && said.all.some(([k, v]) => k === Q.field && v === Q.values[0]), 'answered: the form sends ' + Q.field + '=' + Q.values[0] + ', every other field is as today');
  }
  await browser.close();
  fs.rmSync(tmp, { recursive: true, force: true });
  console.log('\ncheck_form_question: ' + fails + ' failed');
  process.exit(fails ? 1 : 0);
})();
