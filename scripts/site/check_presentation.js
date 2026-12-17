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
    check(sp.length === 3 && sp[0].src.indexOf('pk-bridge-summer') > 0 && sp[1].src.indexOf('pk-fire-dressed-1') > 0 && sp[2].src.indexOf('pk-sky-deck-blue-hour') > 0, 'A3 to A5: the three ceremony spaces carry the picks');
    check(sp[0].pos === '50% 45%' && sp[1].pos === '50% 55%' && sp[2].pos === '50% 58%' && sp.every((s) => s.alt && s.w > 0), 'A3 to A5: each held at its focus point, each with its alt, each loaded');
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

    // ================= B. /elopements: order and the buttons
    check((read('elopements.html').match(/Not included:/g) || []).length === 1, 'B8: one "Not included" line on the page');
    check(/<body class="v2" data-lf-pr="1"/.test(read('elopements.html')) && /<body class="v2" data-lf-pr="1"/.test(read('index.html')), 'the mark the scripts wait for is on the built pages');
    v = await open('/elopements', true); page = v.page;
    const cards = await page.evaluate(() => Array.prototype.map.call(document.querySelectorAll('#packages .lf-pkg'), (c) => ({ name: c.querySelector('.lf-pkg__name').textContent, featured: c.classList.contains('lf-pkg--featured') })));
    check(cards.map((c) => c.name).join(', ') === 'The Vow, The Crossing, Firelight, The Falls', 'B1: the cards read The Vow, The Crossing, Firelight, The Falls');
    check(cards[0].featured && cards.filter((c) => c.featured).length === 1, 'B1: The Vow is the one featured card');
    check(await page.evaluate(() => { const not = document.querySelector('.lf-pkgs__not'); return !!not && !document.querySelector('.lf-pkg .lf-pkg__not') && !!(document.querySelector('.lf-pkgs').compareDocumentPosition(not) & Node.DOCUMENT_POSITION_FOLLOWING); }), 'B8: the line sits under the cards, on none of them');
    check(await page.evaluate(() => getComputedStyle(document.querySelector('.lf-statement + .lf-body')).textAlign === 'left' && getComputedStyle(document.querySelector('.lf-statement')).textAlign === 'center'), 'B7: on a phone the aisle paragraphs read from the left, the statement centred');
    const rv = await page.evaluate(() => ({ n: document.querySelectorAll('.lf-rv__card').length, first: document.querySelector('.lf-rv__card').textContent, count: document.querySelector('.lf-rv__count').textContent.replace(/\s+/g, ' ').trim() }));
    check(rv.n === 12 && /honeymoon/.test(rv.first) && rv.count === '1 / 12', 'B9: the carousel opens on the honeymoon stay, twelve cards (' + rv.count + ')');
    // B6: the fixed button while the thumb moves down
    const vh = 844; let shown = 0, away = 0; const total = await page.evaluate(() => document.documentElement.scrollHeight);
    const formTop = await page.evaluate(() => document.querySelector('#inquiry').getBoundingClientRect().top + window.scrollY);
    for (let n = 3; n <= 11; n++) { await go(page, (n - 1) * vh - 60); await go(page, (n - 1) * vh); const f = await page.evaluate(() => { const f = document.querySelector('.book-fab'); return { hidden: f.classList.contains('is-hidden'), away: f.classList.contains('is-away') }; }); if ((n - 1) * vh + vh > formTop) { away += f.away ? 1 : 0; continue; } if (!f.hidden && !f.away) shown++; else console.log('       screen ' + n + ': ' + JSON.stringify(f)); }
    const before = Math.min(11, Math.floor((formTop - vh) / vh) + 1) - 2;
    check(shown === before, 'B6: scrolling down, the fixed button shows on every screen from 3 until the form (' + shown + ' of ' + before + ')');
    await go(page, 0); await go(page, 300);
    check(await page.evaluate(() => document.querySelector('.book-fab').classList.contains('is-hidden')), 'B6: it still waits over the first screen');
    await v.ctx.close();
    // B5: the talk card. A fresh visit lingers on the hero for 61 s: no card. Then 60% of the page: the card.
    v = await open('/elopements', true); page = v.page;
    await page.waitForTimeout(61000);
    check(await page.evaluate(() => !document.querySelector('.lf-talk')), 'B5: 61 s on the hero raises no card');
    const H = await page.evaluate(() => document.documentElement.scrollHeight);
    await go(page, Math.round(H * 0.4)); await page.waitForTimeout(1500);
    check(await page.evaluate(() => !document.querySelector('.lf-talk')), 'B5: nor does 45% of the page');
    await go(page, Math.round(H * 0.62) - 844 + 100); await go(page, Math.round(H * 0.62) - 844 + 160); await page.waitForTimeout(2500);
    check(await page.evaluate(() => { const c = document.querySelector('.lf-talk'); return !!c && c.classList.contains('is-in'); }), 'B5: 60% of the page raises it');
    await go(page, 0); await page.waitForTimeout(900);
    check(await page.evaluate(() => { const c = document.querySelector('.lf-talk'); if (!c || !c.classList.contains('is-in') || c.classList.contains('is-away')) return true; const a = c.getBoundingClientRect(), h = document.querySelector('main h1').getBoundingClientRect(); return !(a.left < h.right && a.right > h.left && a.top < h.bottom && a.bottom > h.top); }), 'B5: back at the top, the card is not over the headline');
    await v.ctx.close();
    // a desk
    v = await open('/elopements', false); page = v.page;
    const hb = await page.evaluate(() => { const b = document.querySelector('.lf-hdr__book'); const r = b.getBoundingClientRect(), n = document.querySelector('.lf-hdr__nav').getBoundingClientRect(); return { href: b.getAttribute('href'), text: b.textContent.trim(), clear: r.left >= n.right - 1 && r.right <= window.innerWidth }; });
    check(hb.href === '#inquiry' && hb.text === 'Inquire about your date' && hb.clear, 'B3: a desk header\'s gold button reads the ask words, points at the ask, and fits beside the nav');
    await page.click('.lf-hdr__book'); await page.waitForTimeout(1800);
    check(await page.evaluate(() => { const r = document.querySelector('#inquiry').getBoundingClientRect(); return r.top < window.innerHeight * 0.5 && r.bottom > 0 && location.pathname === '/elopements'; }), 'B3: a click lands on the ask, never /book');
    // B5 on a desk: the leaving pointer raises the card only once the visitor is past the first screen
    { const d = await open('/elopements', false); const leave = () => d.page.evaluate(() => document.dispatchEvent(new MouseEvent('mouseout', { clientY: 0, relatedTarget: null, bubbles: true })));
      await d.page.waitForTimeout(6500); await leave(); await d.page.waitForTimeout(1200);
      check(await d.page.evaluate(() => !document.querySelector('.lf-talk')), 'B5: a pointer leaving from the first screen raises no card');
      await go(d.page, 1400); await d.page.waitForTimeout(300); await leave(); await d.page.waitForTimeout(1500);
      check(await d.page.evaluate(() => !!document.querySelector('.lf-talk')), 'B5: past the first screen, a leaving pointer raises it');
      await d.ctx.close(); }
    // (the cards rise into place as they come on screen; measure them at rest, or a card caught mid-rise reads a few px off its row)
    await page.addStyleTag({ content: '.lf-rise{opacity:1!important;transform:none!important;transition:none!important}' }); await page.waitForTimeout(300);
    const lay = await page.evaluate(() => { const c = Array.prototype.map.call(document.querySelectorAll('#packages .lf-pkg'), (e) => e.getBoundingClientRect()); const g = document.querySelector('.lf-pkgs').getBoundingClientRect(); return { row: Math.abs(c[0].top - c[1].top) < 2 && Math.abs(c[1].top - c[2].top) < 2, falls: Math.abs(c[3].width - g.width) < 2 && c[3].top > c[0].bottom - 1, even: Math.abs(c[0].height - c[2].height) < 2 }; });
    check(lay.row && lay.falls && lay.even, 'B2: on a desk the three cards share a row and The Falls runs full width under them');
    const nav = await page.evaluate(() => { window.scrollTo(0, 0); return Array.prototype.map.call(document.querySelectorAll('.lf-hdr__nav a'), (a) => a.textContent.trim()).join(', '); });
    check(/Elopements/.test(nav) && /Local Guide/.test(nav), 'B4: the nav is there to be read over the hero (' + nav + '); no gradient added, by eye on elopements-desk-01.png');
    check(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth), 'B: nothing runs off the side of a desk');
    await v.ctx.close();
    for (const w of [1024, 1180]) { const ctx = await browser.newContext({ viewport: { width: w, height: 800 } }); await ctx.route('**/*', (r) => r.request().url().startsWith(BASE) ? r.continue() : r.abort()); const pg = await ctx.newPage(); await pg.goto(BASE + '/elopements'); await pg.waitForTimeout(500); check(await pg.evaluate(() => { const b = document.querySelector('.lf-hdr__book').getBoundingClientRect(), n = document.querySelector('.lf-hdr__nav').getBoundingClientRect(); const shown = getComputedStyle(document.querySelector('.lf-hdr__nav')).display !== 'none'; return (!shown || b.left >= n.right - 1) && b.right <= window.innerWidth && document.documentElement.scrollWidth <= window.innerWidth; }), 'B3: the longer button fits the header at ' + w + ' px'); await ctx.close(); }

    // ================= C. /your-day: the picker's pictures
    for (const n of ['your-day.html', 'elopement-offer.html']) {
      const h = read(n);
      const sets = {}; (h.match(/<template data-eo-photos="[^"]+">[\s\S]*?<\/template>/g) || []).forEach((t) => { sets[t.match(/data-eo-photos="([^"]+)"/)[1]] = (t.match(/<img src="\/?images\/v2\/([a-z0-9_-]+)-800\.webp"/g) || []).map((m) => m.match(/v2\/([a-z0-9_-]+)-800/)[1]); });
      check(JSON.stringify(sets) === JSON.stringify({ 'the-crossing': ['ra-bridge-dusk', 'pk-last-planks', 'ra-deck-dusk', 'pk-room-day'], 'the-vow': ['pk-fire-dressed-2', 'pk-sky-deck-blue-hour', 'ra-bridge-dusk', 'pk-room-day'], 'the-falls': ['waterfall-falls', 'pk-last-planks', 'ra-deck-dusk', 'pk-room-day'], 'firelight': ['pk-fire-dressed-3', 'pk-sky-deck-blue-hour', 'ra-bridge-dusk', 'pk-room-day'] }), 'C: ' + n + ' carries the four sets as routed (C1 to C7)');
      check(!/img_1717|img_2546|aerial-bridge|v2\/ra-room-(800|1600)/.test(h), 'C: ' + n + ' names neither phone snapshot, nor the old aerial, nor the tall room');
      const files = (h.match(/images\/v2\/[a-z0-9_-]+\.(?:webp|jpg)/g) || []).filter((f, i, a) => a.indexOf(f) === i);
      const gone = files.filter((f) => !fs.existsSync(path.join(ROOT, f)));
      check(gone.length === 0, 'C: every picture ' + n + ' names is on disk (' + files.length + ' files' + (gone.length ? ', missing ' + gone.join(' ') : '') + ')');
    }
    v = await open('/your-day', true); page = v.page;
    const setPics = await page.evaluate(async () => { const out = []; for (const t of document.querySelectorAll('template[data-eo-photos]')) { for (const f of t.content.querySelectorAll('figure')) { const i = f.querySelector('img'); const im = new Image(); im.src = i.getAttribute('src'); try { await im.decode(); } catch (e) {} out.push({ w: im.naturalWidth, alt: i.alt, focus: f.style.getPropertyValue('--lf-focus') }); } } return out; });
    check(setPics.length === 16 && setPics.every((p) => p.w === 800 && p.alt), 'C: all sixteen frames load, each with its alt');
    await v.ctx.close();

    // ================= D. the landing pages
    const EL = ['elopements.html', 'your-day.html', 'elope-in-dahlonega.html', 'eloping-from-atlanta.html', 'christmas-new-years-elopement.html'];
    check(EL.every((n) => !/img_1717|img_2546/.test(read(n))), 'C and D: neither phone snapshot is on any elopement page (/elopements, /your-day, the three landing pages)');
    const heroOf = (n) => { const h = read(n); const m = h.match(/<section class="lf-hero[\s\S]*?<img src="images\/v2\/([a-z0-9_-]+)-(?:800|1600)\.webp"/); const og = h.match(/og:image" content="https:\/\/loxleyforest\.com\/images\/v2\/([a-z0-9_-]+)-(?:800|1600)\.webp"/); return [m && m[1], og && og[1]]; };
    const heroes = { 'elope-in-dahlonega.html': 'pk-holler-bridge', 'eloping-from-atlanta.html': 'pk-dusk-treehouse', 'christmas-new-years-elopement.html': 'hero-bridge', 'where-to-propose-north-georgia.html': 'ra-aerial-dusk' };
    for (const n in heroes) { const [h, og] = heroOf(n); check(h === heroes[n] && og === heroes[n], 'D: ' + n + ' opens on ' + heroes[n] + ', and its share picture follows'); }
    const heroList = Object.keys(heroes).map((n) => heroOf(n)[0]).concat(['pk-dusk-bridge']);
    check(new Set(heroList).size === heroList.length, 'rule 8: no elopement page\'s hero is another\'s');
    const dah = read('elope-in-dahlonega.html'), atl = read('eloping-from-atlanta.html'), xmas = read('christmas-new-years-elopement.html'), prop = read('where-to-propose-north-georgia.html');
    check(!/eq3a0154|img_0831/.test(dah) && /pk-room-day-wide/.test(dah), 'D1, D2: Dahlonega drops the trunk and the phone shot of the bed; the room by day is in the treehouse block');
    check(!/aerial-canopy|aerial-bridge|eq3a2149/.test(atl) && /pk-holler-reveal/.test(atl) && /ra-bridge-end/.test(atl), 'D3 to D5: Atlanta drops the people on the deck, the old aerial and the tarp');
    check(/eq3a8862/.test(xmas) && /pk-fire-dressed-5/.test(xmas) && xmas.indexOf('hero-bridge') < xmas.indexOf('eq3a8862'), 'D6, D7: Christmas opens on the lit canvas, the fog is in the December block, the dressed Fire Circle in its block');
    check(!/ridge-sunset|eq3a0272|aerial-creek|img_2726/.test(prop) && /ra-bridge-dusk/.test(prop), 'D8 to D10: Where to propose shows no Loxley picture under another place\'s name');
    check(!/Which treehouse|Coming Soon/.test(prop) && /name="treehouse" value=""/.test(prop) && /href="\/elopements"><span>/.test(prop), 'D14: the stay form asks no "Which treehouse?", and "Read on" offers the elopements page');
    const all = fs.readdirSync(ROOT).filter((n) => n.endsWith('.html'));
    check(all.every((n) => !/The Elevation/.test(read(n))), 'D15 (shown in a preview; a real build waits on his hash): no built page names The Elevation');
    v = await open('/elope-in-dahlonega', true); page = v.page;
    const dd = await page.evaluate(() => { const blocks = document.querySelectorAll('.ps-block'); const top = (e) => Math.round(e.getBoundingClientRect().top + window.scrollY); const form = document.querySelector('#inquiry'), facts = document.querySelector('[aria-labelledby="ps-facts-h"]'); return { first: blocks[0].querySelector('img') ? blocks[0].querySelector('img').getAttribute('src') : '', aisle: top(blocks[0]), form: top(form), factsAfter: !!(form.compareDocumentPosition(facts) & Node.DOCUMENT_POSITION_FOLLOWING), fields: document.querySelectorAll('#inquiry form [name]:not([type=hidden])').length }; });
    check(/eq3a0160/.test(dd.first) && dd.aisle < 844 * 2, 'D11: the aisle block is screen 2 on a phone (it begins at ' + dd.aisle + ' px)');
    check(dd.factsAfter, 'D12: the facts and their sources come after the form (the form begins at ' + dd.form + ' px, ' + (dd.form / 844).toFixed(1) + ' screens)');
    await shots(page, 'dahlonega-phone', 2);
    await v.ctx.close();
    for (const slug of ['elope-in-dahlonega', 'eloping-from-atlanta', 'christmas-new-years-elopement']) {
      const w = await open('/' + slug, true);
      await go(w.page, 2400); await go(w.page, 2200);
      const f = await w.page.evaluate(() => { const f = document.querySelector('.book-fab'); return { href: f.getAttribute('href'), text: f.textContent.trim(), hidden: f.classList.contains('is-hidden') }; });
      await w.page.tap('.book-fab'); await w.page.waitForTimeout(1700);
      const landed = await w.page.evaluate(() => { const r = document.querySelector('#inquiry').getBoundingClientRect(); return r.top < window.innerHeight * 0.6 && r.bottom > 0 && !/\/book/.test(location.pathname); });
      check(f.href === '#inquiry' && f.text === 'Inquire about your date' && !f.hidden && landed, 'D13: on /' + slug + ' the fixed button lands on the form, not /book');
      if (slug !== 'elope-in-dahlonega') await shots(w.page, slug.split('-')[0] === 'eloping' ? 'atlanta-phone' : 'christmas-phone', 1);   // after the tap: shots() hides the button
      await w.ctx.close();
    }
    v = await open('/where-to-propose-north-georgia', true); page = v.page;
    check(await page.evaluate(() => document.querySelector('.book-fab').getAttribute('href')) === '/book', 'D13: a stay page keeps its Book button');
    await shots(page, 'propose-phone', 1);
    const seenFields = await page.evaluate(() => Array.prototype.filter.call(document.querySelectorAll('#inquiry form input, #inquiry form select, #inquiry form textarea'), (e) => e.type !== 'hidden' && e.name !== 'bot-field' && e.getClientRects().length).length);
    check(seenFields === 8, 'D14: eight fields a guest sees (' + seenFields + ')');
    await v.ctx.close();

    // ================= E. home
    const home = read('index.html');
    check(!/img_0831|img_0828|eq3a0943|eq3a0160|img_2546/.test(home), 'E1, E2, E3, E5, E6: the home page names none of the five old pictures (two phone shots of the bed, the third lit bridge, the soft fall bridge, Treehouse one under "Treehouse two")');
    const at = (t) => home.indexOf(t);
    check(at('lf-reviews"') < at('<!-- ========== ELOPEMENTS') && at('<!-- ========== ELOPEMENTS') < at('<!-- ========== WHAT\'S INCLUDED') && (at('<!-- ========== GIVE A STAY') === -1 || at('<!-- ========== ELOPEMENTS') < at('<!-- ========== GIVE A STAY')), 'E4: the Elopements section comes straight after the reviews, before Give a Stay');
    check((home.match(/class="lf-rv__card"/g) || []).length === 12 && /aria-label="1 of 12"><blockquote class="lf-rv__quote"><p>[^<]*10th anniversary/.test(home) && /data-rv-at>1<\/b> \/ 12/.test(home), 'E7: twelve reviews on the home page, the tenth anniversary first, the counter "1 / 12"');
    check(!/Livy\\?'s treats|breakfast experience cooked by Livy/.test(home.slice(at('lf-reviews"'), at('<!-- ========== ELOPEMENTS'))), 'E7: cards 1 and 3 are off the home page');
    check(all.every((n) => !/giveaway-popup\.js|lf-gw-words/.test(read(n))), 'E9: the closed giveaway\'s block and script are on no page');
    check(/<a href="\/gift">Give a Stay<\/a><\/nav>/.test(home) && /<a href="\/gift">Give a Stay<\/a><\/nav>/.test(read('elopements.html')) && !/The Golden Arrow<\/a><\/nav>/.test(home), 'E9: the footer and the menu say the same name for /gift');
    v = await open('/index', true); page = v.page;
    await walk(page);
    const hp = await pics(page, '.lf-pr-e1, .lf-pr-e3, .lf-pr-e5, .lf-pr-e6');
    check(hp.length === 4 && hp.every((p) => p.w > 0 && p.alt) && hp.map((p) => p.pos).join(' | ') === '50% 50% | 62% 50% | 50% 55% | 50% 45%', 'E: the four held pictures load, each at its focus point (' + hp.map((p) => p.src.replace('v2/', '').replace('-800.webp', '')).join(', ') + ')');
    const elTop = await page.evaluate(() => { const e = Array.prototype.filter.call(document.querySelectorAll('.lf-eyebrow'), (x) => x.textContent.trim() === 'Elopements')[0]; return e ? Math.round(e.getBoundingClientRect().top + window.scrollY) : -1; });
    check(elTop > 0 && elTop < 844 * 6.5, 'E4: on a phone the "Elopements" eyebrow is at screen ' + (elTop / 844).toFixed(1));
    check(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth) && v.st.missing.length === 0, 'E: nothing runs off the side of a phone, no file missing');
    if (SHOTS) { await page.addStyleTag({ content: '.lf-rise{opacity:1!important;transform:none!important}.book-fab,.lf-talk{display:none!important}' }); for (const n of [6, 7]) { await go(page, (n - 1) * 844); await page.waitForTimeout(250); await page.screenshot({ path: path.join(SHOTS, 'home-phone-0' + n + '.png') }); } }
    await v.ctx.close();

    // ================= F. the stay pages and /experiences (first part)
    const th = read('treehouses.html'), bk = read('book.html'), ex = read('experiences.html'), rom = read('romantic-getaways-near-atlanta.html');
    check(!/href="\/book"/.test(th) && (th.match(/href="#book"/g) || []).length >= 5, 'F6: no button on /treehouses loads /book; all go to its own calendar (' + (th.match(/href="#book"/g) || []).length + ')');
    check(/pk-room-day-800\.webp/.test(th) && !/ra-room-p684x855|v2\/ra-room-(800|1600)\.webp/.test(th), 'F7: the tall room on /treehouses is the room by day');
    check(/eq3a1665/.test(th) && !/img_2546/.test(th), 'F9: "Treehouse two" on /treehouses does not show Treehouse one');
    for (const [n, h] of [['/treehouses', th], ['/book', bk]]) check((h.match(/class="lf-rv__card"/g) || []).length === 12 && /aria-label="1 of 12"><blockquote class="lf-rv__quote"><p>[^<]*10th anniversary/.test(h), 'F14: ' + n + ' carries the home page\'s twelve reviews in its order');
    check(/pk-lit-bridge/.test(ex) && /pk-fire-dressed-9/.test(ex) && /pk-pizza-holler/.test(ex) && /eq3a0943/.test(ex) && !/eq3a0946|img_1717|eq3a0222/.test(ex), 'F18 to F21: /experiences\' chapters one, three, four and five carry the routed pictures');
    check(/eq3a0337/.test(ex) && !/pk-treemail-box/.test(ex), 'F23 dropped (the Chief): the TreeMail card keeps main\'s picture, so the box shows once, on "The Letter", when atlanta-hero merges');
    const order = ['id="book"', 'lf-pr-bookroom', 'A DAY IN THE CANOPY', 'lf-reviews"', 'id="inquiry"'].map((t) => bk.indexOf(t));
    check(order.every((x, i) => x > 0 && (i === 0 || x > order[i - 1])) && /pk-room-day-wide/.test(bk), 'F3, F4: /book runs the calendar, the room, "A day in the canopy", the reviews, then the request form last');
    const st = read('our-story.html'), rvp = read('reviews.html');
    check(/ra-bridge-dusk-800\.webp/.test(st) && !/img_2726/.test(st), 'F15: /our-story shows the dusk bridge where it had a phone shot');
    check(/pk-holler-tall/.test(st) && /pk-dusk-treehouse-wide/.test(st) && !/eq3a2062|aerial-sunset/.test(st) && /pk-dusk-treehouse-wide-800\.webp"[^>]*alt=""/.test(st), 'F16, F17: /our-story carries the holler picture in the pair and the dusk treehouse behind its last call, that one with an empty alt (decoration)');
    const gf = read('gift.html');
    check(/<figure class="lf-pr-gift">/.test(gf) && gf.indexOf('lf-pr-gift') < gf.indexOf('id="give"') && /pk-dawn-table-tall-800\.webp/.test(gf) && !/\$\d/.test((gf.match(/<figure class="lf-pr-gift">[\s\S]*?<\/figure>/) || [''])[0]), 'F1: /gift shows the Dawn Table inside its hero, above the panel, no caption and no price on it');
    check(/pk-dawn-table-deck/.test(ex) && !/img_2546/.test(ex), 'F22: "Beyond the stay" on /experiences shows the Dawn Table, not the deck with the propane tank');
    const withRoom = ['index.html', 'treehouses.html', 'romantic-getaways-near-atlanta.html'].filter((n) => /pk-room-wide-(800|1600)\.webp/.test(read(n)));
    check(withRoom.length === 3 && all.every((n) => !/<img[^>]*v2\/ra-room-wide-(800|1600)\.webp/.test(read(n))), 'the wide room with its cord cloned out shows on the home page (E1), the treehouse page (F8) and the romantic page (F11); the uncleaned file is in no picture tag');
    check(!/lf-gr__by">\u2014 /.test(rvp) && /lf-gr__by">[A-Z]/.test(rvp), 'F24, the dash: no long dash before a credit on /reviews');
    check(/pk-fire-dressed-9/.test(rom) && !/img_1717/.test(rom), 'F12: the romantic page\'s evening block shows the Fire Circle as it is now, with its stump seats');
    for (const n of ['treehouses', 'experiences', 'book']) { const w = await open('/' + n, true); await walk(w.page); const named = (read(n + '.html').match(/images\/[A-Za-z0-9_\/.-]+\.(?:webp|jpg|png|svg)/g) || []).filter((f, i, l) => l.indexOf(f) === i); const gone = named.filter((f) => !fs.existsSync(path.join(ROOT, f))); check(gone.length === 0 && w.st.missing.length === 0 && await w.page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth), 'F: every picture /' + n + ' names is on disk (' + named.length + '), none asked for and missing, nothing off the side of a phone' + (gone.length ? ': ' + gone.join(' ') : '')); if (n === 'treehouses') { await w.page.evaluate(() => { const a = document.querySelector('main .lf-hero a.lf-btn'); a.click(); }); await w.page.waitForTimeout(1500); check(await w.page.evaluate(() => location.pathname === '/treehouses' && document.querySelector('#book').getBoundingClientRect().top < window.innerHeight), 'F6: the hero\'s button lands on the calendar on the same page'); } await w.ctx.close(); }

    // ================= F13 and F24: the romantic page's quote, and /reviews opening on the carousel's whole reviews
    check(/ps-quote"><blockquote><p>“My husband and I enjoyed a much-needed kid-free weekend/.test(rom) && /bridge lights glowing through the rain at night/.test(rom), 'F13: the romantic page\'s quote is the rain and the bridge lights, word for word as /book shows it');
    const rvCards = (rvp.match(/<li><figure class="lf-gr__card">[\s\S]*?<\/figure><\/li>/g) || []);
    check(rvCards.length === 96 + 13 && /honeymoon/.test(rvCards[0]) && !/ \.\.\. /.test(rvCards.slice(0, 13).join('')), 'F24: /reviews opens on thirteen of the carousel\'s fourteen as whole reviews (no excerpt marks), the honeymoon stay first; ' + rvCards.length + ' in all');
    check(!/AB&amp;B|AB&B/.test(rvp), 'F24: the one carousel review whose whole text names a platform stays off /reviews');

    // ================= The Fire Circle as it is now (the Chief, 2026-12-17)
    check(all.concat(['css/v2-pages.css']).every((n) => !/pk-fire-circle-(chairs|afternoon)/.test(read(n))) && !fs.existsSync(path.join(ROOT, 'images/v2/pk-fire-circle-chairs-800.webp')) && !fs.existsSync(path.join(ROOT, 'images/v2/pk-fire-circle-afternoon-800.webp')), 'the two chairs at a fire are on no page and their files are off the branch');
    check(['elopements.html', 'your-day.html', 'christmas-new-years-elopement.html', 'experiences.html', 'romantic-getaways-near-atlanta.html', 'gallery.html'].every((n) => /pk-fire-dressed-\d-800\.webp/.test(read(n))) && all.every((n) => !/v2\/img_1717/.test(read(n)) || !/pk-fire-dressed/.test(read(n))), 'every Fire Circle slot carries one of his dressed frames (the card, the picker, Christmas, chapter five, the romantic page, the gallery)');

    // ================= H. the gallery
    const gal = read('gallery.html');
    const leaving = ['img_0823', 'img_0828', 'img_0831', 'img_0838_3', 'img_1717', 'img_2546', 'img_2752', 'eq3a0222', 'eq3a0946', 'eq3a2008', 'eq3a0154', 'img_2726', 'eq3a2062', 'aerial-sunset', 'aerial-canopy', 'aerial-creek'];
    const galBody = gal.slice(gal.indexOf('gl-rooms'), gal.indexOf('</main>'));
    const still = leaving.filter((n) => new RegExp('v2/' + n + '-(800|1600)').test(galBody.slice(0, galBody.lastIndexOf('class="lf-bg"') === -1 ? galBody.length : galBody.lastIndexOf('class="lf-bg"'))));
    check(still.length === 0, 'H: the leaving pictures and the two held ones are in no room (' + (still.join(', ') || 'none') + ')');
    const roomOrder = (gal.match(/<section class="gl-room gl-room--pr" id="([a-z]+)"/g) || []).map((m) => m.match(/id="([a-z]+)"/)[1]).join(',');
    check(roomOrder === 'treehouse,bridges,inside,fire,built,forest,above', 'H: the rooms in the route\'s order, under today\'s names (' + roomOrder + ')');
    const leads = (gal.match(/<figure class="gl-lead lf-rise"[^>]*><a href="images\/v2\/([a-z0-9_-]+)-(?:800|1600)\.webp"/g) || []).map((m) => m.match(/v2\/([a-z0-9_-]+)-(?:800|1600)/)[1]).join(',');
    check(leads === 'ra-aerial-dusk,ra-bridge-dusk,pk-room-wide,ra-deck,eq3a2149,eq3a0107,pk-peaks-from-above', 'H: each room opens on its routed picture (' + leads + ')');
    v = await open('/gallery', true); page = v.page;
    await walk(page);
    const tiles = await page.evaluate(() => Array.prototype.map.call(document.querySelectorAll('.gl-room--pr .gl-tile img'), (i) => { const r = i.getBoundingClientRect(); return { sq: Math.abs(r.width - r.height) < 2 || Math.abs(r.width - 2 * r.height) < 3, w: i.naturalWidth, alt: i.alt }; }));
    check(tiles.length >= 20 && tiles.every((t) => t.sq && t.w > 0 && t.alt), 'H: ' + tiles.length + ' tiles, every one square (or a wide last one), loaded, with its alt');
    const holes = await page.evaluate(() => Array.prototype.map.call(document.querySelectorAll('.gl-room--pr .gl-grid'), (g) => { const t = g.querySelectorAll('.gl-tile'); const last = t[t.length - 1].getBoundingClientRect(), gr = g.getBoundingClientRect(); return Math.abs(last.right - gr.right) < 3; }));
    check(holes.every(Boolean), 'H: no room ends with a hole in its grid on a phone');
    check(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth) && v.st.missing.length === 0, 'H: nothing off the side of a phone, no file missing');
    await v.ctx.close();

    check(errors.length === 0, 'no script error (' + errors.join(' | ') + ')');
  } catch (e) { bad++; console.log('  FAIL the check itself: ' + (e && e.stack || e)); }
  await browser.close(); srv.close();
  console.log('check_presentation ON: ' + ok + ' passed, ' + bad + ' failed');
  process.exit(bad ? 1 : 0);
});
