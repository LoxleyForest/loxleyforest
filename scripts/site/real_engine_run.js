#!/usr/bin/env node
/* The checkout pages against the REAL engine (Mick's word of 2026-12-22, by the Chief): not a mock.
   The Forge's seed script starts its engine on this machine over a scratch ledger with a fake Stripe inside it
   (never the droplet, never a key) and prints one token per state. This drives the private preview copy of the
   offer page against that engine and writes down what the engine REALLY answered beside what the page showed and
   what the page reads.

   Run from the repo (branch dark/checkout-hold):
     PLAYWRIGHT_CORE=... node scripts/site/real_engine_run.js <engine base, e.g. http://127.0.0.1:8378> <states.json> [out.md]
   states.json: [{"state": "<the Forge's name for it>", "token": "...", "kind": "offer" | "invite" | "session",
                  "do": "none" | "hold" | "sign" | "invite-hold" | "reload"}]
   The site copy is served on 127.0.0.1:8377 (the origin the engine is told to allow).

   Nothing here is a standing check yet: it needs an engine running. It sends nothing anywhere but that engine. */
'use strict';
const fs = require('fs'), os = require('os'), path = require('path'), http = require('http');
const { spawnSync } = require('child_process');
const ROOT = path.resolve(__dirname, '..', '..');
const { chromium } = require(process.env.PLAYWRIGHT_CORE || 'playwright-core');
const EXE = process.env.CHROME || path.join(process.env.HOME, '.cache/ms-playwright/chromium-1243/chrome-linux64/chrome');   // as the standing checks
const [ENGINE, STATES_FILE, OUT] = process.argv.slice(2);
if (!ENGINE || !STATES_FILE) { console.error('usage: real_engine_run.js <engine base> <states.json> [out.md]'); process.exit(2); }
if (!/^http:\/\/127\.0\.0\.1:\d+$/.test(ENGINE)) { console.error('the engine must be a local one, http://127.0.0.1:<port>; this never runs against the droplet'); process.exit(2); }
const STATES = JSON.parse(fs.readFileSync(STATES_FILE, 'utf8'));
const PORT = 8377;

// What js/offer.js reads from each answer (kept here by hand; the table says which of them the engine sent).
const READS = {
  '/v1/offer': ['agreement_label', 'status', 'clearing', 'clearing_of', 'package.name', 'check_in', 'check_out', 'modes', 'total_cents', 'retainer_cents', 'balance_cents', 'balance_due',
    'due_today_cents', 'staged_terms.deposit_pct', 'staged_terms.hold_cents', 'staged_terms.hold_hours', 'hold.state', 'hold.hours', 'agreement.text', 'agreement.version', 'agreement.choices', 'lines'],
  '/v1/offer/hold': ['client_secret'],
  '/v1/offer/checkout': ['client_secret', 'confirmed'],
  '/v1/booked': ['status', 'offer_token', 'package', 'check_in', 'check_out', 'total_cents', 'paid_cents', 'payments'],
  '/v1/invitation': ['payment_paragraph', 'payment_paragraph_label', 'package.name', 'check_in', 'check_out', 'modes', 'total_cents', 'retainer_cents', 'balance_cents', 'balance_due', 'staged_terms.deposit_pct', 'staged_terms.hold_cents',
    'staged_terms.hold_hours', 'hold.mode', 'hold.hours', 'days', 'lines', 'open_dates', 'words'],
  '/v1/invitation/hold': ['token', 'client_secret'],
};
// Only read once the answer is an open, rendered offer: a closed, booked or clearing answer rightly carries none of them.
const dig = (o, k) => k.split('.').reduce((a, p) => (a == null ? undefined : a[p]), o);
const shape = (v, depth) => {
  if (v === null) return 'null';
  if (Array.isArray(v)) return '[' + (v.length ? shape(v[0], depth + 1) + (v.length > 1 ? ', …×' + v.length : '') : '') + ']';
  if (typeof v === 'object') return depth > 1 ? '{…}' : '{' + Object.keys(v).map((k) => k + ': ' + shape(v[k], depth + 1)).join(', ') + '}';
  if (typeof v === 'string') return v.length > 28 ? '"' + v.slice(0, 12) + '…"(' + v.length + ')' : JSON.stringify(v);
  return String(v);
};

