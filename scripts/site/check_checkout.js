#!/usr/bin/env node
/* Checks the pay step on /book (js/gatehouse.js) in a real browser, on a local copy of the site,
   with the real stay agreement (2026-10-24: email first, kept as a checkout lead; the agreement's
   own short version with the full text one tap away).

   Run from the repo:  node scripts/site/check_checkout.js        (SHOTS=dir to save screenshots)
   AGREEMENT=path      the agreement the engine serves (default:
                       ~/work/loxley-rescue/clients/loxley/agreement.md)
   Needs playwright-core (scripts/logo/node_modules has it; or set PLAYWRIGHT_CORE) and the
   Chromium at ~/.cache/ms-playwright/chromium-1243 (never "playwright install").

   It proves, word for word:
     - the full agreement is in the page and identical to agreement.md, before and after the tap
       on "Read the full agreement";
     - the short version is the agreement's own "In short" section, nothing added;
     - (version B, 2026-10-26) the short box's own bold "A short liability waiver." line is in view
       before any tap, a bold phrase and not a heading; nothing stands between the short box and
       the tick (the opener is gone, its words now the agreement's own); the bold release lives in
       the full agreement, word for word; the tick's words and the typed-name label are as ruled;
     - an agreement without "In short" still shows in full, as before;
     - the email is the first field; leaving it sends one lead to our own server (visit, dates,
       nights, total), once per dates and address, again for new dates at begin_checkout; and
       no beacon and no tag-manager entry ever carries the address;
     - (2026-10-26, the CEO's pay-step piece) the Book tap lands with "Who is coming" and the
       email box in view at 390 x 844, the dates and the total above them, for a stay inside
       the pay-in-full window and a December stay (its balance line added), and focuses
       nothing; on a desktop that already showed the email box the landing is as before;
     - the talk card (js/talk.js) counts card_shown and marker_shown only once it can be seen:
       not while it stands aside, hidden, because the Book button is under both its places;
     - the pay step's five steps reach our own server once a visit a day, through the scrub:
       pay_step_10s, pay_scrolled_summary, pay_saw_waiver (the short box's bold waiver line or the
       tick in view), pay_field_touched (not a focus the
       page moved) and pay_stopped with the code of the check alone; nothing typed in any of
       them and none in the tag manager; and while the engine refuses them (400), checkout
       still opens;
     - (pending Mick's yes, 2026-10-26) the quote card at 390 x 844 puts Mick's terms first,
       above the pay choices: a stay paid in full only reads "Paid in full today. Plans
       change? ..." in place of the 30-day line; a deposit stay reads "Plans change? ..." with
       its retainer line as before; a stay inside 7 days, its last moment to move gone, reads
       "Paid in full today." and makes no move offer.
     - (2026-11-02, loxley-rescue GATEHOUSE-SPEC 20) a check-in inside the lead time is a request
       to book: its card and summary say plainly it is authorized, not charged, answered within the
       engine's hours; the checkout sends request: true; the return page pushes no purchase.
   Nothing leaves this machine: the booking API is answered here, everything else gets an empty
   answer, Stripe is never reached. */
'use strict';
const http = require('http');
const fs = require('fs');
const path = require('path');

let chromium;
for (const p of [process.env.PLAYWRIGHT_CORE, path.join(__dirname, '..', 'logo', 'node_modules', 'playwright-core'), 'playwright-core']) {
  if (!p) continue;
  try { chromium = require(p).chromium; break; } catch (e) {}
}
if (!chromium) { console.error('playwright-core not found (set PLAYWRIGHT_CORE)'); process.exit(2); }

const ROOT = path.resolve(__dirname, '..', '..');
const EXE = process.env.CHROME || path.join(process.env.HOME, '.cache/ms-playwright/chromium-1243/chrome-linux64/chrome');
const SHOTS = process.env.SHOTS || '';
const AGREEMENT_FILE = process.env.AGREEMENT || path.join(process.env.HOME, 'work/loxley-rescue/clients/loxley/agreement.md');
if (!fs.existsSync(AGREEMENT_FILE)) { console.error('agreement not found: ' + AGREEMENT_FILE + ' (set AGREEMENT)'); process.exit(2); }
const AGREEMENT_TEXT = fs.readFileSync(AGREEMENT_FILE, 'utf8');
const TYPES = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.webp': 'image/webp',
  '.png': 'image/png', '.jpg': 'image/jpeg', '.json': 'application/json', '.mp4': 'video/mp4', '.webm': 'video/webm', '.woff2': 'font/woff2' };

// The words exactly as they stand on the pay step today (js/gatehouse.js), never to change here.
const TICK = "I'm 18 or older and have read and agree to the stay agreement, liability waiver included.";
// Version B's bold line in the agreement's own "In short" (pending Mick's yes, 2026-10-26).
const WAIVER_LINE = 'A short liability waiver.';
const TYPED = 'Type your full name to sign';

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

// ---- the agreement as plain words, worked out here without the page's renderer
function words(md) {
  return String(md).replace(/<!--[\s\S]*?-->/g, '').replace(/\r\n?/g, '\n').split('\n').map((l) => l
    .replace(/^\s*#{1,6}\s+/, '').replace(/^\s*(?:[-*+]|\d+[.)])\s+/, '')
    .replace(/\[([^\]]+)\]\([^)\s]+\)/g, '$1').replace(/\*/g, '')).join(' ').replace(/\s+/g, ' ').trim();
}
function inShort(md) {
  const m = /^#{1,6}\s+In short\s*$([\s\S]*?)(?=^#{1,6}\s)/im.exec(md);
  return m ? m[1].trim() : '';
}
// The bold phrases of a piece of markdown, as written.
function boldOf(md) { return [...String(md).matchAll(/\*\*([^*\n]+)\*\*/g)].map((m) => m[1]); }
function releaseOf(md) {
  const m = /^\s*\*\*([^*\n]*\brelease[^*\n]*)\*\*\s*$/im.exec(md);
  return m ? m[1] : '';
}
const squash = (s) => String(s).replace(/\s+/g, '');
const norm = (s) => String(s).replace(/\s+/g, ' ').trim();

// ---- made-up booking data (the agreement alone is real)
function day(n) { const d = new Date(); d.setDate(d.getDate() + n); return d.toISOString().slice(0, 10); }
const NIGHTS = { nights: Array.from({ length: 430 }, (_, i) => ({ night: day(i + 1), rate_cents: 39900, min_stay: 2 })) };
const CI = day(14), CO = day(16), CI2 = day(17), CO2 = day(19);
const QUOTE = { quote: { nights: 2, total_cents: 98765, lines: [{ label: '2 nights', cents: 79800 }, { label: 'Cleaning and taxes', cents: 18965 }] },
  modes: ['deposit', 'full'], promise: { retainer_pct: 25, balance_days: 30 },
  plans: { deposit: [{ amount_cents: 24691 }, { amount_cents: 74074, due_on: day(14 - 30 + 30) }], full: [{ amount_cents: 98765 }] },
  summary: {} };
