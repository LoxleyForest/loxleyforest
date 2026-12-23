#!/usr/bin/env node
/* Screenshots of a local copy of the site, for a review page. Nothing leaves this machine but the two Google
   font hosts; every other outside request is refused.
     node scripts/site/shoot.js <root> <outdir> /elopements#packages /proposals ...
   Each path is shot at 390 x 844 (phone) and 1280 x 900 (desk); a #hash scrolls to that element first; ":full"
   after a path shoots the whole page. Files: <outdir>/<name>-phone.png and -desk.png. */
'use strict';
const http = require('http'), fs = require('fs'), path = require('path');
let chromium;
for (const p of [process.env.PLAYWRIGHT_CORE, path.join(__dirname, '..', 'logo', 'node_modules', 'playwright-core'), path.join(process.env.HOME, 'work/loxleyforest/scripts/logo/node_modules/playwright-core'), 'playwright-core']) {
  if (!p) continue;
  try { chromium = require(p).chromium; break; } catch (e) {}
}
if (!chromium) { console.error('playwright-core not found'); process.exit(2); }
const EXE = process.env.CHROME || path.join(process.env.HOME, '.cache/ms-playwright/chromium-1243/chrome-linux64/chrome');
const [ROOT, OUT, ...PATHS] = process.argv.slice(2);
const root = path.resolve(ROOT);
const TYPES = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.png': 'image/png', '.jpg': 'image/jpeg', '.json': 'application/json', '.woff2': 'font/woff2', '.mp4': 'video/mp4' };
(async () => {
  const srv = http.createServer((req, res) => {
    let p = decodeURIComponent(req.url.split(/[?#]/)[0]); if (p === '/') p = '/index.html';
    let f = path.join(root, p); if (!path.extname(f) && fs.existsSync(f + '.html')) f += '.html';
    fs.readFile(f, (err, data) => { if (err) { res.writeHead(404); return res.end(); } res.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); res.end(data); });
  });
  await new Promise((ok) => srv.listen(0, '127.0.0.1', ok));
  const base = 'http://127.0.0.1:' + srv.address().port;
  fs.mkdirSync(OUT, { recursive: true });
  const browser = await chromium.launch({ executablePath: EXE });
  for (const spec of PATHS) {
    const full = /:full$/.test(spec), url = spec.replace(/:full$/, ''), hash = (url.split('#')[1] || '');
    const name = url.replace(/^\//, '').replace(/[^a-z0-9]+/gi, '-').replace(/-$/, '') || 'home';
    for (const [kind, opts] of [['phone', { viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, deviceScaleFactor: +(process.env.SCALE || 2) }], ['desk', { viewport: { width: 1280, height: 900 } }]]) {
      const ctx = await browser.newContext(opts);
      await ctx.route('**/*', (r) => { const h = new URL(r.request().url()); return h.origin === base || /fonts\.(googleapis|gstatic)\.com$/.test(h.hostname) ? r.continue() : r.abort(); });
      const page = await ctx.newPage();
      await page.goto(base + url.split('#')[0], { waitUntil: 'load' });
      await page.addStyleTag({ content: '.lf-rise{opacity:1!important;transform:none!important}*{scroll-behavior:auto!important}' });
      if (hash) await page.evaluate((h) => { const e = document.getElementById(h); if (e) window.scrollTo(0, e.getBoundingClientRect().top + scrollY - 70); }, hash);
      await page.waitForTimeout(900);
      const file = path.join(OUT, name + '-' + kind + '.png');
      await page.screenshot({ path: file, fullPage: full });
      console.log(file);
      await ctx.close();
    }
  }
  await browser.close(); srv.close();
})().catch((e) => { console.error(e); process.exit(1); });
