#!/usr/bin/env node
/* Checks the staged holiday banner (scripts/site/holiday_banner.py, js/holiday-banner.js) in a real browser, on
   local copies of the site, in both states of its switch. Branch dark/holiday-banner.

   Run from the repo:  node scripts/site/check_banner.js        (SHOTS=dir to save screenshots)
   Nothing leaves this machine: the engine is answered here with made-up days; every other outside request gets an
   empty answer.

   It proves:
   OFF, as committed: every built page is main's byte for byte, and no page loads the script or holds the box.
   ON (a preview copy, LF_PREVIEW_BANNER=1), unrun: only the two pages in PLACES change; the box ships EMPTY and
     hidden; the page holds no date, no count and no failure sentence.
   ON, run, on the home page and /elopements, at 390 and 1280 wide:
     THE ENGINE UP: the banner shows the headline, the engine's own February and March days in order (days outside
       the window, past days and repeats left out), the first six written out and "+ N" for the rest with N counted
       from that answer, and the live button to the elopement form. A different answer shows different days: none
       is typed. Fewer than seven days: no "+".
     THE ENGINE DOWN (no answer), answering 500, answering 404 (its Invitation switch off), or answering nonsense:
       nothing shows, the box stays empty and hidden, no word of the banner is on the screen, no script error.
     ZERO OPEN DATES in the window (an empty list, or only days in other months): nothing shows; never "0".
   WITH THE 2027 LADDER ON: the read is the Forge's GET /v1/ladder/dates?package=the-vow; 404, an empty list or
     an unstaged key shows nothing; the words hash does not move.
   ONE READ A VISITOR: a second page in the same visit does not ask the engine again. */
'use strict';
const http = require('http'), fs = require('fs'), path = require('path'), os = require('os');
const { spawnSync } = require('child_process');
let chromium;
for (const p of [process.env.PLAYWRIGHT_CORE, path.join(__dirname, '..', 'logo', 'node_modules', 'playwright-core'),
  path.join(os.homedir(), 'work/loxleyforest/scripts/logo/node_modules/playwright-core'), 'playwright-core']) {
  if (!p) continue;
  try { chromium = require(p).chromium; break; } catch (e) {}
}
if (!chromium) { console.error('playwright-core not found (set PLAYWRIGHT_CORE)'); process.exit(2); }
const ROOT = path.resolve(__dirname, '..', '..');
const EXE = process.env.CHROME || path.join(os.homedir(), '.cache/ms-playwright/chromium-1243/chrome-linux64/chrome');
const SHOTS = process.env.SHOTS || '';
const TYPES = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.png': 'image/png', '.jpg': 'image/jpeg', '.json': 'application/json', '.woff2': 'font/woff2' };
let passes = 0, failures = 0;
function check(ok, what) { if (ok) { passes++; console.log('  ok   ' + what); } else { failures++; console.log('  FAIL ' + what); } }
const sh = (cmd, args, opts) => spawnSync(cmd, args, Object.assign({ encoding: 'utf8' }, opts || {}));
const py = (code) => sh('python3', ['-c', 'import sys; sys.path.insert(0, "scripts/site"); import holiday_banner as H; ' + code], { cwd: ROOT, env: Object.assign({}, process.env, { LF_PREVIEW_BANNER: '' }) }).stdout.trim();

