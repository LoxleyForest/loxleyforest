#!/usr/bin/env node
/* A surprise stays a surprise (2027-01-01): every form that offers "Proposal" lands on /success-proposal, the thank-you
   page with no advertising tag, when Proposal is picked, and on /success, which Google Ads counts, for anything else.

   Run from the repo:  node scripts/site/check_proposal_landing.js        (about 3 minutes)
   Needs playwright-core (scripts/logo/node_modules has it; or set PLAYWRIGHT_CORE) and the Chromium at
   ~/.cache/ms-playwright/chromium-1243 (never "playwright install").
   Nothing leaves this machine and nothing is submitted anywhere: the site is served from disk under a local address, the
   form's POST is caught there, every outside request is refused and named, and every name typed is made up.

   It proves, on every such page found (not a list kept here): each occasion's landing; the landing's requests to ad hosts
   (none for Proposal; for the rest Tag Manager is asked for, so the test can see it); the same with no script running
   (always the untagged page); Enter in a field as well as the button; Back, then another pick, both ways round; and that
   what is posted is, field for field, what the page's form posted before this change (the page as of 951288d, from git). */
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
const TYPES = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.webp': 'image/webp' };
const AD = /googletagmanager|google-analytics|doubleclick|googleadservices|googlesyndication|www\.google\.com|facebook|fbcdn|clarity\.ms|bing\.com|tiktok|pinterest|hotjar/i;
const BEFORE = '951288d';
const git = (f) => execFileSync('git', ['-C', ROOT, 'show', BEFORE + ':' + f], { encoding: 'utf8', maxBuffer: 1 << 26 });
let fails = 0, oks = 0;
function check(ok, what) { if (ok) oks++; else fails++; console.log((ok ? '  ok   ' : '  FAIL ') + what); }

const offers = fs.readdirSync(ROOT).filter((f) => f.endsWith('.html')).filter((f) => (fs.readFileSync(path.join(ROOT, f), 'utf8').match(/<form\b[\s\S]*?<\/form>/g) || []).some((x) => /<option\b[^>]*value="proposal"/.test(x)));