const EMAIL = 'seed@example.net';
// The quote in the engine's shape for its dates (gatehouse/api.py _quote_payload): inside 30
// days, pay in full only; beyond, the retainer first, with the balance and its day.
function isoDay(d) { return d.toISOString().slice(0, 10); }
function stayQuote(ci) {
  const total = 98765, retainer = 24691, within = (new Date(ci + 'T12:00:00Z') - new Date(day(0) + 'T12:00:00Z')) / 864e5 <= 30;
  const bal = new Date(ci + 'T12:00:00Z'); bal.setUTCDate(bal.getUTCDate() - 30);
  const q = { quote: QUOTE.quote, modes: within ? ['full'] : ['deposit', 'full'], promise: QUOTE.promise, plans: {},
    gift_if_paid_in_full: within ? '' : 'pastry flight, first morning',
    summary: { full: { today_cents: total, balance_cents: 0, balance_on: null, change_until: within ? null : isoDay(bal) } } };
  if (!within) q.summary.deposit = { today_cents: retainer, balance_cents: total - retainer, balance_on: isoDay(bal), change_until: isoDay(bal) };
  return q;
}
// The quote with the engine's own change_until (gatehouse/promise.py: 11:59 PM Eastern, 7 days
// before arrival, with its offset) on every way to pay.
function engineQuote(ci) {
  const q = stayQuote(ci), by = new Date(ci + 'T12:00:00Z'); by.setUTCDate(by.getUTCDate() - 7);
  const m = by.getUTCMonth(), off = m >= 2 && m <= 9 ? '-04:00' : '-05:00';
  Object.keys(q.summary).forEach((k) => { q.summary[k].change_until = isoDay(by) + 'T23:59:00' + off; });
  return q;
}
const PLANS_CHANGE = 'Plans change? Up to 7 days out, move once, free, or keep every dollar as credit for 12 months.';
// A December stay at least five weeks out (the walk's: a balance line on the pay step).
const [DEC_IN, DEC_OUT] = (() => {
  const now = new Date(day(0) + 'T12:00:00Z');
  let d = new Date(Date.UTC(now.getUTCFullYear(), 11, 11, 12));
  if ((d - now) / 864e5 < 35) d = new Date(Date.UTC(now.getUTCFullYear() + 1, 11, 11, 12));
  const o = new Date(d); o.setUTCDate(o.getUTCDate() + 2);
  return [isoDay(d), isoDay(o)];
})();

let failures = 0, passes = 0;
function check(ok, what) { if (ok) { passes++; console.log('  ok   ' + what); } else { failures++; console.log('  FAIL ' + what); } }

