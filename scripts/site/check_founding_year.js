#!/usr/bin/env node
/* Checks the Founding Year page (/founding-year, scripts/site/pages/founding_year.py), built dark, in a real
   browser on a local copy of the site, against a booking engine answered here.

   Run from the repo:  node scripts/site/check_founding_year.js        (SHOTS=dir saves phone screenshots)
   Needs playwright-core (scripts/logo/node_modules has it; or set PLAYWRIGHT_CORE) and the Chromium at
   ~/.cache/ms-playwright/chromium-1243 (never "playwright install").

   Nothing leaves this machine: the engine's /v1/wall is answered here, the beacon answered 204, every other
   outside request given an empty answer.

   It proves, from the file: noindex until Mick's hash names the words, not in sitemap.xml, linked from no
   page; the headline built is A and B is kept in the module; the price line is the live cards' figures;
   fourteen dates, each with its kind and its source; the [OWNER RATIFIES] and [FILM] gaps visible, counted
   and printed; "venue" nowhere; no em dash; the words hash printed. In the browser at 390 and 1280 px: the
   first screen is the bridge with the headline, the lead's "two nights" and the price; the fire thread runs
   lanterns, torches, fire in that order; with the engine's switch off (a 404) every date shows with no
   state label; with a view, "Open" and "Spoken for" by date and a spoken-for date loses its ask; each ask
   link carries its date to the elopement form; /elopements?date= fills the form's date; no script errors;
   no request to any host but the page's own and the engine. */
'use strict';
const http = require('http');
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

let chromium;
for (const p of [process.env.PLAYWRIGHT_CORE, path.join(__dirname, '..', 'logo', 'node_modules', 'playwright-core'), 'playwright-core']) {
  if (!p) continue;
  try { chromium = require(p).chromium; break; } catch (e) {}
}
if (!chromium) { console.error('playwright-core not found (set PLAYWRIGHT_CORE)'); process.exit(2); }

const ROOT = path.resolve(__dirname, '..', '..');
const EXE = process.env.CHROME || path.join(process.env.HOME, '.cache/ms-playwright/chromium-1243/chrome-linux64/chrome');
const SHOTS = process.env.SHOTS || '';
const TYPES = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.png': 'image/png', '.jpg': 'image/jpeg', '.json': 'application/json' };
const HTML = fs.readFileSync(path.join(ROOT, 'founding-year.html'), 'utf8');
const MOD = fs.readFileSync(path.join(ROOT, 'scripts', 'site', 'pages', 'founding_year.py'), 'utf8');
const ELOPE = fs.readFileSync(path.join(ROOT, 'elopements.html'), 'utf8');
const text = HTML.replace(/<script[\s\S]*?<\/script>|<style[\s\S]*?<\/style>/g, ' ').replace(/<[^>]+>/g, ' ').replace(/&amp;/g, '&').replace(/\s+/g, ' ');
const guide = text.slice(text.indexOf('The Founding Year'), text.lastIndexOf('Ask for your date') + 20);

