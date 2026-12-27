#!/usr/bin/env node
/* check_quiet_hosts.js <site dir> <page> [page...]: every host each page asks for in a real browser, and what the next
   page is told about where the visitor came from. Nothing leaves this machine: only 127.0.0.1 is answered for real,
   every other request is recorded and answered empty. Prints one JSON line. Used by check_quiet.py. */
'use strict';
const fs = require('fs'), path = require('path'), http = require('http');
let core; for (const p of [process.env.PLAYWRIGHT_CORE, path.join(__dirname, '..', 'logo', 'node_modules', 'playwright-core'), 'playwright-core']) { if (!p) continue; try { core = require(p); break; } catch (e) {} }
const EXE = process.env.CHROME || path.join(process.env.HOME, '.cache/ms-playwright/chromium-1243/chrome-linux64/chrome');
const [dir, ...pages] = process.argv.slice(2);
const TYPES = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.webp': 'image/webp', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.json': 'application/json', '.txt': 'text/plain' };
const srv = http.createServer((q, r) => { let p = decodeURIComponent(new URL(q.url, 'http://x').pathname); if (p === '/') p = '/index.html'; let f = path.join(dir, p); if (!fs.existsSync(f) && fs.existsSync(f + '.html')) f += '.html';
  if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); r.end(fs.readFileSync(f)); });
srv.listen(0, '127.0.0.1', async () => { const base = 'http://127.0.0.1:' + srv.address().port, out = {};
  const b = await core.chromium.launch({ executablePath: EXE });
  for (const pg of pages) { const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true }); const hosts = new Set();
    await ctx.route('**/*', (rt) => { const u = new URL(rt.request().url()); if (u.hostname === '127.0.0.1') return rt.continue(); hosts.add(u.hostname); return rt.fulfill({ status: 200, contentType: /\.css|css2/.test(u.pathname) ? 'text/css' : 'text/javascript', body: '' }); });
    const page = await ctx.newPage(); await page.goto(base + pg, { waitUntil: 'load' }); await page.waitForTimeout(2500);
    const seen = [...hosts].sort();   // read BEFORE the walk to the next page: that page is a tagged one
    const policy = await page.evaluate(() => { const m = document.querySelector('meta[name="referrer"]'); return m ? m.content : null; });
    // the next page, as a visitor reaches it from this one: what it is told about where they came from
    await page.evaluate(() => { const a = document.createElement('a'); a.href = '/terms'; a.id = 'lf-probe'; a.textContent = 'x'; document.body.appendChild(a); });
    await Promise.all([page.waitForNavigation({ waitUntil: 'load', timeout: 20000 }).catch(() => {}), page.evaluate(() => { location.href = '/terms'; })]); await page.waitForTimeout(600);
    const ref = await page.evaluate(() => document.referrer);
    out[pg] = { hosts: seen, referrer_policy: policy, next_page_sees_referrer: ref }; await ctx.close(); }
  await b.close(); srv.close(); console.log(JSON.stringify(out)); });
