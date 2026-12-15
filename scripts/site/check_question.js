#!/usr/bin/env node
/* The Question (/the-question, scripts/site/question.py), checked. Off (the committed build): no page is written, no page
   links it, the live guide line stands. On (LF_PREVIEW_QUESTION=1 python3 scripts/site/build_v2.py): in a real browser on a
   local copy at 390 px, nothing leaving this machine and the form's post caught before it goes: the page's words, noindex,
   not in the sitemap, linked only from the guide; no "venue", sunset, golden hour or dash; the two prices; a test post of
   the form carries occasion=proposal, page=/the-question and the visitor's src; the guide's line is the fixed one.
   Run: node scripts/site/check_question.js   (SHOTS=dir saves phone screenshots) */
'use strict';
const http = require('http'), fs = require('fs'), path = require('path');
let chromium;
for (const p of [process.env.PLAYWRIGHT_CORE, path.join(__dirname, '..', 'logo', 'node_modules', 'playwright-core'), 'playwright-core']) { if (!p) continue; try { chromium = require(p).chromium; break; } catch (e) {} }
if (!chromium) { console.error('playwright-core not found (set PLAYWRIGHT_CORE)'); process.exit(2); }
const ROOT = path.resolve(__dirname, '..', '..');
const EXE = process.env.CHROME || path.join(process.env.HOME, '.cache/ms-playwright/chromium-1243/chrome-linux64/chrome');
const SHOTS = process.env.SHOTS || '';
const read = (n) => fs.readFileSync(path.join(ROOT, n), 'utf8');
let ok = 0, bad = 0;
function check(c, what) { if (c) { ok++; console.log('  ok   ' + what); } else { bad++; console.log('  FAIL ' + what); } }
const OLD = 'Ask on the bridge at golden hour, by the fire after dark, or on the deck with nothing around you but trees.';
const NEW = 'Ask by the fire after dark, or on the deck with nothing around you but trees. In dry, calm weather, halfway across the bridge.';
const on = fs.existsSync(path.join(ROOT, 'the-question.html'));
const guide = read('where-to-propose-north-georgia.html').replace(/&nbsp;/g, ' ');
const linking = fs.readdirSync(ROOT).filter((n) => n.endsWith('.html') && n !== 'the-question.html' && /href="\/the-question"/.test(read(n)));
check(!/the-question/.test(read('sitemap.xml')), 'not in sitemap.xml');
if (!on) {
  console.log('The Question is off');
  check(linking.length === 0, 'no page links /the-question');
  check(guide.includes(OLD) && !guide.includes('In dry, calm weather'), 'the live guide line stands as it is');
  console.log('check_question: ' + ok + ' ok, ' + bad + ' failed (off; build with LF_PREVIEW_QUESTION=1 to prove the page)');
  process.exit(bad ? 1 : 0);
}
const html = read('the-question.html');
const text = html.replace(/<script[\s\S]*?<\/script>|<style[\s\S]*?<\/style>/g, ' ').replace(/<[^>]+>/g, ' ').replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/\s+/g, ' ');
const main = text.slice(text.indexOf('Ask the question sixty feet up.'), text.indexOf('Loxley Forest · Dahlonega, Georgia') + 40);
check(/content="noindex/.test(html), 'noindex');
check(linking.join() === 'where-to-propose-north-georgia.html', 'linked only from the guide (' + linking.join(', ') + ')');
check(guide.includes(NEW) && !guide.includes(OLD), 'the guide line carries its weather word');
check(guide.includes('the silence. On a dry, calm day, that is a good place to ask.') && !guide.includes('That is a good place to ask.'), 'and so does the sentence before it');
check(!/venue|sunset|golden hour|laurel|champagne|[–—]/i.test(main), 'no venue, sunset, golden hour, laurel grove, champagne or dash on the page');
check(!/lights up below you|at two that afternoon/.test(main), 'the two lines the house cannot keep today are off');
check(/You bring the ring\. We'll have the rest ready\./.test(main) && /same night, same price\./.test(main) && /If either of you says no, they are gone\./.test(main) && /Somebody did\./.test(main), 'the lead, the weather line, the camera line, the last line');
check(/\$2,500 plus tax/.test(main) && /\$3,750 plus tax/.test(main), 'the two prices, plus tax');
check(/We'll keep the secret\./.test(main) && /call or text me at 706-502-4823/.test(main), 'the one step and the line to talk');
const TYPES = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.png': 'image/png' };
const srv = http.createServer((req, res) => { let p = decodeURIComponent(req.url.split(/[?#]/)[0]); if (p === '/') p = '/index.html'; let f = path.join(ROOT, p); if (!path.extname(f) && fs.existsSync(f + '.html')) f += '.html'; fs.readFile(f, (e, d) => { if (e) { res.writeHead(404); return res.end(); } res.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); res.end(d); }); });
srv.listen(0, '127.0.0.1', async () => {
  const BASE = 'http://127.0.0.1:' + srv.address().port;
  const browser = await chromium.launch({ executablePath: EXE, args: ['--no-sandbox'] });
  const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, deviceScaleFactor: 2 });
  const errors = []; let posted = null;
  await ctx.route('**/*', (route) => {
    const req = route.request(), u = new URL(req.url());
    if (u.origin === BASE) {
      if (req.method() === 'POST') { posted = new URLSearchParams(req.postData() || ''); return route.fulfill({ status: 200, contentType: 'text/html', body: '<!doctype html><title>caught</title>' }); }
      return route.continue();
    }
    return route.fulfill({ status: 200, contentType: /\.js|gtm|gtag/.test(u.pathname) ? 'text/javascript' : 'text/plain', body: '' });
  });
  const page = await ctx.newPage();
  page.on('pageerror', (e) => errors.push(e.message));
  await page.goto(BASE + '/the-question?src=key-test&house=1', { waitUntil: 'load' });
  await page.waitForTimeout(600);
  check(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), 'no sideways scroll at 390');
  check((await page.$eval('h1', (n) => n.textContent)) === 'Ask the question sixty feet up.', 'the headline');
  check((await page.$eval('#occasion', (n) => n.value)) === 'proposal', 'the form opens with Proposal picked');
  if (SHOTS) { await page.screenshot({ path: path.join(SHOTS, 'question-390-top.png') }); await page.screenshot({ path: path.join(SHOTS, 'question-390-full.png'), fullPage: true }); }
  await page.fill('#name', 'A test'); await page.fill('#email', 'test@example.com');
  await page.click('form[name="booking-inquiry"] button[type="submit"]');
  await page.waitForTimeout(800);
  check(!!posted && posted.get('occasion') === 'proposal' && posted.get('page') === '/the-question' && posted.get('form-name') === 'booking-inquiry', 'a test post carries occasion=proposal and page=/the-question on the booking-inquiry form');
  check(!!posted && posted.get('src') === 'key-test', 'and the visitor\'s src (' + (posted && posted.get('src')) + ')');
  await page.goto(BASE + '/where-to-propose-north-georgia', { waitUntil: 'load' });
  const door = await page.$('a[href="/the-question"]');
  check(!!door && (await door.textContent()).trim() === 'The Question' && (await door.boundingBox()).height >= 44, 'the guide\'s one link, "The Question", at least 44 px');
  if (SHOTS && door) { await door.scrollIntoViewIfNeeded(); await page.screenshot({ path: path.join(SHOTS, 'question-390-guide.png') }); }
  check(errors.length === 0, 'no script errors' + (errors.length ? ' (' + errors.join('; ') + ')' : ''));
  await browser.close(); srv.close();
  console.log('check_question: ' + ok + ' ok, ' + bad + ' failed');
  process.exit(bad ? 1 : 0);
});