function serve() {
  const srv = http.createServer((req, res) => {
    let p = decodeURIComponent(req.url.split(/[?#]/)[0]);
    if (p === '/') p = '/index.html';
    let f = path.join(ROOT, p);
    if (!f.startsWith(ROOT)) { res.writeHead(403); return res.end(); }
    if (!path.extname(f) && fs.existsSync(f + '.html')) f += '.html';
    fs.readFile(f, (err, data) => {
      if (err) { res.writeHead(404, { 'Content-Type': 'text/html' }); return res.end('<!doctype html><title>404</title>'); }
      res.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' });
      res.end(data);
    });
  });
  return new Promise((ok) => srv.listen(0, '127.0.0.1', () => ok(srv)));
}

let passes = 0, failures = 0;
function check(ok, what) { if (ok) { passes++; console.log('  ok   ' + what); } else { failures++; console.log('  FAIL ' + what); } }

const VIEW = { asof: '2026-12-04T20:00:00Z', dates: [
  { date: '2027-01-22', kind: 'full-moon', state: 'open', fits: ['the-vow', 'the-crossing'] },
  { date: '2027-10-15', kind: 'moonrise', state: 'spoken_for', fits: ['the-vow', 'the-crossing'] },
  { date: '2027-10-19', kind: 'first-frost', state: 'open', fits: ['the-vow', 'the-crossing'] }
] };

async function main() {
  console.log('the file');
  const m = HTML.match(/<meta name="robots" content="([^"]*)">/);
  check(m && /noindex/.test(m[1]), 'noindex while the words are not yet his');
  check(!/founding-year/.test(fs.readFileSync(path.join(ROOT, 'sitemap.xml'), 'utf8')), 'not in sitemap.xml');
  const linked = fs.readdirSync(ROOT).filter((f) => f.endsWith('.html') && f !== 'founding-year.html' && /\/founding-year/.test(fs.readFileSync(path.join(ROOT, f), 'utf8')));
  check(linked.length === 0, 'linked from no page' + (linked.length ? ' (' + linked.join(', ') + ')' : ''));
  check(/<h1 class="lf-h1">Your aisle is a hundred feet of rope bridge<\/h1>/.test(HTML) && /'headline_b': 'Cross the bridge\. Then light the fire\.'/.test(MOD) && /^HEADLINE = 'A'/m.test(MOD), 'headline A built, B kept selectable in the module');
  const prices = [...ELOPE.matchAll(/<h3 class="lf-h3 lf-pkg__name">([^<]+)<\/h3>\s*<p class="lf-pkg__price">(\$[\d,]+)/g)].reduce((a, x) => (a[x[1]] = x[2], a), {});
  // The weekend price and the two day words are the card's (pages/elopements.py), so a ruling on the days moves this line with the card.
  const EPY = fs.readFileSync(path.join(ROOT, 'scripts', 'site', 'pages', 'elopements.py'), 'utf8');
  const weekend = (MOD.match(/FIRELIGHT_WEEKEND_PRICE/) && (EPY.match(/FIRELIGHT_WEEKEND_PRICE = '(\$[\d,]+)'/) || [])[1]) || '';
  const weekdays = (EPY.match(/^FIRELIGHT_WEEKDAYS = '([^']+)'/m) || [])[1] || '';
  const weekendDays = (EPY.match(/^FIRELIGHT_WEEKEND = '([^']+)'/m) || [])[1] || '';
  const rx = (s) => s.replace(/[$.]/g, '\\$&');
  check(weekend && weekdays && weekendDays && new RegExp('Firelight, one night, ' + rx(prices.Firelight) + ' ' + rx(weekdays) + ' or ' + rx(weekend) + ' on a ' + rx(weekendDays) + '\\. The Vow, two nights, ' + rx(prices['The Vow']) + '\\. Plus tax\\.').test(text),
    'the price line reads the cards: Firelight ' + prices.Firelight + ' ' + weekdays + ' and ' + weekend + ' on a ' + weekendDays + ', The Vow ' + prices['The Vow']);
  const tiles = [...HTML.matchAll(/<li class="fy-date" data-date="(\d{4}-\d{2}-\d{2})" data-kind="([^"]+)">/g)];
  check(tiles.length === 14 && new Set(tiles.map((t) => t[1])).size === 14 && tiles.every((t) => /^(full-moon|first-frost|peak-leaf)$/.test(t[2])), 'fourteen dates, each with its kind');
  check((MOD.match(/'src': /g) || []).length >= 14, 'each date carries its source in the module');
  const gaps = (text.match(/\[(?:OWNER RATIFIES|FILM)[^\]]*\]/g) || []);
  console.log('  gaps marked on the page: ' + gaps.length + ' (' + gaps.map((g) => g.slice(0, 28) + '...').join('; ') + ')');
  // Mick's five answers of 2026-12-04 night (by the Chief) closed the four gaps: none is marked, and each answer stands.
  check(gaps.length === 0, 'no gap is marked: the year\'s span, the night held, the film and peak leaf are answered');
  check(text.includes('The Founding Year · Through 2027'), 'the eyebrow reads "The Founding Year · Through 2027"');
  check(text.includes('Most years, the last week of October is when the color here is at its best.'), 'the peak-leaf tile carries Mick\'s line');
  check(text.includes('Each year for five years, about five months before your anniversary, we write to you.') && text.includes('Christmas, December 23 to 26, is the one exception.'),
    'the night held is version W, the couple\'s window');
  check(/<figure class="fy-film__slot"><figcaption/.test(HTML), 'the film slot shows only its caption');
  check(!/\bvenue\b/i.test(text), '"venue" nowhere');
  check(!/[–—]/.test(text), 'no em dash');
  // The torches at the Fire Circle (Mick's ruling, chief log 2026-12-04; the Chief's re-cut of 2026-12-09), and the fire
  // photo's caption is the thread's third line.
  check(/Lanterns at the bridge\. Iron torches at the Fire Circle\. And there, a fire the two of you light together\./.test(text), 'the fire thread in order: lanterns at the bridge, torches at the Fire Circle, fire');
  check(/<figcaption class="fy-cap">And there, a fire the two of you light together\.<\/figcaption>/.test(HTML) && !/at the gate/.test(text), 'the fire photo\'s caption is the third line; no gate anywhere');
  // The sky section (the Chief, 2026-12-09): the old lead that repeated "Each one goes to one couple" is gone; the
  // wall's two lines open the section once, in the lead's type.
  check((text.match(/Each one goes to one couple/g) || []).length === 1 && !/A few nights in 2027 bring something of their own/.test(text), '"Each one goes to one couple" once on the page, the repeated lead cut');
  check(/<h2 class="lf-h2 lf-rise" id="fy-sky-h">2027, by the sky<\/h2>\s*<p class="lf-lead lf-rise">Nights in 2027 when the sky or the forest does something on its own\. Each one goes to one couple, and any other night is yours to ask about\.<\/p>/.test(HTML), 'the wall\'s two lines open the sky section as its lead');
  // Six full moons whose moment falls in the daytime say "The moon is full tonight." (Oct 15 keeps its moonrise as its
  // own sentence); the six evening and night times stand.
  const facts = Object.fromEntries([...HTML.matchAll(/<li class="fy-date" data-date="(\d{4}-\d{2}-\d{2})"[^>]*>[\s\S]*?<p class="fy-date__fact">([^<]*)<\/p>/g)].map((x) => [x[1], x[2]]));
  check(['2027-01-22', '2027-03-22', '2027-05-20', '2027-07-18', '2027-12-13'].every((d) => facts[d] === 'The moon is full tonight.'), 'Jan 22, Mar 22, May 20, Jul 18 and Dec 13 read "The moon is full tonight."');
  check(facts['2027-10-15'] === 'The moon is full tonight. It rises at 6:50 PM, twelve minutes before sunset.', 'Oct 15 reads the same, then its moonrise as its own sentence');
  check(facts['2027-02-20'] === 'Full moon, 6:23 PM' && facts['2027-04-20'] === 'Full moon, 6:27 PM' && facts['2027-06-18'] === 'Full moon, 8:44 PM' && facts['2027-08-16'] === 'Full moon, 3:29 AM the next morning' && facts['2027-09-15'] === 'Full moon, 7:03 PM' && facts['2027-11-13'] === 'Full moon, 10:26 PM', 'the six evening and night times stand as they were');
  check(!/Full moon, \d{1,2}:\d{2} AM(?! the next morning)/.test(guide), 'no daytime clock time left on a full moon (Aug 16\'s "3:29 AM the next morning" stands, by the Chief\'s rule)');
  const hashLine = (MOD.match(/words sha256/) || [])[0];
  check(!!hashLine, 'the build prints the words hash');
  check(/data-pin-description=/.test(HTML), 'the pictures carry pin descriptions');

  const srv = await serve();
  const base = 'http://127.0.0.1:' + srv.address().port;
  const browser = await chromium.launch({ executablePath: EXE });
  for (const width of [390, 1280]) {
    console.log('in the browser, ' + width + ' px');
    async function visitor(opts) {
      const o = Object.assign({ path: '/founding-year', wall: null }, opts || {});
      const ctx = await browser.newContext(width < 768 ? { viewport: { width, height: 844 }, isMobile: true, hasTouch: true, deviceScaleFactor: 2 } : { viewport: { width, height: 900 } });
      const outside = [], errors = [];
      await ctx.route('**/*', (route) => {
        const u = new URL(route.request().url());
        if (u.origin === base) return route.continue();
        if (u.hostname === 'book.loxleyforest.com') {
          const json = (x, s) => route.fulfill({ status: s || 200, contentType: 'application/json', headers: { 'Access-Control-Allow-Origin': '*' }, body: JSON.stringify(x) });
          if (u.pathname === '/v1/funnel') return route.fulfill({ status: 204, body: '' });
          if (u.pathname === '/v1/wall') return o.wall ? json(o.wall) : json({ error: 'not found' }, 404);
          return json({ error: 'not found' }, 404);
        }
        outside.push(u.hostname + u.pathname);
        return route.fulfill({ status: 200, contentType: /\.js|gtm|gtag/.test(u.pathname) ? 'text/javascript' : 'text/plain', body: '' });
      });
      const page = await ctx.newPage();
      page.on('pageerror', (e) => errors.push(String(e.message)));
      page.on('console', (mm) => { if (mm.type() === 'error' && !/404/.test(mm.text())) errors.push(mm.text()); });
      await page.goto(base + o.path, { waitUntil: 'load' });
      await page.waitForTimeout(700);
      return { ctx, page, outside, errors };
    }
    const read = (page) => page.evaluate(() => ({
      sw: document.documentElement.scrollWidth, w: innerWidth,
      h1: (document.querySelector('h1') || {}).textContent, firstScreen: [...document.querySelectorAll('.fy-hero p, .fy-hero h1')].map((n) => n.textContent).join(' | '),
      heroTop: (() => { const r = document.querySelector('.fy-hero').getBoundingClientRect(); return r.top <= 0 && r.bottom > 200; })(),
      states: [...document.querySelectorAll('.fy-date')].map((li) => [li.getAttribute('data-date'), li.getAttribute('data-state') || '', li.querySelector('[data-state]').textContent, !!(li.querySelector('.fy-date__ask') && li.querySelector('.fy-date__ask').offsetParent !== null)]),
      asks: [...document.querySelectorAll('.fy-date__ask')].map((a) => a.getAttribute('href')),
      order: [...document.querySelectorAll('.fy-fire .fy-thread p')].map((p) => p.textContent.slice(0, 12)).join(' > ')
    }));
    {
      const { ctx, page, outside, errors } = await visitor({ wall: null });
      const s = await read(page);
      check(s.sw <= s.w, 'no sideways scroll (' + s.sw + ' of ' + s.w + ')');
      check(s.heroTop && /Your aisle is a hundred feet of rope bridge/.test(s.h1) && /two nights/.test(s.firstScreen) && /Plus tax/.test(s.firstScreen), 'the first screen: the bridge, the headline, the two nights and the price');
      check(s.states.length === 14 && s.states.every((x) => x[1] === '' && x[2] === '' && x[3]), 'the switch off (a 404): fourteen dates, no state label on any, every ask shown');
      check(s.asks.every((h) => /^\/elopements\?src=founding-year&date=2027-\d{2}-\d{2}#inquiry$/.test(h)), 'each ask carries its date to the elopement form with src=founding-year');
      check(/Lanterns at/.test(s.order.split(' > ')[0]) && /Iron torches/.test(s.order.split(' > ')[1]) && /And there, a/.test(s.order.split(' > ')[2]), 'lanterns, torches, fire, in that order');
      check(outside.every((h) => !/book\.loxleyforest/.test(h)), 'no request left for any host but the page\'s own and the engine');
      check(errors.length === 0, 'no script errors' + (errors.length ? ' (' + errors.join('; ') + ')' : ''));
      if (SHOTS) await page.screenshot({ path: path.join(SHOTS, 'founding-year-' + width + '-top.png'), fullPage: false });
      await ctx.close();
    }
    {
      const { ctx, page } = await visitor({ wall: VIEW });
      const s = await read(page);
      const by = Object.fromEntries(s.states.map((x) => [x[0], x]));
      check(by['2027-01-22'][2] === 'Open' && by['2027-01-22'][3] && by['2027-10-15'][2] === 'Spoken for' && !by['2027-10-15'][3] && by['2027-10-19'][2] === 'Open', 'with a view: "Open" and "Spoken for" by date, and a spoken-for date loses its ask');
      check(s.states.filter((x) => x[2] === '').length === 11, 'dates the engine did not name keep no label');
      if (SHOTS) { const el = await page.$('#wall'); await el.screenshot({ path: path.join(SHOTS, 'founding-year-' + width + '-wall.png') }); }
      await ctx.close();
    }
    {
      const { ctx, page } = await visitor({ path: '/elopements?src=founding-year&date=2027-10-15#inquiry' });
      const v = await page.evaluate(() => (document.getElementById('el-date') || {}).value || '');
      check(v === '2027-10-15', '/elopements?date= fills the form\'s date (' + v + ')');
      await ctx.close();
    }
  }
  await browser.close();
  srv.close();
  console.log('check_founding_year: ' + passes + ' ok, ' + failures + ' failed');
  process.exit(failures ? 1 : 0);
}

main().catch((e) => { console.error(e); process.exit(2); });
