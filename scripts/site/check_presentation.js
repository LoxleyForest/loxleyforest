#!/usr/bin/env node
/* The presentation route, ON, in a real browser on a preview copy (built with LF_PREVIEW_PRESENTATION=1), nothing
   leaving this machine.   Run:  PR_ROOT=<the copy> node scripts/site/check_presentation.js   (SHOTS=<dir> saves pictures)
   The OFF state is check_presentation.py's. Sections are added as the route's sections are built. */
'use strict';
const http = require('http'), fs = require('fs'), path = require('path');
let chromium;
for (const p of [process.env.PLAYWRIGHT_CORE, path.join(__dirname, '..', 'logo', 'node_modules', 'playwright-core'), 'playwright-core']) { if (!p) continue; try { chromium = require(p).chromium; break; } catch (e) {} }
if (!chromium) { console.error('playwright-core not found (set PLAYWRIGHT_CORE)'); process.exit(2); }
if (!process.env.PR_ROOT) { console.error('PR_ROOT=<a copy built with LF_PREVIEW_PRESENTATION=1>'); process.exit(2); }
const ROOT = path.resolve(process.env.PR_ROOT);
const EXE = process.env.CHROME || path.join(process.env.HOME, '.cache/ms-playwright/chromium-1243/chrome-linux64/chrome');
const SHOTS = process.env.SHOTS || '';
const TYPES = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.png': 'image/png', '.jpg': 'image/jpeg', '.woff2': 'font/woff2' };
let ok = 0, bad = 0;
function check(c, what) { if (c) { ok++; console.log('  ok   ' + what); } else { bad++; console.log('  FAIL ' + what); } }
const read = (n) => fs.readFileSync(path.join(ROOT, n), 'utf8');
const srv = http.createServer((req, res) => {
  let p = decodeURIComponent(req.url.split(/[?#]/)[0]); if (p === '/') p = '/index.html';
  let f = path.join(ROOT, p);
  if (!path.extname(f) && fs.existsSync(f + '.html')) f += '.html';
  fs.readFile(f, (e, d) => { if (e) { res.writeHead(404); return res.end(); } res.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); res.end(d); });
});
srv.listen(0, '127.0.0.1', async () => {
  const BASE = 'http://127.0.0.1:' + srv.address().port;
  const browser = await chromium.launch({ executablePath: EXE, args: ['--no-sandbox'] });
  const errors = [];
  async function open(url, phone) {
    const ctx = await browser.newContext(phone ? { viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, deviceScaleFactor: 1 } : { viewport: { width: 1440, height: 900 } });
    const st = { bytes: 0, missing: [] };
    await ctx.route('**/*', (r) => r.request().url().startsWith(BASE) ? r.continue() : r.abort());
    const page = await ctx.newPage();
    page.on('pageerror', (e) => errors.push(url + ': ' + e));
    page.on('response', async (r) => { if (!r.url().startsWith(BASE)) return; if (r.status() >= 400) st.missing.push(r.url().slice(BASE.length)); try { st.bytes += (await r.body()).length; } catch (e) {} });
    await page.goto(BASE + url + '?house=1', { waitUntil: 'load' });
    await page.waitForTimeout(800);
    st.first = st.bytes;
    return { ctx, page, st };
  }
  const go = (page, y) => page.evaluate((y) => { if (window.lfLenis) window.lfLenis.scrollTo(y, { immediate: true }); else window.scrollTo(0, y); }, y).then(() => page.waitForTimeout(140));
  async function walk(page) { const h = await page.evaluate(() => document.documentElement.scrollHeight); for (let y = 0; y < h; y += 700) await go(page, y); await page.waitForTimeout(500); await go(page, 0); }
  const pics = (page, sel) => page.evaluate((sel) => Array.prototype.map.call(document.querySelectorAll(sel), (i) => ({ src: (i.currentSrc || i.src).replace(/^.*\/images\//, ''), alt: i.alt, w: i.naturalWidth, lazy: i.loading === 'lazy', pos: getComputedStyle(i).objectPosition })), sel);
  async function shots(page, name, n) { if (!SHOTS) return; fs.mkdirSync(SHOTS, { recursive: true }); await page.addStyleTag({ content: '.lf-rise{opacity:1!important;transform:none!important}.book-fab,.lf-talk{display:none!important}' }); const vh = page.viewportSize().height; for (let i = 0; i < n; i++) { await go(page, i * vh); await page.waitForTimeout(200); await page.screenshot({ path: path.join(SHOTS, name + '-' + String(i + 1).padStart(2, '0') + '.png') }); } await go(page, 0); }

  try {
    // ================= A. /elopements: the pictures
    const html = read('elopements.html');
    check(!/img_1717|img_2546|eq3a0154|aerial-bridge/.test(html), 'A: /elopements names none of the four old pictures (the two phone snapshots, the trunk, the pumpkins)');
    check(/<meta property="og:image" content="https:\/\/loxleyforest\.com\/images\/v2\/pk-dusk-bridge-share\.jpg">/.test(html) && /og:image:width" content="1200"/.test(html) && /og:image:height" content="630"/.test(html), 'A2: the share picture is the page\'s own, 1200 x 630');
    check(/"image": \[\s*"https:\/\/loxleyforest\.com\/images\/v2\/pk-dusk-bridge-1600\.webp"/.test(html), 'A1: the schema\'s image follows the hero');
    let v = await open('/elopements', true), page = v.page;
    let hero = (await pics(page, '.lf-hero .hero__media img'))[0];
    check(hero.src === 'v2/pk-dusk-bridge-800.webp' && hero.w === 800 && hero.pos === '55% 50%' && /lit rails/.test(hero.alt), 'A1: a phone\'s hero is the dusk bridge, the 800 alone, held at 55% 50%');
    check(v.st.first < 1000000, 'A: the first view on a phone is under 1 MB (' + Math.round(v.st.first / 1024) + ' KB)');
    await walk(page);
    const sp = await pics(page, '.lf-space img');
    check(sp.length === 3 && sp[0].src.indexOf('pk-bridge-summer') > 0 && sp[1].src.indexOf('pk-fire-circle-chairs') > 0 && sp[2].src.indexOf('pk-sky-deck-blue-hour') > 0, 'A3 to A5: the three ceremony spaces carry the picks');
    check(sp[0].pos === '50% 45%' && sp[1].pos === '50% 62%' && sp[2].pos === '50% 58%' && sp.every((s) => s.alt && s.w > 0), 'A3 to A5: each held at its focus point, each with its alt, each loaded');
    const extra = await page.evaluate(() => { const q = (s) => document.querySelector(s); const room = q('.lf-pr-room'), wide = q('.lf-pr-wide'), ask = q('.lf-pr-ask'); const after = (a, b) => !!(a && b && (a.compareDocumentPosition(b) & Node.DOCUMENT_POSITION_FOLLOWING)); return { room: !!room && room.previousElementSibling.classList.contains('lf-el-coda'), wide: after(q('#packages'), wide) && after(wide, q('.lf-reviews')), ask: !!ask && !!ask.closest('#inquiry') && after(ask, q('#inquiry form')), band: !!document.querySelector('#wedding img') }; });
    check(extra.room, 'A6: the room sits under the coda');
    check(extra.wide, 'A7: the treehouse at dusk sits between the cards and the reviews');
    check(extra.ask && !extra.band, 'A8: the lit bridge is at the bottom form, and no band carries a picture');
    const low = await pics(page, '.lf-pr-room img, .lf-pr-wide img, .lf-pr-ask img');
    check(low.length === 3 && low.every((p) => p.lazy && p.w > 0 && p.alt), 'A6 to A8: loaded lazily, each with its alt');
    check(low[1].src === 'v2/pk-dusk-peaks-phone-800.webp', 'A7: a phone takes its own 4:3 cut');
    check(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth), 'A: nothing runs off the side of a phone');
    check(v.st.missing.length === 0, 'A: no file is missing (' + v.st.missing.join(' ') + ')');
    await shots(page, 'elopements-phone', 6);
    if (SHOTS) { await page.evaluate(() => document.querySelector('#inquiry').scrollIntoView()); await page.waitForTimeout(400); await page.screenshot({ path: path.join(SHOTS, 'elopements-phone-form.png') }); }
    await v.ctx.close();
    v = await open('/elopements', false); page = v.page;
    hero = (await pics(page, '.lf-hero .hero__media img'))[0];
    check(hero.src === 'v2/pk-dusk-bridge-1600.webp' && hero.pos === '40% 50%', 'A1: a desk\'s hero is the 1600, held so the canvas is whole');
    await walk(page);
    check(await page.evaluate(() => { const f = document.querySelector('.lf-pr-ask').getBoundingClientRect(), h = document.querySelector('#iq-h').getBoundingClientRect(); return f.right < h.left && Math.abs(f.top - h.top) < 200; }), 'A8: on a desk the lit bridge sits beside the ask heading');
    check((await pics(page, '.lf-pr-wide img'))[0].src === 'v2/pk-dusk-peaks-1600.webp', 'A7: a desk takes the 16:9 cut');
    check(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth), 'A: nothing runs off the side of a desk');
    await shots(page, 'elopements-desk', 1);
    await v.ctx.close();

    check(errors.length === 0, 'no script error (' + errors.join(' | ') + ')');
  } catch (e) { bad++; console.log('  FAIL the check itself: ' + (e && e.stack || e)); }
  await browser.close(); srv.close();
  console.log('check_presentation ON: ' + ok + ' passed, ' + bad + ' failed');
  process.exit(bad ? 1 : 0);
});