function serve(dir) {
  const types = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.json': 'application/json', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.png': 'image/png', '.jpg': 'image/jpeg' };
  return new Promise((resolve) => {
    const s = http.createServer((req, res) => {
      let p = decodeURIComponent(new URL(req.url, 'http://x').pathname);
      if (p === '/elopement/offer') p = '/elopement-offer.html';   // Netlify's own rewrite (netlify.toml)
      let f = path.join(dir, p);
      if (fs.existsSync(f) && fs.statSync(f).isDirectory()) f = path.join(f, 'index.html');
      if (!fs.existsSync(f) && fs.existsSync(f + '.html')) f += '.html';
      if (!fs.existsSync(f)) { res.writeHead(404); return res.end('not found'); }
      res.writeHead(200, { 'Content-Type': types[path.extname(f)] || 'application/octet-stream' });
      fs.createReadStream(f).pipe(res);
    }).listen(PORT, '127.0.0.1', () => resolve(s));
  });
}

(async () => {
  // The private preview copy, its words on (LF_PREVIEW_HOLD=1), and its engine address turned to the local one.
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'lf-real-')), copy = path.join(tmp, 'site');
  const pc = spawnSync('sh', [path.join(__dirname, 'preview_copy.sh'), copy, 'LF_PREVIEW_HOLD=1'], { encoding: 'utf8' });
  if (pc.status !== 0) { console.error('the preview copy did not build\n' + pc.stdout + pc.stderr); process.exit(1); }
  let turned = 0;
  for (const f of [path.join(copy, 'elopement-offer.html'), path.join(copy, 'your-day.html')]) {
    if (!fs.existsSync(f)) continue;
    const t = fs.readFileSync(f, 'utf8'), u = t.split('data-api="https://book.loxleyforest.com"').join('data-api="' + ENGINE + '"');
    if (u !== t) { fs.writeFileSync(f, u); turned++; }
  }
  if (!turned) { console.error('no page in the copy carried the engine\'s address'); process.exit(1); }
  const srv = await serve(copy), base = 'http://127.0.0.1:' + PORT;
  const browser = await chromium.launch({ executablePath: EXE });
  const rows = [], outside = [];

  for (const st of STATES) {
    const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true });
    const calls = [];
    await ctx.route('**/*', async (route) => {
      const u = new URL(route.request().url());
      if (u.origin === base || u.origin === ENGINE) return route.continue();       // the site copy and the REAL engine: untouched
      if (u.hostname === 'js.stripe.com') return route.fulfill({ status: 200, contentType: 'text/javascript',
        body: 'window.Stripe=function(){return{initEmbeddedCheckout:function(o){window.__mounted=(o&&(o.clientSecret||(o.fetchClientSecret&&"fn")))||"?";return Promise.resolve({mount:function(t){document.querySelector(t).textContent="[the card form would open here]"},destroy:function(){}})}}};' });
      if (!/fonts\.(googleapis|gstatic)\.com$/.test(u.hostname)) outside.push(u.hostname);
      return route.fulfill({ status: 200, contentType: /\.js|gtm|gtag/.test(u.pathname) ? 'text/javascript' : 'text/plain', body: '' });
    });
    const page = await ctx.newPage();
    const errors = [];
    page.on('pageerror', (e) => errors.push(String(e)));
    page.on('response', async (r) => {
      const u = new URL(r.url());
      if (u.origin !== ENGINE || r.request().method() === 'OPTIONS' || u.pathname === '/v1/funnel') return;
      let body = null; try { body = await r.json(); } catch (e) {}
      let sent = null; try { sent = JSON.parse(r.request().postData() || 'null'); } catch (e) {}
      calls.push({ path: u.pathname, status: r.status(), sent: sent, body: body });
    });
    const settle = () => page.waitForTimeout(1500);
    const url = st.kind === 'session' ? base + '/elopement/offer?session_id=' + encodeURIComponent(st.token)
      : st.kind === 'invite' ? base + '/elopement/offer#invite=' + st.token + '&for=' + encodeURIComponent(st.names || 'Ana and Luis')
      : base + '/elopement/offer#offer=' + st.token;
    await page.goto(url); await settle();
    const sign = async () => {
      if (!(await page.$('#eo-paybtn'))) return 'no pay button to press';
      await page.fill('#eo-name', 'Test Signer'); await page.check('#eo-tick');
      // every question in the agreement answered with its first option, where none is set already
      for (const set of await page.$$('.eo-choice')) { if (!(await set.$('input:checked'))) { const first = await set.$('input[type=radio]'); if (first) await first.check(); } }
      await page.click('#eo-paybtn'); await settle(); return 'signed';
    };
    const look = () => page.evaluate(() => {
      const q = (s) => { const n = document.querySelector(s); return n && n.checkVisibility() ? n.textContent.replace(/\s+/g, ' ').trim() : null; };
      const all = document.getElementById('eo') ? document.getElementById('eo').innerText.replace(/\s+/g, ' ').trim() : '';
      return { hold: q('#eo-holdbtn'), pay: q('#eo-paybtn'), ask: q('#eo-askbtn'), error: q('#eo-error'), holdLine: q('.eo-hold'), heading: q('#eo-price-h'), total: [q('.eo-total__label'), q('.eo-total__sum')].filter(Boolean).join(' '),
        rows: Array.prototype.map.call(document.querySelectorAll('.eo-price li'), (n) => n.checkVisibility() ? n.textContent.replace(/\s+/g, ' ').trim() : null).filter(Boolean), each: q('.eo-each summary'),
        ways: Array.prototype.map.call(document.querySelectorAll('.eo-way'), (n) => n.textContent.replace(/\s+/g, ' ').trim()),
        payterms: Array.prototype.map.call(document.querySelectorAll('#eo-ag-label, #eo-payterms-h, #eo-payterms-later-h, .eo-payterms__box'), (n) => n.checkVisibility() ? (n.className.indexOf('eo-payterms__box') >= 0 ? '[box] ' : '[line] ') + n.textContent.replace(/\s+/g, ' ').trim() : null).filter(Boolean),
        daywords: Array.prototype.map.call(document.querySelectorAll('.eo-sub'), (n) => n.checkVisibility() && /hold on your card keeps your dates/.test(n.textContent) ? n.textContent.replace(/\s+/g, ' ').trim() : null).filter(Boolean),
        payBox: q('#eo-pay'), done: q('.eo-done'), wait: q('[data-eo-wait]'), mounted: window.__mounted || null, tail: all.slice(-260) };
    });
    const first = await look();
    let did = 'opened';
    if (st.do === 'hold') { if (await page.$('#eo-holdbtn')) { await page.click('#eo-holdbtn'); await settle(); did = 'pressed Hold our date'; } else did = 'no Hold button to press'; }
    if (st.do === 'sign') did = await sign();
    if (st.do === 'invite-hold') { if (await page.$('#eo-askbtn')) { await page.click('#eo-askbtn'); await settle(); did = 'pressed the Invitation\'s button'; } else did = 'no Invitation button'; }
    if (st.do === 'sign-reload') { did = await sign(); await page.reload(); await settle(); did += ', then reloaded'; }
    const seen = await look();
    // The page's photographs load as they come into view; a picture of the whole page taken at once shows blank
    // blocks where they would be. So the page is walked top to bottom first and every image waited for.
    const pics = await page.evaluate(async () => {
      for (let y = 0; y < document.documentElement.scrollHeight; y += 500) { window.scrollTo(0, y); await new Promise((r) => setTimeout(r, 120)); }
      const imgs = Array.prototype.slice.call(document.querySelectorAll('#eo img'));
      await Promise.all(imgs.map((i) => i.complete ? null : new Promise((r) => { i.onload = i.onerror = r; setTimeout(r, 4000); })));
      window.scrollTo(0, 0);
      return { n: imgs.length, broken: imgs.filter((i) => !i.naturalWidth).map((i) => i.getAttribute('src')) };
    });
    seen.pics = pics;
    fs.mkdirSync(path.join(ROOT, 'tmp', 'real'), { recursive: true });
    await page.screenshot({ path: path.join(ROOT, 'tmp', 'real', String(st.state).replace(/[^a-z0-9]+/gi, '-').toLowerCase() + '.png'), fullPage: true });
    rows.push({ st, did, calls, seen, first, errors });
    await ctx.close();
  }
  await browser.close(); srv.close(); fs.rmSync(tmp, { recursive: true, force: true });

  // The record: per state, every answer the real engine gave (its keys and shapes), which of the keys the page reads
  // were missing from an answer that rendered, and what the page showed.
  const L = ['# The checkout pages against the real engine', '', 'Engine: ' + ENGINE + ' (the Forge\'s scratch ledger, fake Stripe inside it). Site: the private preview copy of dark/checkout-hold, words on.', ''];
  for (const r of rows) {
    L.push('## ' + r.st.state, '', 'Did: ' + r.did + '.', '');
    if (r.first && (r.first.payterms.length || r.first.daywords.length)) {   // as the page opened, before anything was pressed
      if (r.first.payterms.length) L.push('As it opened, the line over the agreement and the payment part above the button: ' + r.first.payterms.map((x) => '"' + (x.length > 150 ? x.slice(0, 150) + '...' : x) + '"').join(' | '), '');
      if (r.first.daywords.length) L.push('As it opened, the day-page sentence: "' + r.first.daywords.join('" | "') + '"', '');
    }
    for (const c of r.calls) {
      L.push('- `' + c.path + '` → ' + c.status + (c.sent ? ' (sent keys: ' + Object.keys(c.sent).join(', ') + ')' : ''));
      L.push('  - answered: `' + shape(c.body, 0) + '`');
      const reads = READS[c.path];
      const rendered = c.status === 200 && c.body && !(c.path === '/v1/offer' && (c.body.status !== 'open' || c.body.clearing)) && !(c.path === '/v1/booked');
      if (reads && rendered) {
        const missing = reads.filter((k) => dig(c.body, k) === undefined && k !== 'clearing_of' && k !== 'clearing');
        L.push('  - the page reads and the engine did not send: ' + (missing.length ? '**' + missing.join(', ') + '**' : 'nothing missing'));
      }
    }
    const s = r.seen;
    const say = (s) => [s.heading && 'heading "' + s.heading + '"', s.rows.length && 'rows ' + s.rows.map((x) => '"' + x + '"').join(' | '), s.total && 'total "' + s.total + '"', s.each && 'closed list "' + s.each + '"',
      s.hold && 'Hold button "' + s.hold + '"', s.pay && 'pay button "' + s.pay + '"', s.ask && 'Invitation button "' + s.ask + '"', s.holdLine && 'hold line "' + s.holdLine + '"',
      s.ways.length && 'ways to pay: ' + s.ways.map((x) => '"' + x + '"').join(' | '), s.error && 'error line "' + s.error + '"', s.payBox && 'card box "' + s.payBox + '" (secret ' + s.mounted + ')', s.done && 'end "' + s.done + '"',
      s.wait && 'only this line: "' + s.wait + '"'].filter(Boolean).join('; ');
    if (r.did !== 'opened') L.push('', 'On opening, the page showed: ' + say(r.first) + '.');
    L.push('', 'Then the page showed: ' + say(s) + '.', '');
    if (0) L.push('', 'The page showed: ' + [s.hold && 'Hold button "' + s.hold + '"', s.pay && 'pay button "' + s.pay + '"', s.ask && 'Invitation button "' + s.ask + '"', s.holdLine && 'hold line "' + s.holdLine + '"',
      s.ways.length && 'ways to pay: ' + s.ways.map((x) => '"' + x + '"').join(' | '), s.error && 'error line "' + s.error + '"', s.payBox && 'card box "' + s.payBox + '" (secret ' + s.mounted + ')', s.done && 'end "' + s.done + '"',
      s.wait && 'only this line: "' + s.wait + '"'].filter(Boolean).join('; ') + '.', '');
    if (s.pics && s.pics.broken.length) L.push('**A photograph did not load: ' + s.pics.broken.join(', ') + '**', '');
    if (r.errors.length) L.push('**SCRIPT ERROR on the page: ' + r.errors[0] + '**', '');
  }
  if (outside.length) L.push('Other hosts the page asked for (answered empty here): ' + Array.from(new Set(outside)).join(', '), '');
  const text = L.join('\n') + '\n';
  if (OUT) fs.writeFileSync(OUT, text);
  console.log(text);
})().catch((e) => { console.error(e); process.exit(2); });