function serve(root) {
  const srv = http.createServer((req, res) => {
    let p = decodeURIComponent(req.url.split(/[?#]/)[0]); if (p === '/') p = '/index.html';
    let f = path.join(root, p); if (!path.extname(f) && fs.existsSync(f + '.html')) f += '.html';
    fs.readFile(f, (err, data) => { if (err) { res.writeHead(404); return res.end(); } res.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); res.end(data); });
  });
  return new Promise((ok) => srv.listen(0, '127.0.0.1', () => ok(srv)));
}

// Made-up answers in the engine's own shape (gatehouse/your_day.py): {package, from, to, dates: [{check_in, check_out}]}.
const D = (list) => ({ package: 'the-vow', from: list[0] || '', to: list[list.length - 1] || '', dates: list.map((d) => ({ check_in: d, check_out: d })) });
const MANY = ['2027-01-29', '2027-02-05', '2027-02-06', '2027-02-12', '2027-02-12', '2027-02-19', '2027-03-05', '2027-03-06', '2027-03-12', '2027-03-26', '2027-04-02', '2026-02-06'];
const MANY_LABELS = ['Fri, Feb 5', 'Sat, Feb 6', 'Fri, Feb 12', 'Fri, Feb 19', 'Fri, Mar 5', 'Sat, Mar 6'];   // eight in the window; six shown, "+ 2"
const FEW = ['2027-03-19', '2027-02-27', '2027-05-01'];
const FEW_LABELS = ['Sat, Feb 27', 'Fri, Mar 19'];
const WORDS = JSON.parse(py('import json; print(json.dumps(H.WORDS))'));

async function main() {
  // AFTER ITS GO this check has nothing true to say: it proves the branch BEFORE (off, no page carries the banner; on,
  // in a private preview copy, what it shows). Once Mick's hash is set the banner is on in the committed tree. Then it
  // says so and stops; scripts/site/check_go.py (it comes with the ladder's branch) is the proof for that tree.
  const ap = spawnSync('python3', ['-c', 'import sys; sys.path.insert(0, "scripts/site"); import holiday_banner as H; print(str(H.approved()) + " " + H.sha256())'], { cwd: ROOT, encoding: 'utf8' }).stdout.trim().split(' ');
  if (ap[0] === 'True') { console.log('check_banner: APPROVED on this tree at ' + ap[1] + '. This check proves the banner before its go; it is on now. Run: python3 scripts/site/check_go.py'); process.exit(0); }
  console.log('OFF, as committed');
  check(py('print(H.APPROVED_SHA256 is None and not H.on())') === 'True', 'the switch is off: no approved hash, no preview flag');
  const b = sh('python3', ['scripts/site/build_v2.py'], { cwd: ROOT, env: Object.assign({}, process.env, { LF_PREVIEW_BANNER: '' }) });
  check(b.status === 0, 'the build runs');
  let d = sh('git', ['status', '--porcelain', '--', '*.html', 'css', 'sitemap.xml', 'llms.txt', 'private'], { cwd: ROOT }).stdout.trim();
  check(d === '', 'a rebuild leaves every built file as committed' + (d ? ': ' + d : ''));
  // This branch holds the ladder's branch (merged 2026-12-22 so the morning's merge needs no hand). Until the ladder is
  // on main, "main's byte for byte" is asked against the ladder branch, which check_ladder.py proves is main's pages.
  const LREF = 'origin/dark/ladder-2027-pages';
  const BASE = sh('git', ['merge-base', '--is-ancestor', LREF, 'HEAD'], { cwd: ROOT }).status === 0 && sh('git', ['merge-base', '--is-ancestor', LREF, 'main'], { cwd: ROOT }).status !== 0 ? LREF : 'main';
  d = sh('git', ['diff', '--stat', BASE, '--', '*.html', 'css', 'sitemap.xml', 'llms.txt', 'robots.txt', 'netlify.toml', 'images', 'private'], { cwd: ROOT }).stdout.trim();
  check(d === '', 'every page, stylesheet and picture is main\'s byte for byte' + (d ? ': ' + d : ''));
  d = sh('git', ['diff', '--name-status', BASE, '--', 'js'], { cwd: ROOT }).stdout.trim();
  check(d === 'A\tjs/holiday-banner.js', 'the only script change is one new file, js/holiday-banner.js');
  const loads = fs.readdirSync(ROOT).filter((f) => f.endsWith('.html') && /holiday-banner|lf-hb/.test(fs.readFileSync(path.join(ROOT, f), 'utf8')));
  check(loads.length === 0, 'no page loads it or holds its box');
  const HASH = py('print(H.sha256())');
  const pageFile = path.join(ROOT, 'docs', 'briefs', '2026-12-21-holiday-banner-hash-page.md');
  check(fs.existsSync(pageFile) && fs.readFileSync(pageFile, 'utf8').trim() === py('sys.stdout.write(H.hash_page())'), 'the hash page on disk is the one the words make (hash ' + HASH.slice(0, 12) + '...)');
  const js = fs.readFileSync(path.join(ROOT, 'js', 'holiday-banner.js'), 'utf8').replace(/\/\*[\s\S]*?\*\//g, '').replace(/^\s*\/\/.*$/gm, '');
  check(!/isn't|unavailable|try again|sorry|went wrong|no (open )?dates|\b\d+ (open )?dates/i.test(js) && !/['"][^'"]*\b(?:February|March|open)\b[^'"]*['"]/.test(js),
    'the script holds no failure sentence, no count and no word of its own: every word it shows comes from the page\'s three');

  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'lf-banner-'));
  const copy = path.join(tmp, 'site');
  const pc = sh('sh', [path.join(__dirname, 'preview_copy.sh'), copy, 'LF_PREVIEW_BANNER=1']);
  check(pc.status === 0, 'the preview copy builds (LF_PREVIEW_BANNER=1)' + (pc.status ? ': ' + (pc.stdout + pc.stderr).slice(-300) : ''));
  if (pc.status !== 0) { console.log('\n' + passes + ' passed, ' + failures + ' failed'); process.exit(1); }

  console.log('ON, unrun: the pages as built');
  const changed = fs.readdirSync(copy).filter((f) => f.endsWith('.html') && fs.existsSync(path.join(ROOT, f)) && fs.readFileSync(path.join(copy, f), 'utf8') !== fs.readFileSync(path.join(ROOT, f), 'utf8')).sort();
  check(changed.join(',') === 'elopements.html,index.html', 'the switch changes the home page and /elopements, and no other page (' + changed.join(', ') + ')');
  check(fs.readFileSync(path.join(copy, 'build.log'), 'utf8').indexOf('words sha256 ' + HASH + ' (ON, preview') >= 0, 'the build prints the one hash, ' + HASH);
  for (const f of changed) {
    const h = fs.readFileSync(path.join(copy, f), 'utf8'), was = fs.readFileSync(path.join(ROOT, f), 'utf8');
    check(/<aside class="lf-hb" id="lf-hb" hidden><\/aside>/.test(h), f + ': the box ships empty and hidden');
    const heroEnd = h.indexOf('</section>'), boxAt = h.indexOf('id="lf-hb"');
    check(/lf-hero/.test(h.slice(0, heroEnd)) && boxAt > heroEnd && h.slice(heroEnd, boxAt).indexOf('<section') < 0, f + ': it sits directly under the hero');
    const added = h.replace(/<script type="application\/json" id="lf-hb-words">[\s\S]*?<\/script>/, '').replace(/<style>\.lf-hb[\s\S]*?<\/style>/, '').replace(/<!-- =+ The holiday banner[\s\S]*?-->/, '');
    const text = (x) => x.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ');
    check(text(added).replace(/\s/g, '') === text(was).replace(/\s/g, ''), f + ': outside its three words (in a data block for the script), the page holds not one word more than main\'s: no date, no count, no failure sentence');
  }

  const on = await serve(copy);
  const base = 'http://127.0.0.1:' + on.address().port;
  const browser = await chromium.launch({ executablePath: EXE });
  const errors = [];
  // engine: {dates: [...]} | 'down' | 500 | 404 | 'nonsense'
  async function open(url, engine, desk) {
    const ctx = await browser.newContext(desk ? { viewport: { width: 1280, height: 900 } } : { viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
    const rec = { reads: [], paths: [] };
    await ctx.route('**/*', async (route) => {
      const u = new URL(route.request().url());
      if (u.origin === base) return route.continue();
      if (/fonts\.(googleapis|gstatic)\.com$/.test(u.hostname)) return route.continue();
      if (u.hostname === 'book.loxleyforest.com' && (u.pathname === '/v1/your-day/dates' || u.pathname === '/v1/ladder/dates')) {
        rec.reads.push(u.searchParams.get('package')); rec.paths.push(u.pathname);
        const cors = { 'Access-Control-Allow-Origin': '*' };
        // {staged, live}: a different answer for each of the two reads (the staged ladder's, and today's).
        if (engine && typeof engine === 'object' && 'staged' in engine) {
          const a = u.pathname === '/v1/ladder/dates' ? engine.staged : engine.live;
          if (typeof a === 'number') return route.fulfill({ status: a, contentType: 'application/json', headers: cors, body: '{"error":"not found"}' });
          return route.fulfill({ status: 200, contentType: 'application/json', headers: cors, body: JSON.stringify(a) });
        }
        if (engine === 'down') return route.abort('connectionrefused');
        if (engine === 500 || engine === 404) return route.fulfill({ status: engine, contentType: 'application/json', headers: cors, body: '{"error":"not found"}' });
        if (engine === 'nonsense') return route.fulfill({ status: 200, contentType: 'text/html', headers: cors, body: '<html>hello</html>' });
        return route.fulfill({ status: 200, contentType: 'application/json', headers: cors, body: JSON.stringify(engine) });
      }
      if (u.hostname === 'book.loxleyforest.com') return route.fulfill({ status: 404, headers: { 'Access-Control-Allow-Origin': '*' }, body: '{}' });
      return route.fulfill({ status: 200, contentType: /\.js|gtm|gtag/.test(u.pathname) ? 'text/javascript' : 'text/plain', body: '' });
    });
    const page = await ctx.newPage();
    page.on('pageerror', (e) => errors.push(url + ': ' + e));
    await page.goto(base + url, { waitUntil: 'load' });
    await page.waitForTimeout(1500);
    return { ctx, page, rec };
  }
  const look = (page) => page.evaluate(() => {
    const b = document.getElementById('lf-hb'), r = b.getBoundingClientRect();
    return { hidden: b.hidden, shown: getComputedStyle(b).display !== 'none' && r.height > 0, html: b.innerHTML, text: b.innerText,
      h: (b.querySelector('.lf-hb__h') || {}).textContent, label: (b.querySelector('.lf-hb__label') || {}).textContent,
      days: Array.prototype.map.call(b.querySelectorAll('.lf-hb__dates li'), (li) => li.textContent),
      go: b.querySelector('a') ? [b.querySelector('a').textContent, b.querySelector('a').getAttribute('href')] : null,
      sideways: document.scrollingElement.scrollWidth > window.innerWidth, wide: r.width, screenText: document.body.innerText };
  });

  for (const [url, href] of [['/', '/elopements#inquiry'], ['/elopements', '#inquiry']]) {
    for (const desk of [false, true]) {
      const at = url + ' at ' + (desk ? 1280 : 390);
      console.log('ON, run: ' + at);
      {
        const { ctx, page, rec } = await open(url, D(MANY), desk);
        const s = await look(page);
        check(!s.hidden && s.shown && s.h === WORDS.headline && s.label === WORDS.dates_label, 'the engine up: the banner shows, "' + WORDS.headline + '"');
        check(s.days.join('|') === MANY_LABELS.concat(['+ 2']).join('|'), 'the engine\'s own February and March days, in order, six written out and "+ 2" counted from its answer; January, April, a past day and a repeat left out (' + s.days.join(', ') + ')');
        check(s.go && s.go[0] === WORDS.button && s.go[1] === href, 'the live button, "' + WORDS.button + '", to the elopement form (' + (s.go || [])[1] + ')');
        // The one read is the read the built page names: today's, or, on a tree where the 2027 ladder is already on, the ladder's.
        const named = JSON.parse(/<script type="application\/json" id="lf-hb-words">([\s\S]*?)<\/script>/.exec(fs.readFileSync(path.join(copy, 'index.html'), 'utf8'))[1]).path;
        check(!s.sideways && rec.reads.join() === 'the-vow' && rec.paths.join() === named && (named === '/v1/your-day/dates' || named === '/v1/ladder/dates'), 'nothing runs off the side of the screen; one read of the engine, GET ' + named + ' for the-vow');
        if (SHOTS) { fs.mkdirSync(SHOTS, { recursive: true }); await page.evaluate(() => { document.getElementById('lf-hb').scrollIntoView({ block: 'center' }); document.querySelectorAll('.lf-rise').forEach((n) => { n.style.opacity = 1; n.style.transform = 'none'; }); }); await page.waitForTimeout(500); await page.screenshot({ path: path.join(SHOTS, 'banner' + (url === '/' ? '-home' : '-elopements') + (desk ? '-desk' : '-phone') + '.png') }); }
        await ctx.close();
      }
      {
        const { ctx, page } = await open(url, D(FEW), desk);
        const s = await look(page);
        check(s.days.join('|') === FEW_LABELS.join('|'), 'another answer, other days: none is typed; two days, sorted, and no "+" (' + s.days.join(', ') + ')');
        await ctx.close();
      }
      for (const [engine, what] of [['down', 'the engine down (no answer)'], [500, 'the engine answering 500'], [404, 'the engine answering 404 (its Invitation switch off)'], ['nonsense', 'the engine answering nonsense'],
        [D([]), 'ZERO open dates (an empty list)'], [D(['2027-01-15', '2027-04-09', '2027-06-11']), 'ZERO in the window (open days only in other months)']]) {
        const { ctx, page } = await open(url, engine, desk);
        const s = await look(page);
        check(s.hidden && !s.shown && s.html === '' && s.screenText.indexOf(WORDS.headline) < 0 && s.screenText.indexOf(WORDS.dates_label) < 0 && !/\b0 (open )?dates/i.test(s.screenText),
          what + ': nothing shows; the box is empty and hidden, and no word of the banner is on the screen');
        await ctx.close();
      }
    }
  }

  console.log('ONE READ A VISITOR');
  {
    const { ctx, page, rec } = await open('/', D(MANY), false);
    await page.goto(base + '/elopements', { waitUntil: 'load' }); await page.waitForTimeout(1200);
    const s = await look(page);
    check(rec.reads.length === 1 && s.days.length === 7, 'the home page, then /elopements in the same visit: the banner shows on both and the engine is asked once (' + rec.reads.length + ')');
    await ctx.close();
  }
  // ---- with the 2027 ladder on (a stand-in for scripts/site/ladder2027.py set into a second copy, as the two branches
  // will meet): the banner reads the Forge's staged read for The Vow, and shows nothing while that read is 404.
  console.log('WITH THE 2027 LADDER ON (a stand-in for its switch)');
  {
    // Where the real ladder module is already in the tree (after the ladder's merge) it is left alone and switched on
    // by its own preview flag; where it is not (this branch alone), a stand-in for its switch is set into the copy.
    const realLadder = fs.existsSync(path.join(copy, 'scripts', 'site', 'ladder2027.py'));
    if (!realLadder) fs.writeFileSync(path.join(copy, 'scripts', 'site', 'ladder2027.py'), 'def on():\n    return True\n');
    const LADDER_ON = realLadder ? { LF_PREVIEW_LADDER: '1' } : {};
    console.log('  (' + (realLadder ? 'the real ladder module, switched on by its preview flag' : 'a stand-in for the ladder\'s switch') + ')');
    const rb = sh('python3', ['scripts/site/build_v2.py'], { cwd: copy, env: Object.assign({}, process.env, { LF_PREVIEW_BANNER: '1' }, LADDER_ON) });
    const h = fs.readFileSync(path.join(copy, 'index.html'), 'utf8');
    check(rb.status === 0 && /"package": "the-vow"/.test(h) && /"path": "\/v1\/ladder\/dates"/.test(h), 'the page names the staged read: /v1/ladder/dates for the-vow');
    check(sh('python3', ['-c', 'import sys; sys.path.insert(0, "scripts/site"); import holiday_banner as H; print(H.sha256())'], { cwd: copy }).stdout.trim() === HASH, 'and the words hash does not move with the read');
    let r = await open('/', D(MANY), false), s = await look(r.page);
    check(r.rec.paths.join() === '/v1/ladder/dates' && r.rec.reads.join() === 'the-vow' && s.days.join('|') === MANY_LABELS.concat(['+ 2']).join('|'), 'the engine\'s ladder on: one read, GET /v1/ladder/dates?package=the-vow, and its February and March days shown');
    await r.ctx.close();
    // A WEBSITE-FIRST GO (the Chief, 2026-12-22): the ladder is on the site and the engine's own ladder switch is still
    // off, so the staged read answers 404. Then the banner reads today's open days, dates only.
    check(/"fallback_path": "\/v1\/your-day\/dates"/.test(h) && /"fallback_package": "the-vow"/.test(h), 'the page also names today\'s read, to fall back to: /v1/your-day/dates for the-vow');
    r = await open('/', { staged: 404, live: D(MANY) }, false); s = await look(r.page);
    check(r.rec.paths.join() === '/v1/ladder/dates,/v1/your-day/dates' && r.rec.reads.join() === 'the-vow,the-vow' && s.days.join('|') === MANY_LABELS.concat(['+ 2']).join('|') && s.screenText.indexOf(WORDS.headline) >= 0,
      'THE ENGINE\'S LADDER SWITCH OFF (the staged read 404): the banner asks today\'s read once and shows ITS February and March days: ' + s.days.slice(0, 3).join(', ') + '...');
    await r.ctx.close();
    r = await open('/', { staged: D(MANY), live: 500 }, false); s = await look(r.page);
    check(r.rec.paths.join() === '/v1/ladder/dates' && s.days.length > 0, 'the staged read answering: today\'s read is never asked'); await r.ctx.close();
    r = await open('/', { staged: 500, live: D(MANY) }, false); s = await look(r.page);
    check(r.rec.paths.join() === '/v1/ladder/dates' && s.hidden && s.html === '', 'the staged read failing any other way (500): no fallback, nothing shows'); await r.ctx.close();
    r = await open('/', { staged: 404, live: 404 }, false); s = await look(r.page);
    check(s.hidden && s.html === '' && s.screenText.indexOf(WORDS.headline) < 0, 'both reads 404: nothing shows'); await r.ctx.close();
    r = await open('/', { staged: 404, live: { package: 'the-vow', dates: [] } }, false); s = await look(r.page);
    check(s.hidden && s.html === '', 'the staged read 404 and today\'s read with no February or March day: nothing shows'); await r.ctx.close();
    for (const [engine, what] of [[{ package: 'the-vow', dates: [] }, 'an empty list'], [{ package: null, available: false, reason: 'not_staged', dates: [] }, 'a key the engine does not stage']]) {
      r = await open('/', engine, false); s = await look(r.page);
      check(s.hidden && s.html === '' && s.screenText.indexOf(WORDS.headline) < 0, what + ': nothing shows');
      await r.ctx.close();
    }
  }
  // ---- WHICH DAYS ARE LISTED, his look: every open day (as built) or Fridays and Saturdays only (one value, DAYS).
  console.log('THE DISPLAY RULE: every open day, or weekends only (scripts/site/holiday_banner.py DAYS)');
  {
    const MIX = ['2027-02-01', '2027-02-02', '2027-02-05', '2027-02-06', '2027-02-10', '2027-02-12', '2027-02-13', '2027-02-19', '2027-02-20', '2027-02-26', '2027-03-01'];   // Mon, Tue, Fri, Sat, Wed, Fri, Sat, Fri, Sat, Fri, Mon
    // STAGED, his ruling of 2026-12-22: weekends only, the two kept weekends in.
    check(/"only": "fri-sat"/.test(fs.readFileSync(path.join(copy, 'index.html'), 'utf8')), 'STAGED: the page carries the weekends rule');
    let r = await open('/', { staged: 404, live: D(MIX) }, false), s = await look(r.page);
    check(s.days.join('|') === ['Fri, Feb 5', 'Sat, Feb 6', 'Fri, Feb 12', 'Sat, Feb 13', 'Fri, Feb 19', 'Sat, Feb 20', '+ 1'].join('|'), 'WEEKENDS ONLY (staged): Fridays and Saturdays, the first six, and the count counts only those ("+ 1" for Fri, Feb 26): ' + s.days.join(', '));
    check(s.days.indexOf('Fri, Feb 19') >= 0 && s.days.indexOf('Sat, Feb 20') >= 0, 'the weekend of Feb 19 to 20 is in it (he kept it in); Feb 26 is counted');
    await r.ctx.close();
    r = await open('/', { staged: 404, live: D(['2027-02-01', '2027-02-02', '2027-02-03']) }, false); s = await look(r.page);
    check(s.hidden && s.html === '', 'weekends only, and no Friday or Saturday open: nothing shows'); await r.ctx.close();
    const rb = sh('python3', ['scripts/site/build_v2.py'], { cwd: copy, env: Object.assign({}, process.env, { LF_PREVIEW_BANNER: '1', LF_PREVIEW_BANNER_DAYS: 'all' }, fs.existsSync(path.join(ROOT, 'scripts', 'site', 'ladder2027.py')) ? { LF_PREVIEW_LADDER: '1' } : {}) });
    const h = fs.readFileSync(path.join(copy, 'index.html'), 'utf8');
    check(rb.status === 0 && !/"only": "fri-sat"/.test(h), 'with DAYS "all" the page carries no rule');
    check(sh('python3', ['-c', 'import os, sys; os.environ["LF_PREVIEW_BANNER"]="1"; os.environ["LF_PREVIEW_BANNER_DAYS"]="all"; sys.path.insert(0, "scripts/site"); import holiday_banner as H; print(H.sha256() + "|" + str(H.hash_page() == open(H.HASH_PAGE, encoding="utf-8").read()))'], { cwd: copy }).stdout.trim() === HASH + '|True',
      'the other look moves NEITHER the words hash NOR the hash page: a display rule, no word');
    r = await open('/', { staged: 404, live: D(MIX) }, false); s = await look(r.page);
    check(s.days.join('|') === ['Mon, Feb 1', 'Tue, Feb 2', 'Fri, Feb 5', 'Sat, Feb 6', 'Wed, Feb 10', 'Fri, Feb 12', '+ 5'].join('|'), 'the other look ("all"): every open day in order, the first six and "+ 5"');
    await r.ctx.close();
  }
  check(errors.length === 0, 'no script error in any run' + (errors.length ? ': ' + errors[0] : ''));

  await browser.close(); on.close();
  fs.rmSync(tmp, { recursive: true, force: true });
  console.log('\n' + passes + ' passed, ' + failures + ' failed');
  process.exit(failures ? 1 : 0);
}
main().catch((e) => { console.error(e); process.exit(2); });