(async () => {
  let post = null, old = false;
  const srv = http.createServer((req, res) => {
    const u = req.url.split(/[?#]/)[0];
    let f = path.join(ROOT, decodeURIComponent(u));
    if (!path.extname(f)) f += '.html';
    let body = '';
    req.on('data', (d) => { body += d; }).on('end', () => {
      if (req.method === 'POST') post = { to: u, type: req.headers['content-type'], body };
      const name = path.relative(ROOT, f);
      let data;
      try { data = old && /^([a-z-]+\.html|js\/global\.js)$/.test(name) ? git(name) : fs.readFileSync(f); } catch (e) { res.writeHead(404); return res.end(); }
      res.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); res.end(data);
    });
  });
  await new Promise((ok) => srv.listen(0, '127.0.0.1', ok));
  const BASE = 'http://127.0.0.1:' + srv.address().port;
  const browser = await chromium.launch({ executablePath: EXE, args: ['--no-sandbox'] });
  const F = 'main form[name="booking-inquiry"]';

  async function open(name, opts) {
    const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, javaScriptEnabled: !(opts || {}).noscript });
    const asked = [];
    await ctx.route('**/*', (r) => { const u = new URL(r.request().url()); if (u.hostname === '127.0.0.1') return r.continue(); asked.push(u.hostname); return r.abort(); });
    const page = await ctx.newPage();
    await page.goto(BASE + '/' + name.replace('.html', '') + '?gclid=made-up-click&utm_source=check&utm_medium=m&utm_content=c');
    return { ctx, page, asked };
  }
  async function fill(page) {
    await page.fill(F + ' [name="name"]', 'Made Up'); await page.fill(F + ' [name="email"]', 'guest@example.test');
    await page.fill(F + ' [name="message"]', 'A made-up line.');
  }
  async function send(page, asked, pick, how) {
    if (pick !== null) await page.selectOption(F + ' [name="occasion"]', pick);
    post = null; asked.length = 0;
    await Promise.all([page.waitForURL(/\/success/, { timeout: 15000 }), how === 'enter' ? page.press(F + ' [name="email"]', 'Enter') : page.click(F + ' [type="submit"]')]);
    await page.waitForLoadState('load');
    return { to: post && post.to, landed: new URL(page.url()).pathname, ads: [...new Set(asked.filter((h) => AD.test(h)))], body: post && post.body, type: post && post.type };
  }
  const QUIET = '/success-proposal.html', COUNTED = '/success.html';

  console.log('pages with a form that offers Proposal: ' + offers.join(', '));
  check(offers.length >= 4 && offers.includes('book.html') && offers.includes('proposals.html'), offers.length + ' pages found');
  for (const name of offers) {
    const all = name === 'proposals.html' || name === 'where-to-propose-north-georgia.html';   // quiet pages: every inquiry, whatever is picked
    const values = [...new Set((fs.readFileSync(path.join(ROOT, name), 'utf8').match(/<select id="occasion"[\s\S]*?<\/select>/)[0].match(/value="[^"]*"/g)).map((v) => v.slice(7, -1)))];
    const wrong = [], bodies = {};
    for (const v of values) {
      const { ctx, page, asked } = await open(name); await fill(page);
      const r = await send(page, asked, v); bodies[v] = r.body + ' ' + r.type;
      const quiet = all || v === 'proposal';
      if (r.to !== (quiet ? QUIET : COUNTED) || r.landed !== r.to || (quiet ? r.ads.length : !r.ads.includes('www.googletagmanager.com'))) wrong.push(JSON.stringify(v) + ' -> ' + r.to + ' ads: ' + r.ads.join());
      await ctx.close();
    }
    check(!wrong.length, name + ': ' + values.length + ' occasions, each to its own page: ' + (all ? 'all untagged' : 'Proposal to the untagged page, no ad host asked; the rest to /success, where the tags load') + (wrong.length ? ' (' + wrong.join('; ') + ')' : ''));
    { old = true; const moved = [];
      for (const v of values) { const { ctx, page, asked } = await open(name); await fill(page); const r = await send(page, asked, v); if (r.body + ' ' + r.type !== bodies[v]) moved.push(v + ': ' + r.body + ' | ' + bodies[v]); await ctx.close(); }
      old = false;
      check(!moved.length && /form-name=booking-inquiry/.test(bodies.proposal) && /occasion=proposal/.test(bodies.proposal) && /gclid=made-up-click/.test(bodies.proposal), name + ': what is posted is byte for byte what it was before, for every occasion (form name, fields, order, the ad click)' + (moved.length ? ' MOVED ' + moved[0] : '')); }
    { const ns = [];
      for (const v of ['proposal', 'getaway']) { const { ctx, page, asked } = await open(name, { noscript: true }); await fill(page); const r = await send(page, asked, v); if (r.to !== QUIET || r.ads.length) ns.push(v + ' -> ' + r.to + ' ' + r.ads.join()); await ctx.close(); }
      check(!ns.length, name + ': with no script running, Proposal (and everything else) lands on the untagged page' + (ns.length ? ' (' + ns.join('; ') + ')' : '')); }
    if (!all) {
      const { ctx, page, asked } = await open(name); await fill(page);
      const a = await send(page, asked, 'getaway', 'enter'); await page.goBack(); await page.waitForSelector(F); await fill(page);
      const b = await send(page, asked, 'proposal', 'enter'); await page.goBack(); await page.waitForSelector(F); await fill(page);
      const c = await send(page, asked, 'birthday');
      check(a.to === COUNTED && b.to === QUIET && !b.ads.length && c.to === COUNTED, name + ': sent with Enter; then Back and Proposal; then Back and Birthday: each to its own page (' + [a.to, b.to, c.to].join(', ') + ')');
      await ctx.close();
    }
  }
  await browser.close(); srv.close();
  console.log(`\ncheck_proposal_landing: ${oks} ok, ${fails} failed`);
  process.exit(fails ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(1); });