async function main() {
  const srv = await serve();
  const BASE = 'http://127.0.0.1:' + srv.address().port;
  const browser = await chromium.launch({ executablePath: EXE, args: ['--no-sandbox'] });
  const errors = [];

  async function open(name, agreementText, opts) {
    opts = opts || {};
    const vp = opts.viewport || { width: 390, height: 844 };
    const ctx = await browser.newContext(vp.width < 768 ? { viewport: vp, deviceScaleFactor: 2, isMobile: true, hasTouch: true } : { viewport: vp });
    const beacons = [], leads = [], checkouts = [];
    await ctx.route('**/*', (route) => {
      const u = new URL(route.request().url());
      if (u.hostname === '127.0.0.1') return route.continue();
      if (u.hostname === 'fonts.googleapis.com' || u.hostname === 'fonts.gstatic.com') return route.continue();
      if (u.hostname === 'book.loxleyforest.com') {
        const json = (o, s) => route.fulfill({ status: s || 200, contentType: 'application/json', headers: { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': 'Content-Type' }, body: JSON.stringify(o) });
        if (route.request().method() === 'OPTIONS') return json({});
        let b = {}; try { b = JSON.parse(route.request().postData() || '{}'); } catch (e) {}
        if (u.pathname === '/v1/funnel') {
          beacons.push(b);
          // The engine before the pay-step deploy: an unknown step is refused.
          return opts.refusePay && /^pay_/.test(b.step) ? json({ error: 'unknown step' }, 400) : json({ ok: true });
        }
        if (u.pathname === '/v1/lead') { leads.push(b); return json({ ok: true }); }
        if (u.pathname === '/v1/checkout') { checkouts.push(b); return json({ error: 'not in this check' }, 503); }
        if (u.pathname === '/v1/booked' && opts.booked) return json(opts.booked);
        if (u.pathname === '/v1/availability') return json(opts.nights || NIGHTS);
        if (u.pathname === '/v1/quote') return json(opts.quote ? opts.quote(u.searchParams.get('check_in')) : QUOTE);
        if (u.pathname === '/v1/agreement') return json({ version: 'check', text: agreementText });
        return json({ error: 'not found' }, 404);
      }
      // Tag Manager, analytics, Stripe and the rest: an empty answer, never the real thing.
      return route.fulfill({ status: 200, contentType: /\.js|gtm|gtag/.test(u.pathname) ? 'text/javascript' : 'text/plain', body: '' });
    });
    const page = await ctx.newPage();
    page.on('pageerror', (e) => errors.push(name + ': ' + e.message));
    // Chrome itself writes a refused beacon's 400 to the console, whatever the page does: those
    // lines, from /v1/funnel only and only where the check refuses on purpose, are kept apart.
    const refusedLines = [], mockedLines = [];
    page.on('console', (m) => {
      if (m.type() !== 'error') return;
      const from = (m.location() && m.location().url) || '';
      if (opts.refusePay && /\/v1\/funnel$/.test(from) && /status of 400/.test(m.text())) refusedLines.push(from);
      else if (/\/v1\/checkout$/.test(from) && /status of 503/.test(m.text())) mockedLines.push(from);   // refused here on purpose
      else errors.push(name + ': ' + m.text());
    });
    if (opts.clock) await page.clock.install();
    return { ctx, page, beacons, leads, checkouts, refusedLines };
  }
  // Where the page rests after a tap: scrolled until it holds still, then what is in view
  // between the bottom of the fixed header and the bottom of the screen.
  async function landing(page) {
    let last = -1;
    for (let i = 0; i < 40; i++) {
      const y = await page.evaluate(() => window.scrollY);
      if (y === last) break;
      last = y; await page.waitForTimeout(120);
    }
    return page.evaluate(() => {
      const top = document.querySelector('.lf-hdr').getBoundingClientRect().bottom, bottom = window.innerHeight;
      const box = (s) => { const n = document.querySelector(s); if (!n) return { seen: false }; const r = n.getBoundingClientRect(); return { seen: r.height > 0 && r.top >= top && r.bottom <= bottom, top: Math.round(r.top), bottom: Math.round(r.bottom) }; };
      const sec = document.getElementById('gatehouse').closest('section');
      const max = document.documentElement.scrollHeight - window.innerHeight;
      const a = document.activeElement;
      return { y: Math.round(window.scrollY), hdr: Math.round(top), h: bottom,
        email: box('#gh-email'), legend: box('.gh-fields legend'), dates: box('.gh-booking .gh-dates'), total: box('.gh-booking dd.gh-total'),
        legendText: (document.querySelector('.gh-fields legend') || {}).textContent,
        balance: [...document.querySelectorAll('.gh-booking dt')].some((n) => /^Balance, will be charged on /.test(n.textContent)),
        focused: a && a !== document.body ? a.tagName + '#' + a.id : '',
        oldY: Math.round(Math.min(max, Math.max(0, sec.getBoundingClientRect().top + window.scrollY - parseFloat(getComputedStyle(sec).scrollMarginTop)))) };
    });
  }
  async function until(fn) { for (let i = 0; i < 30 && !fn(); i++) await new Promise((r) => setTimeout(r, 100)); return fn(); }
  // Taps a day as a guest does: on a phone the calendar shows one month (css/gatehouse.css hides the
  // second under 768 px), so a day in the next month is reached by turning it with "Later months"
  // first. Found 2026-11-12, when the second stay's check-out fell on Dec 1 and the click waited on a
  // button laid out at zero width.
  async function tapDay(page, day) {
    const sel = '[data-day="' + day + '"]';
    await page.waitForSelector(sel, { state: 'attached', timeout: 5000 });
    const hidden = await page.$eval(sel, (b) => b.getBoundingClientRect().width === 0);
    if (hidden) { await page.click('.gh-arrow[aria-label="Later months"]'); await page.waitForTimeout(250); }
    await page.click(sel);
  }
  // Scrolls until the element's top sits just under the fixed header (for a screenshot).
  async function underHeader(page, sel) {
    await page.evaluate((s) => { const n = document.querySelector(s), h = document.querySelector('.lf-hdr').getBoundingClientRect().bottom; window.scrollBy({ top: n.getBoundingClientRect().top - h - 12, behavior: 'instant' }); }, sel);
    await page.waitForTimeout(250);
  }
  async function shot(page, name) { if (SHOTS) { fs.mkdirSync(SHOTS, { recursive: true }); await page.screenshot({ path: path.join(SHOTS, name), fullPage: true }); } }
  async function toPay(page, ci, co) {
    await page.goto(BASE + '/book?checkIn=' + ci + '&checkOut=' + co);
    await page.waitForSelector('#gatehouse button.gh-cta', { timeout: 10000 });
    await page.click('#gatehouse button.gh-cta');
    await page.waitForSelector('#gatehouse form.gh-form', { timeout: 5000 });
  }

  console.log('the pay step, phone 390, the real agreement (' + AGREEMENT_FILE + ')');
  {
    const { ctx, page, beacons, leads, checkouts } = await open('pay', AGREEMENT_TEXT);
    await toPay(page, CI, CO);
    const firstField = await page.evaluate(() => { const f = document.querySelector('.gh-fields input, .gh-fields select'); return f && f.id; });
    check(firstField === 'gh-email', 'the email is the first field (found ' + firstField + ')');

    // B. The agreement: short version, full text in the page, one tap away.
    const shortWant = words(inShort(AGREEMENT_TEXT));
    check(shortWant.length > 40, 'the agreement has an "In short" section to show');
    const view = await page.evaluate(() => {
      const s = document.querySelector('.gh-agreement-short'), d = document.querySelector('details.gh-agreement-full');
      const full = d && d.querySelector('.gh-agreement');
      return { short: s ? s.innerText : null, open: d ? d.open : null, summary: d ? d.querySelector('summary').textContent : null,
        fullDom: full ? full.textContent : null, closedH: d ? d.getBoundingClientRect().height : -1,
        summaryH: d ? d.querySelector('summary').getBoundingClientRect().height : -1,
        release: [...document.querySelectorAll('.gh-sign .gh-release')].length,
        opener: !!document.querySelector('.gh-waiver-intro'),
        between: (() => { const t = document.querySelector('.gh-terms'), sign = document.querySelector('.gh-sign'), a = document.querySelector('label.gh-agree');
          return { nextOfTerms: t && t.nextElementSibling === sign, firstInSign: sign && sign.firstElementChild === a }; })(),
        shortHeads: s ? s.querySelectorAll('h1,h2,h3,h4,h5,h6').length : -1,
        shortBold: s ? [...s.querySelectorAll('strong')].map((n) => n.textContent) : [],
        line: (() => { const n = s && s.querySelector('strong.gh-waiver-line'); if (!n) return null; const r = n.getBoundingClientRect(), p = n.parentElement;
          return { text: n.textContent, w: getComputedStyle(n).fontWeight, h: r.height, inClosed: !!n.closest('details'), first: p.tagName === 'P' && p.firstChild === n,
            above: r.bottom <= document.querySelector('label.gh-agree').getBoundingClientRect().top }; })(),
        fullBold: full ? [...full.querySelectorAll('strong')].map((n) => n.textContent) : [],
        tick: (document.querySelector('label.gh-agree span') || {}).textContent,
        typed: (document.querySelector('label[for="gh-typed_name"]') || {}).textContent,
        fine: [...document.querySelectorAll('.gh-terms .gh-fine')].map((n) => n.textContent),
        overflow: document.documentElement.scrollWidth - window.innerWidth };
    });
    check(view.short !== null && norm(view.short) === shortWant, 'the short version is the agreement\'s own "In short", word for word');
    check(view.summary === 'Read the full agreement' && view.open === false, '"Read the full agreement", closed until tapped');
    check(view.fullDom !== null && squash(view.fullDom) === squash(words(AGREEMENT_TEXT)), 'closed, the full agreement is in the page, every word of agreement.md');
    check(view.closedH > 0 && view.closedH <= view.summaryH + 1, 'closed, the full text takes no room (' + Math.round(view.closedH) + ' px, the tap line alone)');
    check(view.summaryH >= 44, 'the tap line is a 44 px target (' + Math.round(view.summaryH) + ' px)');
    check(view.release === 0, 'no bold release beside the tick (Mick, 2026-10-26: only in the full agreement)');
    check(view.fullBold.some((b) => squash(b) === squash(releaseOf(AGREEMENT_TEXT))) && releaseOf(AGREEMENT_TEXT).length > 200, 'the release, bold and word for word, inside the full agreement');
    check(view.opener === false && view.between.nextOfTerms && view.between.firstInSign, 'no opener: the tick comes straight after the agreement, nothing written between them');
    const shortMd = inShort(AGREEMENT_TEXT);
    check(boldOf(shortMd).includes(WAIVER_LINE) && /^\*\*A short liability waiver\.\*\* /m.test(shortMd), 'the agreement\'s "In short" carries the bold "' + WAIVER_LINE + '" opening its paragraph');
    check(view.shortHeads === 0, 'a bold line, not a heading: the short box holds no heading, so it does not stop early');
    check(JSON.stringify(view.shortBold) === JSON.stringify(boldOf(shortMd)), 'the short box\'s bold is the "In short"\'s own bold, nothing more (' + view.shortBold.length + ': ' + view.shortBold.map((b) => b.slice(0, 24)).join(' | ') + ')');
    check(!!view.line && view.line.text === WAIVER_LINE && view.line.first && Number(view.line.w) >= 600 && view.line.h > 0 && !view.line.inClosed && view.line.above,
      'before any tap: "' + WAIVER_LINE + '" in the short box, bold (' + (view.line && view.line.w) + '), shown, outside the closed full text, above the tick');
    check(view.tick === TICK, 'the tick\'s words unchanged');
    check(view.typed === TYPED, 'the typed-name label unchanged');
    check(view.fine.length === 1 && view.fine[0] === "In short, in the agreement's own words. The full text covers payment, changes, cancellations and the risks of the forest.", 'the line under the heading no longer says "Shown in full"');
    check(view.overflow <= 0, 'no sideways scroll at 390');
    await shot(page, 'pay-closed.png');
    // The pay step's box as a phone shows it: the agreement's heading just under the header.
    if (SHOTS) { await underHeader(page, '.gh-terms'); await page.screenshot({ path: path.join(SHOTS, 'pay-box.png') }); }
    await page.tap('details.gh-agreement-full > summary');
    const opened = await page.evaluate(() => {
      const d = document.querySelector('details.gh-agreement-full'), full = d.querySelector('.gh-agreement');
      return { open: d.open, text: full.innerText, h: full.getBoundingClientRect().height, overflow: document.documentElement.scrollWidth - window.innerWidth };
    });
    check(opened.open && opened.h > 100, 'one tap opens the full agreement');
    check(norm(opened.text) === words(AGREEMENT_TEXT), 'opened, the full agreement reads word for word as agreement.md');
    check(opened.overflow <= 0, 'no sideways scroll with the full text open');
    await shot(page, 'pay-open.png');

    // A. The checkout lead.
    check(leads.length === 0, 'no lead before an email is typed');
    await page.fill('#gh-email', EMAIL);
    await page.tap('#gh-first_name');
    check(await until(() => leads.length === 1), 'leaving the email sends one lead');
    const visit = await page.evaluate(() => window.lfFunnel && window.lfFunnel.visit);
    const l = leads[0] || {};
    check(Object.keys(l).sort().join() === 'check_in,check_out,email,nights,total_cents,unit,visit', 'the lead carries visit, unit, email, dates, nights, total, nothing else');
    check(l.visit === visit && l.email === EMAIL && l.check_in === CI && l.check_out === CO && l.nights === 2 && l.total_cents === 98765, 'the lead\'s visit is the funnel\'s, its dates and total the quote\'s');
    await page.tap('#gh-email'); await page.fill('#gh-email', ' ' + EMAIL.toUpperCase()); await page.tap('#gh-phone');
    await page.waitForTimeout(400);
    check(leads.length === 1, 'the same address and dates again: no second lead');
    // Back to the dates, new nights, the pay step again: the kept address goes with the new dates.
    await page.click('#gatehouse .gh-back');
    await page.waitForSelector('#gatehouse button.gh-cta', { timeout: 5000 });
    await page.click('#gatehouse button.gh-cta');
    await page.waitForSelector('#gatehouse form.gh-form');
    await page.waitForTimeout(300);
    check(leads.length === 1, 'the same dates at begin_checkout: no second lead');
    await page.click('#gatehouse .gh-back');
    await tapDay(page, CI2);
    await tapDay(page, CO2);
    await page.waitForSelector('#gatehouse button.gh-cta', { timeout: 5000 });
    await page.click('#gatehouse button.gh-cta');
    await page.waitForSelector('#gatehouse form.gh-form');
    check(await until(() => leads.length === 2), 'new dates at begin_checkout: one lead for them');
    check((leads[1] || {}).check_in === CI2 && (leads[1] || {}).check_out === CO2 && /^\s*seed@example\.net\s*$/i.test((leads[1] || {}).email || ''), 'the second lead carries the new dates and the kept address');
    const dl = await page.evaluate(() => JSON.stringify(window.dataLayer || []));
    check(!/@/.test(JSON.stringify(beacons)) && !/@/.test(dl), 'no beacon and no tag-manager entry carries the address');
    check(checkouts.length === 0, 'no checkout was opened by any of it');
    await ctx.close();
  }

  console.log('an agreement without "In short": shown in full, as before');
  {
    const plain = AGREEMENT_TEXT.replace(/^#{1,6}\s+In short\s*$[\s\S]*?(?=^#{1,6}\s)/im, '');
    const { ctx, page } = await open('no-short', plain);
    await toPay(page, CI, CO);
    const v = await page.evaluate(() => {
      const full = document.querySelector('.gh-terms .gh-agreement');
      return { details: !!document.querySelector('details.gh-agreement-full'), short: !!document.querySelector('.gh-agreement-short'),
        text: full ? full.innerText : '', fine: (document.querySelector('.gh-terms .gh-fine') || {}).textContent };
    });
    check(!v.details && !v.short, 'no short version and no tap: the full text, open');
    check(norm(v.text) === words(plain), 'every word of it shown');
    check(v.fine === 'Shown in full. It covers payment, changes, cancellations and the risks of the forest.', 'the line under the heading as before');
    await ctx.close();
  }

  // The walk (2026-10-26): after the tap a phone landed on the section's heading and the
  // summary, the email box at the fold (a stay inside 30 days) or below it (December).
  console.log('the Book tap lands on "Who is coming", phone 390 x 844');
  const WITHIN_IN = day(10), WITHIN_OUT = day(12);
  for (const [what, ci, co, tap] of [['inside 30 days', WITHIN_IN, WITHIN_OUT, /^Book for \$/], ['December', DEC_IN, DEC_OUT, /^Reserve for \$/]]) {
    const { ctx, page } = await open('land-' + what, AGREEMENT_TEXT, { quote: stayQuote });
    await page.goto(BASE + '/book?checkIn=' + ci + '&checkOut=' + co);
    await page.waitForSelector('#gatehouse button.gh-cta', { timeout: 10000 });
    const cta = await page.textContent('#gatehouse button.gh-cta');
    await page.tap('#gatehouse button.gh-cta');
    await page.waitForSelector('#gatehouse form.gh-form', { timeout: 5000 });
    const l = await landing(page);
    check(tap.test(cta), what + ': the tap was "' + cta + '"');
    check(what === 'December' ? l.balance : !l.balance, what === 'December' ? 'December: the summary carries its balance line' : what + ': paid in full, no balance line');
    check(l.legend.seen && l.legendText === 'Who is coming', what + ': "Who is coming" in view (' + l.legend.top + ' px, under the header at ' + l.hdr + ')');
    check(l.email.seen, what + ': the email box in view (' + l.email.top + ' to ' + l.email.bottom + ' of ' + l.h + ' px)');
    check(l.dates.seen && l.total.seen && l.dates.top < l.legend.top && l.total.top < l.legend.top, what + ': the dates and the total in view above it (' + l.dates.top + ', ' + l.total.top + ' px)');
    check(!/INPUT|SELECT|TEXTAREA/.test(l.focused), what + ': no field focused, so no keyboard opens (' + (l.focused || 'nothing') + ')');
    await shot(page, 'land-' + what.replace(/\W+/g, '-') + '.png');
    await ctx.close();
  }
  console.log('the Book tap on a desktop');
  {
    const { ctx, page } = await open('land-desk-tall', AGREEMENT_TEXT, { quote: stayQuote, viewport: { width: 1280, height: 1000 } });
    await page.goto(BASE + '/book?checkIn=' + WITHIN_IN + '&checkOut=' + WITHIN_OUT);
    await page.waitForSelector('#gatehouse button.gh-cta', { timeout: 10000 });
    await page.click('#gatehouse button.gh-cta');
    await page.waitForSelector('#gatehouse form.gh-form', { timeout: 5000 });
    const l = await landing(page);
    check(l.email.seen && Math.abs(l.y - l.oldY) <= 1, '1280 x 1000, the email box already in view: the landing as before, the section at the top (' + l.y + ' px, was ' + l.oldY + ')');
    await ctx.close();
  }
  {
    const { ctx, page } = await open('land-desk-dec', AGREEMENT_TEXT, { quote: stayQuote, viewport: { width: 1280, height: 800 } });
    await page.goto(BASE + '/book?checkIn=' + DEC_IN + '&checkOut=' + DEC_OUT);
    await page.waitForSelector('#gatehouse button.gh-cta', { timeout: 10000 });
    await page.click('#gatehouse button.gh-cta');
    await page.waitForSelector('#gatehouse form.gh-form', { timeout: 5000 });
    const l = await landing(page);
    check(l.email.seen && l.legend.seen && l.dates.seen && l.total.seen && !/INPUT|SELECT|TEXTAREA/.test(l.focused),
      '1280 x 800, December (the old landing hid the email box): "Who is coming", the email box, the dates and the total in view, nothing focused');
    await ctx.close();
  }

  // Mick's terms first on the quote card (the book-path table, 2026-10-26; pending his yes).
  console.log('the quote card: Mick\'s terms first, above the pay choices, phone 390 x 844');
  for (const [what, ci, co, want, tap] of [
    ['paid in full only (10 days out)', day(10), day(12), 'Paid in full today. ' + PLANS_CHANGE, /^Book for \$/],
    ['deposit (December)', DEC_IN, DEC_OUT, PLANS_CHANGE, /^Reserve for \$/],
    ['inside 7 days (5 days out)', day(5), day(7), 'Paid in full today.', /^Book for \$/]]) {
    const { ctx, page } = await open('plans-' + what, AGREEMENT_TEXT, { quote: engineQuote });
    await page.goto(BASE + '/book?checkIn=' + ci + '&checkOut=' + co);
    await page.waitForSelector('#gatehouse button.gh-cta', { timeout: 10000 });
    const c = await page.evaluate(() => {
      const card = document.querySelector('#gatehouse .gh-summary'), line = card.querySelectorAll('.gh-plans'), opts = card.querySelector('fieldset.gh-options');
      const legend = opts && opts.querySelector('legend'), l = line[0];
      return { n: line.length, text: l ? l.textContent : null, next: l ? l.nextElementSibling === opts : false,
        above: l && legend ? l.getBoundingClientRect().bottom <= legend.getBoundingClientRect().top : false,
        firstOfPay: l ? [...card.children].indexOf(l) < [...card.children].indexOf(opts) : false,
        modes: [...card.querySelectorAll('input[name="gh-pay"]')].map((i) => i.value).join(),
        subs: [...card.querySelectorAll('.gh-option > span > span')].map((n) => n.textContent),
        card: card.innerText, cta: card.querySelector('button.gh-cta').textContent,
        shown: l ? l.getBoundingClientRect().height > 0 && getComputedStyle(l).visibility === 'visible' : false,
        overflow: document.documentElement.scrollWidth - window.innerWidth };
    });
    check(tap.test(c.cta), what + ': the Book button reads "' + c.cta + '"');
    check(c.n === 1 && c.text === want && c.shown, what + ': the line reads "' + c.text + '"');
    check(c.next && c.above && c.firstOfPay, what + ': first, just above the pay choices ("How would you like to pay?")');
    check(!/Stays within \d+ days of arrival are paid in full when you book\./.test(c.card), what + ': no 30-day line');
    if (/deposit/.test(what)) {
      check(c.modes === 'deposit,full' && c.subs.some((s) => /^A 25% retainer deposit, non-refundable\. The rest, \$[\d,.]+, will be charged on /.test(s)), what + ': the retainer line as before ("' + (c.subs[0] || '') + '")');
    } else {
      check(c.modes === 'full', what + ': pay in full is the only choice');
    }
    if (/inside 7/.test(what)) check(!/Up to 7 days out|Plans change\?/.test(c.card), what + ': the move date has passed, so no move offer anywhere on the card');
    check(c.overflow <= 0, what + ': no sideways scroll at 390');
    if (SHOTS) { fs.mkdirSync(SHOTS, { recursive: true }); await underHeader(page, '#gatehouse .gh-summary'); await page.screenshot({ path: path.join(SHOTS, 'card-' + what.replace(/\W+/g, '-').replace(/-+$/, '') + '.png') }); }
    await ctx.close();
  }

  // The walk found card_shown sent while the card stood aside, hidden, because the Book button
  // was under both of its places (js/talk.js guards()). Since 2026-10-26 (the CEO's quote-card
  // piece) the card comes 30 s after the total, set into the page under the Book button's row:
  // still counted only once it can be seen, its heading whole on the screen.
  console.log('the talk card counts as shown only when it can be seen, phone 390');
  for (const close of [false, true]) {
    const { ctx, page, beacons } = await open(close ? 'card-closed' : 'card', AGREEMENT_TEXT, { clock: true });
    await page.goto(BASE + '/book?checkIn=' + CI + '&checkOut=' + CO);
    await page.waitForSelector('#gatehouse button.gh-cta', { timeout: 10000 });
    // The Book button at the foot of the screen: the card, set in under it, is below the screen.
    await page.evaluate(() => { const b = document.querySelector('#gatehouse .gh-cta').getBoundingClientRect(); window.scrollBy({ top: b.bottom - (innerHeight - 40), behavior: 'instant' }); });
    await page.clock.runFor(31500); await page.waitForTimeout(300); await page.clock.runFor(500); await page.waitForTimeout(300);
    const st = await page.evaluate(() => { const c = document.getElementById('lf-talk'); return c ? { inline: c.classList.contains('is-inline') && !!c.closest('#gatehouse .gh-talk-slot'), in: c.classList.contains('is-in'), below: c.getBoundingClientRect().top >= innerHeight, ask: !!c.querySelector('.lf-talk__ask') } : null; });
    const tag = close ? 'closed unseen: ' : '';
    check(!!st && st.in && st.inline && st.below && st.ask, tag + 'the card is up, set into the page under the Book button, below the screen (it asks for an email)');
    await page.waitForTimeout(400);
    check(!beacons.some((b) => b.step === 'card_shown' || b.step === 'marker_shown'), tag + 'not yet seen: no card_shown and no marker_shown');
    if (close) { await page.keyboard.press('Escape'); await page.clock.runFor(500); await page.waitForTimeout(450); }
    // Scrolled down to it: its top just under the header.
    await page.evaluate(() => { const c = document.getElementById('lf-talk') || document.querySelector('#gatehouse .gh-talk-slot'); const h = document.querySelector('.lf-hdr').getBoundingClientRect().bottom; window.scrollBy({ top: c.getBoundingClientRect().top - h - 16, behavior: 'instant' }); });
    await page.clock.runFor(200); await page.waitForTimeout(400);
    if (close) {
      check(!(await page.$('#lf-talk')) && !beacons.some((b) => b.step === 'card_shown' || b.step === 'marker_shown'), 'closed before it was ever seen: never counted as shown');
    } else {
      const seen = await page.evaluate(() => { const c = document.getElementById('lf-talk'); const r = c.getBoundingClientRect(); return !c.classList.contains('is-away') && getComputedStyle(c).visibility === 'visible' && r.top >= 0 && r.bottom <= innerHeight; });
      check(seen, 'scrolled down to it: the card in view under the Book button');
      check(await until(() => beacons.some((b) => b.step === 'marker_shown')), 'seen: marker_shown sent');
      const once = () => beacons.filter((b) => b.step === 'card_shown').length === 1 && beacons.filter((b) => b.step === 'marker_shown').length === 1;
      check(once(), 'seen: card_shown and marker_shown, one each');
      const b = beacons.find((x) => x.step === 'card_shown') || {};
      check(Object.keys(b).sort().join() === 'path,step,visit' && b.path === '/book', 'card_shown carries the visit, the step and the page, nothing else');
      await page.evaluate(() => window.scrollBy({ top: -300, behavior: 'instant' }));
      await page.clock.runFor(200); await page.waitForTimeout(200);
      await page.evaluate(() => window.scrollBy({ top: 300, behavior: 'instant' }));
      await page.clock.runFor(200); await page.waitForTimeout(300);
      check(once(), 'scrolled about after: still one each');
    }
    await ctx.close();
  }

  // Why a guest leaves the pay step was not measured (2026-10-26): five steps, counts only.
  console.log('the pay step\'s counts, phone 390 (a December stay)');
  {
    const { ctx, page, beacons, checkouts } = await open('pay-steps', AGREEMENT_TEXT, { clock: true, quote: stayQuote });
    const pays = () => beacons.filter((b) => /^pay_/.test(b.step));
    const n = (s, r) => beacons.filter((b) => b.step === s && (r === undefined || b.reason === r)).length;
    const tick = async (ms) => { await page.clock.runFor(ms || 100); await page.waitForTimeout(250); };
    await page.goto(BASE + '/book?checkIn=' + DEC_IN + '&checkOut=' + DEC_OUT);
    await page.waitForSelector('#gatehouse button.gh-cta', { timeout: 10000 });
    await page.tap('#gatehouse button.gh-cta');
    await page.waitForSelector('#gatehouse form.gh-form', { timeout: 5000 });
    await landing(page); await tick();
    check(pays().length === 0, 'landed: no pay step yet (' + (pays().map((b) => b.step).join(', ') || 'none') + ')');
    await tick(8000);
    check(n('pay_step_10s') === 0, 'open 8 s: no pay_step_10s');
    await tick(2500);
    check(await until(() => n('pay_step_10s') === 1), 'open 10 s: pay_step_10s');

    await page.evaluate(() => { const r = document.querySelector('.gh-booking').getBoundingClientRect(), top = document.querySelector('.lf-hdr').getBoundingClientRect().bottom; window.scrollBy({ top: r.bottom - top - 30, behavior: 'instant' }); });
    await tick();
    check(n('pay_scrolled_summary') === 0, 'the summary\'s foot still under the header: no pay_scrolled_summary');
    await page.evaluate(() => window.scrollBy({ top: 40, behavior: 'instant' }));
    await tick();
    check(await until(() => n('pay_scrolled_summary') === 1), 'scrolled past the booking summary: pay_scrolled_summary');
    check(n('pay_saw_waiver') === 0, 'the waiver line still below: no pay_saw_waiver');
    // An agreement without version B's bold line (the engine not yet deployed) fails here, plainly.
    const lineH = await page.evaluate(() => { const l = document.querySelector('.gh-agreement-short .gh-waiver-line'); if (!l) return null; const r = l.getBoundingClientRect(); window.scrollBy({ top: r.top - innerHeight + Math.floor(r.height / 2), behavior: 'instant' }); return Math.round(r.height); });
    await tick();
    check(lineH !== null && n('pay_saw_waiver') === 0, 'half the bold waiver line in view (' + lineH + ' px tall): not yet');
    await page.evaluate(() => window.scrollBy({ top: 60, behavior: 'instant' }));
    await tick();
    const tickBelow = await page.evaluate(() => document.querySelector('label.gh-agree').getBoundingClientRect().top >= innerHeight);
    check(tickBelow && await until(() => n('pay_saw_waiver') === 1), 'the bold waiver line in view, the tick still below the screen: pay_saw_waiver');

    // Continue to payment, every check in its turn; the focus each stop moves is the page's, not a touch.
    const go = async () => { await page.tap('#gatehouse form.gh-form button[type=submit]'); await tick(); };
    await go();
    check(await until(() => n('pay_stopped', 'name') === 1), 'stopped by the name: pay_stopped, reason name');
    const moved = await page.evaluate(() => document.activeElement && document.activeElement.id);
    check(moved === 'gh-first_name' && n('pay_field_touched') === 0, 'the page moved the focus to the name: no pay_field_touched');
    await page.fill('#gh-first_name', 'Seed'); await tick();
    check(await until(() => n('pay_field_touched') === 1), 'the guest types in it: pay_field_touched');
    await page.fill('#gh-last_name', 'Test'); await go();
    check(await until(() => n('pay_stopped', 'email') === 1), 'stopped by the email: reason email');
    await page.fill('#gh-email', EMAIL); await go();
    check(await until(() => n('pay_stopped', 'phone') === 1), 'stopped by the phone: reason phone');
    await page.fill('#gh-phone', '706 555 0100'); await go();
    check(await until(() => n('pay_stopped', 'guests') === 1), 'stopped by the guests: reason guests');
    await page.selectOption('#gh-guests', '2');
    await page.evaluate(() => { document.getElementById('gh-dogs').value = 'none'; });   // no option: the check's own case
    await go();
    check(await until(() => n('pay_stopped', 'dogs') === 1), 'stopped by the dogs: reason dogs');
    await page.selectOption('#gh-dogs', '0'); await go();
    check(await until(() => n('pay_stopped', 'agree') === 1), 'stopped by the tick: reason agree');
    await page.check('#gh-agree'); await go();
    check(await until(() => n('pay_stopped', 'typed_name') === 1), 'stopped by the typed name: reason typed_name');
    await page.fill('#gh-typed_name', 'Seed Test'); await go();
    check(await until(() => checkouts.length === 1), 'every check met: the checkout is asked for');
    await page.fill('#gh-first_name', ''); await go(); await page.waitForTimeout(300);
    check(n('pay_stopped', 'name') === 1 && n('pay_stopped') === 7, 'the name again: not sent twice (seven stops, one each)');
    check(n('pay_field_touched') === 1, 'more fields touched: still one pay_field_touched');

    const visit = await page.evaluate(() => window.lfFunnel.visit);
    const shapes = pays().every((b) => b.visit === visit && Object.keys(b).every((k) => ['visit', 'step', 'unit', 'reason'].includes(k)) && ('reason' in b) === (b.step === 'pay_stopped'));
    check(shapes, 'each carries the visit, the step and the unit; a stop its code; nothing else');
    const text = JSON.stringify(pays());
    check(!/@|Seed|Test|706|555|0100/.test(text), 'nothing typed in any of them');
    const dl = await page.evaluate(() => JSON.stringify(window.dataLayer || []));
    check(!/pay_(step|scrolled|saw|field|stopped)/.test(dl), 'none of them in the tag manager');

    // A reload in the same visit: the pay step again, from the link; nothing is sent twice today.
    const before = pays().length;
    await page.reload();
    await page.waitForSelector('#gatehouse form.gh-form', { timeout: 10000 });
    await tick(11000);
    await page.evaluate(() => { const r = (document.querySelector('.gh-agreement-short .gh-waiver-line') || document.querySelector('label.gh-agree')).getBoundingClientRect(); window.scrollBy({ top: r.top - 100, behavior: 'instant' }); });
    await tick(); await page.waitForTimeout(300);
    check(pays().length === before, 'reloaded, open 11 s, scrolled to the waiver line: nothing sent again (' + (pays().length - before) + ' more)');
    await ctx.close();
  }

  console.log('a phone on its side (667 x 340): too short for the summary above "Who is coming"');
  {
    const { ctx, page, beacons } = await open('land-side', AGREEMENT_TEXT, { quote: stayQuote, viewport: { width: 667, height: 340 } });
    await page.goto(BASE + '/book?checkIn=' + WITHIN_IN + '&checkOut=' + WITHIN_OUT);
    await page.waitForSelector('#gatehouse button.gh-cta', { timeout: 10000 });
    await page.tap('#gatehouse button.gh-cta');
    await page.waitForSelector('#gatehouse form.gh-form', { timeout: 5000 });
    const l = await landing(page);
    await page.waitForTimeout(1700);
    const past = await page.evaluate(() => document.querySelector('.gh-booking').getBoundingClientRect().bottom <= document.querySelector('.lf-hdr').getBoundingClientRect().bottom);
    check(l.legend.seen && l.email.seen && !/INPUT|SELECT|TEXTAREA/.test(l.focused), '"Who is coming" and the email box in view, nothing focused (' + l.email.top + ' to ' + l.email.bottom + ' of ' + l.h + ' px)');
    check(past && !beacons.some((b) => b.step === 'pay_scrolled_summary'), 'the page left the summary above the header: not counted as the guest scrolling past it');
    await page.evaluate(() => window.scrollBy({ top: 120, behavior: 'instant' }));
    check(await until(() => beacons.some((b) => b.step === 'pay_scrolled_summary')), 'the guest scrolls on: pay_scrolled_summary');
    await ctx.close();
  }

  console.log('an error stands beside the box it speaks of (2027-01-02)');
  for (const [width, height] of [[390, 844], [320, 568], [1280, 900]]) {
    const { ctx, page, checkouts } = await open('beside-' + width, AGREEMENT_TEXT, { quote: stayQuote, viewport: { width, height } });
    await page.goto(BASE + '/book?checkIn=' + WITHIN_IN + '&checkOut=' + WITHIN_OUT);
    await page.waitForSelector('#gatehouse button.gh-cta', { timeout: 10000 }); await page.click('#gatehouse button.gh-cta');
    await page.waitForSelector('#gatehouse form.gh-form', { timeout: 5000 });
    const press = async () => { await page.click('#gatehouse form.gh-form button[type=submit]'); let last = -1; for (let i = 0; i < 30; i++) { await page.waitForTimeout(120); const y = await page.evaluate(() => scrollY); if (y === last) break; last = y; }
      return page.evaluate(() => { const e = document.getElementById('gh-error'), r = e.getBoundingClientRect(), a = document.activeElement, b = a.getBoundingClientRect(), t = document.elementFromPoint(r.left + 20, r.top + r.height / 2), top = document.querySelector('.lf-hdr').getBoundingClientRect().bottom;
        // A phone's keyboard takes about the lower 45 percent of the screen.
        const floor = matchMedia('(max-width: 760px)').matches ? innerHeight * .55 : innerHeight;
        return { text: e.textContent, n: document.querySelectorAll('#gh-error').length, at: a.id, gap: Math.round(r.top - b.bottom), seen: r.height > 0 && e.contains(t) && b.top >= top && r.bottom <= floor, tied: a.getAttribute('aria-describedby') === 'gh-error' && a.getAttribute('aria-invalid') === 'true', foot: e.nextElementSibling === document.querySelector('form.gh-form .gh-cta'), side: document.scrollingElement.scrollWidth > innerWidth }; }); };
    const steps = [['gh-first_name', 'Please add your first and last name.', () => page.fill('#gh-first_name', 'Seed')], ['gh-last_name', 'Please add your first and last name.', () => page.fill('#gh-last_name', 'Test')],
      ['gh-email', 'Please add a working email, so your confirmation reaches you.', () => page.fill('#gh-email', EMAIL)], ['gh-phone', 'Please add a mobile number we can reach you on.', () => page.fill('#gh-phone', '706 555 0100')],
      ['gh-guests', 'Please choose how many guests are coming, up to 6.', () => page.selectOption('#gh-guests', '2')]];
    for (const [id, words, fix] of steps) {
      const s = await press();
      check(s.text === words && s.n === 1 && s.at === id && s.gap >= 0 && s.gap <= 20 && s.seen && s.tied && !s.side, width + ' px, ' + id.slice(3) + ': "' + s.text + '" stands ' + s.gap + ' px under its box, both in view above a keyboard');
      await fix(); const e = await page.evaluate((i) => { const n = document.getElementById(i); return [document.getElementById('gh-error').textContent, n.hasAttribute('aria-invalid'), n.hasAttribute('aria-describedby')].join(); }, id);
      check(e === ',false,false', width + ' px, ' + id.slice(3) + ': filled, the line is gone');
    }
    let s = await press(); check(s.at === 'gh-agree' && s.text === 'Please tick the box to accept the stay agreement.' && s.foot, width + ' px, the tick: its line by the button, as before');
    await page.check('#gh-agree'); s = await press(); check(s.at === 'gh-typed_name' && s.text === 'Please type your full name to sign the agreement.' && s.foot, width + ' px, the signature: its line by the button, as before');
    await page.fill('#gh-typed_name', 'Seed Test'); await page.click('#gatehouse form.gh-form button[type=submit]');
    check(await until(() => checkouts.length === 1) && await until(() => page.evaluate(() => { const e = document.getElementById('gh-error'); return e.textContent && e.nextElementSibling === document.querySelector('form.gh-form .gh-cta') && !document.querySelector('[aria-invalid]'); })), width + ' px, all filled: the checkout is asked for, once; what the booking server answers stands by the button');
    await ctx.close();
  }

  console.log('the engine refuses the pay steps (before its deploy): checkout still opens');
  {
    const { ctx, page, beacons, checkouts, refusedLines } = await open('pay-refused', AGREEMENT_TEXT, { quote: stayQuote, refusePay: true });
    await page.goto(BASE + '/book?checkIn=' + WITHIN_IN + '&checkOut=' + WITHIN_OUT);
    await page.waitForSelector('#gatehouse button.gh-cta', { timeout: 10000 });
    await page.tap('#gatehouse button.gh-cta');
    await page.waitForSelector('#gatehouse form.gh-form', { timeout: 5000 });
    await page.tap('#gh-phone');
    check(await until(() => beacons.some((b) => b.step === 'pay_field_touched')), 'a tap into a field, nothing typed: pay_field_touched sent (refused)');
    await page.tap('#gatehouse form.gh-form button[type=submit]');
    check(await until(() => beacons.some((b) => b.step === 'pay_stopped')), 'a stop sent, and refused with a 400');
    const msg = await page.textContent('#gh-error');
    check(msg === 'Please add your first and last name.', 'the guest still reads the check\'s own words');
    await page.fill('#gh-first_name', 'Seed'); await page.fill('#gh-last_name', 'Test'); await page.fill('#gh-email', EMAIL);
    await page.fill('#gh-phone', '706 555 0100'); await page.selectOption('#gh-guests', '2');
    await page.check('#gh-agree'); await page.fill('#gh-typed_name', 'Seed Test');
    await page.tap('#gatehouse form.gh-form button[type=submit]');
    check(await until(() => checkouts.length === 1), 'every check met: the checkout is asked for, as before');
    check(await until(() => refusedLines.length > 0) || beacons.some((b) => b.step === 'pay_field_touched'), 'the refused beacons were sent (' + refusedLines.length + ' 400 lines from Chrome, kept apart)');
    await ctx.close();
  }


  // The request to book (loxley-rescue GATEHOUSE-SPEC 20, 2026-11-02): a check-in inside the
  // engine's lead time reads "request" on the calendar; its quote carries request {answer_hours,
  // lead_hours}. The card says plainly it is a request, authorized and not charged, answered
  // within the engine's hours; the checkout says request: true; the return page pushes no purchase.
  console.log('the request to book: inside the lead time, authorized, not charged');
  {
    const RQ_IN = day(1), RQ_OUT = day(3);
    const nights = { nights: NIGHTS.nights.map((n) => (n.night === RQ_IN ? Object.assign({}, n, { request: true }) : n)) };
    const rq = (ci) => { const q = stayQuote(ci); q.modes = ['full']; q.summary = { full: { today_cents: 98765, balance_cents: 0, balance_on: null, change_until: null } };
      q.request = { answer_hours: 4, floor_hours: 24, lead_hours: 48 }; q.extend = null; return q; };
    const { ctx, page, checkouts } = await open('request', AGREEMENT_TEXT, { quote: rq, nights });
    await page.goto(BASE + '/book?checkIn=' + RQ_IN + '&checkOut=' + RQ_OUT);
    await page.waitForSelector('#gatehouse button.gh-cta', { timeout: 10000 });
    const card = await page.evaluate(() => ({ cta: document.querySelector('#gatehouse button.gh-cta').textContent,
      words: (document.querySelector('.gh-request') || {}).textContent || '', text: document.querySelector('.gh-summary').textContent,
      marker: !!document.querySelector('#gh-marker-email') }));
    check(/^Request for \$987\.65$/.test(card.cta), 'the button reads "' + card.cta + '"');
    check(/so this is a request to book/.test(card.words) && /authorized for \$987\.65 but not charged/.test(card.words) && /We answer within 4 hours/.test(card.words)
      && /nothing is charged/.test(card.words), 'the card says plainly: a request, authorized not charged, answered within 4 hours');
    check(!/Paid in full today/.test(card.text), 'no "Paid in full today." on a request');
    check(!card.marker, 'no trail marker on a request (the engine refuses one inside the lead)');
    await page.click('#gatehouse button.gh-cta');
    await page.waitForSelector('#gatehouse form.gh-form', { timeout: 5000 });
    const pay = await page.evaluate(() => ({ dt: [...document.querySelectorAll('.gh-booking dt')].map((n) => n.textContent),
      fine: (document.querySelector('.gh-booking .gh-request') || {}).textContent || '', btn: document.querySelector('form.gh-form button[type=submit]').textContent }));
    check(pay.dt.includes('Authorized today, not charged') && !pay.dt.includes('Due today'), 'the summary: "Authorized today, not charged", never "Due today"');
    check(/not charged/.test(pay.fine), 'the summary repeats the request in words');
    check(/^Continue to request · \$987\.65 authorized$/.test(pay.btn), 'the pay button reads "' + pay.btn + '"');
    await page.fill('#gh-first_name', 'Seed'); await page.fill('#gh-last_name', 'Test'); await page.fill('#gh-email', EMAIL);
    await page.fill('#gh-phone', '706 555 0100'); await page.selectOption('#gh-guests', '2');
    await page.check('#gh-agree'); await page.fill('#gh-typed_name', 'Seed Test');
    await page.click('#gatehouse form.gh-form button[type=submit]');
    check(await until(() => checkouts.length === 1), 'the checkout is asked for');
    check((checkouts[0] || {}).request === true && (checkouts[0] || {}).mode === 'full', 'it says request: true, mode full');
    await shot(page, 'request-pay.png');
    await ctx.close();
  }
  {
    const stay = { kind: 'request', status: 'held', check_in: day(1), check_out: day(3), total_cents: 98765, guests: 2, dogs: 0, manage_token: '',
      payments: [{ kind: 'full', label: '', display_label: '', amount_cents: 98765, due_on: null, status: 'authorized' }],
      request: { status: 'waiting', answer_by: new Date(Date.now() + 4 * 3600e3).toISOString(), answer_hours: 4 } };
    const { ctx, page } = await open('request-booked', AGREEMENT_TEXT, { booked: stay });
    await page.goto(BASE + '/booked?session_id=cs_test_check');
    await page.waitForFunction(() => /request/i.test((document.getElementById('gh-title') || {}).textContent || ''), null, { timeout: 10000 });
    const v = await page.evaluate(() => ({ h1: document.getElementById('gh-title').textContent, text: document.getElementById('gatehouse-stay').textContent,
      dl: (window.dataLayer || []).map((x) => x && x.event).filter(Boolean), manage: !!document.querySelector('a[href^="/manage"]'),
      add: (() => { const n = document.getElementById('add'); return n ? n.getBoundingClientRect().height : -1; })() }));
    check(v.h1 === 'Your request is in.', 'the return page: "' + v.h1 + '"');
    check(/Nothing is charged\./.test(v.text) && /We answer within 4 hours\./.test(v.text) && /Authorized, not charged/.test(v.text), 'it says nothing is charged and we answer within 4 hours');
    check(!v.dl.includes('purchase') && v.dl.includes('gh_requested'), 'no purchase pushed (the booking tag fires on any purchase); gh_requested instead (' + v.dl.join(', ') + ')');
    check(!v.manage && !/You're booked/.test(v.text), 'no manage link and no "You\'re booked" while it waits');
    check(v.add === 0, 'the fixed "Reply to your confirmation email" section is not shown while it waits (height ' + v.add + ')');
    await shot(page, 'request-booked.png');
    await ctx.close();
  }

  await browser.close();
  srv.close();
  check(errors.length === 0, 'no script errors' + (errors.length ? ': ' + errors.join(' | ') : ''));
  console.log('\n' + passes + ' passed, ' + failures + ' failed');
  process.exit(failures ? 1 : 0);
}

main().catch((e) => { console.error(e); process.exit(2); });
