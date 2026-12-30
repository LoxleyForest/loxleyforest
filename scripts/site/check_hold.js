#!/usr/bin/env node
/* Checks the staged $750 hold, 30% retainer and text opt-in box (scripts/site/checkout_hold.py, js/offer.js) in a
   real browser, on local copies of the site, in both states of the switch. Branch dark/checkout-hold.

   Run from the repo:  node scripts/site/check_hold.js        (SHOTS=dir to save screenshots)
   Needs playwright-core (scripts/logo/node_modules, or the main worktree's, or PLAYWRIGHT_CORE) and the Chromium at
   ~/.cache/ms-playwright/chromium-1243. Nothing leaves this machine: the engine is answered here in made-up
   shapes with made-up people; Stripe is a stub; everything else is refused.

   It proves:
   THE WORDS: every sentence in counsel_hold.json is in Counsel's memo to the letter (chief docs/briefs/
     2026-12-21-counsel-deposit-texts-alcohol.md); the hold screen's two are the agreement paragraph's sentences 1
     and 2, the retainer screen's its 3 and 4; the numbers they name are the numbers the page checks the engine
     against; and, the day the Forge's staged agreement exists, that it carries the same paragraph.
   OFF, as committed: every built page is main's; the live flow is today's ("Half today", no box); and if the
     engine ever sends staged terms to a page with no approved words, the page shows only its "Questions?" line.
   ON (a preview copy, LF_PREVIEW_HOLD=1): without staged terms from the engine, today's screens exactly; with
     them, the hold step prints Counsel's hold pair, the retainer step the label and his retainer pair, with the
     engine's own amounts, the pay button the engine's own figure; other numbers from the engine close the page.
   THE BOX (Twilio): empty when the page opens, in every place it stands; not required (a couple signs and pays
     without it, and the post says false); not tied to the agreement (ticking it signs nothing, and the
     agreement's tick does not tick it); never ticked by script; its words and both links are Counsel's; Version
     B's second box is nowhere while its switch is off; /privacy and /terms carry Counsel's paragraphs. */
'use strict';
const http = require('http'), fs = require('fs'), path = require('path'), os = require('os');
const { execFileSync, spawnSync } = require('child_process');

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
const C = JSON.parse(fs.readFileSync(path.join(__dirname, 'counsel_hold.json'), 'utf8'));
// THE HOLD LINE IS HIS PICK (checkout_hold.py HOLD_LINES): the standing one, or Counsel's alternative. This check runs
// for the standing line by default and for the alternative with LF_PREVIEW_HOLD_LINE=alt; the page must print the one picked.
const HOLD_PICK = process.env.LF_PREVIEW_HOLD_LINE === 'alt' ? 'alt' : 'standing';
const HOLD_SCREEN = HOLD_PICK === 'alt' ? C.hold_screen_alt : C.hold_screen;
const N = C.numbers;
const MEMOS = ['2026-12-21-counsel-gift-wording-and-retainer.md', '2026-12-21-counsel-deposit-texts-alcohol.md', '2026-12-21-counsel-thirty-day-sentence.md', '2026-12-22-writer-checkout-screen-lines.md'].map((n) => path.join(ROOT, '..', 'chief', 'docs', 'briefs', n));

let passes = 0, failures = 0;
function check(ok, what) { if (ok) { passes++; console.log('  ok   ' + what); } else { failures++; console.log('  FAIL ' + what); } }
function note(what) { console.log('  note ' + what); }
const sh = (cmd, args, opts) => spawnSync(cmd, args, Object.assign({ encoding: 'utf8' }, opts || {}));
const money = (c) => '$' + (c / 100).toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
const visibleText = (h) => h.split('<body')[1].replace(/<(script|style|noscript)\b[\s\S]*?<\/\1>/g, ' ').replace(/<[^>]+>/g, ' ')
  .replace(/&amp;/g, '&').replace(/&#x27;|&#39;/g, "'").replace(/&middot;/g, '·').replace(/\s+/g, ' ');

function serve(root) {
  const srv = http.createServer((req, res) => {
    let p = decodeURIComponent(req.url.split(/[?#]/)[0]);
    if (p === '/') p = '/index.html';
    if (p === '/elopement/offer') p = '/elopement-offer.html';
    let f = path.join(root, p);
    if (!path.extname(f) && fs.existsSync(f + '.html')) f += '.html';
    fs.readFile(f, (err, data) => {
      if (err) { res.writeHead(404, { 'Content-Type': 'text/html' }); return res.end('<!doctype html><title>404</title>'); }
      res.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); res.end(data);
    });
  });
  return new Promise((ok) => srv.listen(0, '127.0.0.1', () => ok(srv)));
}

// ---- the engine's shapes, made up
const TOKEN = 'tok-hold-AbC123xyz789', INVITE = 'inv-hold-AbC123xyz789', GREETING = 'Ana and Luis';
const TERMS = { deposit_pct: N.deposit_pct, hold_cents: N.hold_cents, hold_hours: N.hold_hours };
const AGREEMENT = { text: '# Elopement Hosting Agreement\n\nA made-up paragraph.\n', version: 'v-hold', choices: [] };
function offer(over) {
  return Object.assign({ status: 'open', package: { key: 'the-vow', name: 'The Canopy Vow', includes: ['A made-up line'] },
    check_in: '2027-05-14', check_out: '2027-05-16', nights: 2, greeting: GREETING, extras: [], party: 2,
    lines: [{ label: 'The Canopy Vow', cents: 495000 }, { label: 'Taxes', cents: 80200 }], total_cents: 575200, modes: ['deposit', 'full'],
    retainer_cents: 148500, balance_cents: 426700, balance_due: '2027-04-14', due_today_cents: 73500,
    check_in_time: '3:00 p.m.', clearing: false, agreement: AGREEMENT, sms: { phone_on_file: false } }, over || {});
}
function invitation(over) {
  return Object.assign({ package: { key: 'the-vow', name: 'The Canopy Vow', includes: ['A made-up line'] },
    check_in: '2027-05-14', check_out: '2027-05-16', nights: 2, party: 2, extras: [], days: [],
    lines: [{ label: 'The Canopy Vow', cents: 495000 }, { label: 'Taxes', cents: 80200 }], total_cents: 575200, modes: ['deposit', 'full'],
    retainer_cents: 148500, balance_cents: 426700, balance_due: '2027-04-14', check_in_time: '3:00 p.m.', open_dates: [],
    hold: { mode: 'hold', hours: 48, until: null } }, over || {});
}
const merged = (sentences) => sentences.join(' ');
const calm = (c) => (c % 100 === 0 ? money(c).replace(/\.00$/, '') : money(c));   // the page's printer on a staged screen: ".00" off only when the cents are zero   // Counsel's second pairs carry no amount: they are printed as written

async function main() {
  // ------------------------------------------------------------------ the words
  console.log('THE WORDS: Counsel\'s, to the letter');
  if (MEMOS.every((m) => fs.existsSync(m))) {
    const second = fs.readFileSync(MEMOS[0], 'utf8'), first = fs.readFileSync(MEMOS[1], 'utf8');
    // The money words (the paragraph, the hold screen, the two retainer pairs, the three lines) have moved past every memo since Dec 22: the Forge's staged blocks below are their one witness, byte for byte.
    const rest = [C.retainer_label, C.sms_a_box, C.sms_a_disclosure, C.sms_b_box, C.sms_b_disclosure, C.privacy, C.terms];
    const missing = rest.filter((s) => first.indexOf(s) < 0);
    check(missing.length === 0, 'the label, the text box\'s words (A and B) and the privacy and terms paragraphs are in Counsel\'s first memo letter for letter' + (missing.length ? ': NOT ' + missing[0].slice(0, 60) : ''));
  } else note('Counsel\'s memos are not on this machine; the copy in counsel_hold.json stands unchecked against them');
  check(C.hold_screen.length === 3 && /^We hold \$750 on your card to keep your dates for 48 hours\.$/.test(C.hold_screen[0]) && /the \$750 goes toward it\.$/.test(C.hold_screen[1]) && /at 48 hours, we release the hold and the dates\.$/.test(C.hold_screen[2]),
    'the hold screen is Counsel\'s three sentences of Dec 22: the hold, nothing charged until they sign and pay the retainer with the $750 toward it, the release at 48 hours');
  check(C.retainer_screen.length === 2 && C.retainer_screen_inside_30.length === 2 && /^Your \$750 becomes part of your non-refundable retainer, 30% of the package price before taxes and fees\.$/.test(C.retainer_screen[0]) && /is your non-refundable retainer\.$/.test(C.retainer_screen_inside_30[1]),
    'each retainer screen is a pair: the $750 applied, 30% of the package price before taxes and fees named as the non-refundable part');
  check(C.retainer_label === 'Retainer deposit (non-refundable)', 'the label is "Retainer deposit (non-refundable)"');
  {
    const chief = path.join(ROOT, '..', 'chief', 'docs', 'log.md');
    if (fs.existsSync(chief)) check(fs.readFileSync(chief, 'utf8').indexOf('"' + C.opening_hold + '"') >= 0, 'the opening\'s new last sentence is the Writer\'s as the Chief recorded it, letter for letter');
    else note('the Chief\'s log is not on this machine; the opening\'s sentence stands unchecked against it');
    const own = /'opening': \(([\s\S]*?)\),\n/.exec(fs.readFileSync(path.join(__dirname, 'pages', 'offer.py'), 'utf8'));
    const live = own ? own[1].split('\n').map((l) => l.trim().replace(/^'|'$/g, '')).join('').replace(/\\'/g, "'") : '';
    check(live.slice(-C.opening_was.length) === C.opening_was, 'the page\'s live opening still ends with the sentence this one replaces ("' + C.opening_was + '")');
  }
  check(!/nothing is charged today/i.test(JSON.stringify(C)) && !/nothing is charged today/i.test(fs.readFileSync(path.join(__dirname, 'checkout_hold.py'), 'utf8').split('POLISH_WORDS = {')[1].split('}')[0]),
    'no staged word says "Nothing is charged today" (Counsel, Dec 22: false for a couple who signs the same day)');
  const all3 = [C.agreement_paragraph, C.hold_screen.join(' '), C.retainer_screen.join(' '), C.retainer_screen_inside_30.join(' '), C.day_page, C.day_page_inside_30].join(' ');
  check(!/\$\d/.test(all3.replace(/\$750/g, '')) && all3.indexOf(N.hold_hours + ' hours') > 0 && all3.indexOf(N.deposit_pct + '% of') > 0 && /thirty days before you arrive/.test(all3) && N.hold_cents === 75000 && N.balance_days_before === 30,
    'the only numbers the sentences name are $750, 48 hours, 30% and thirty days: the ones the page checks the engine against');
  // The Forge's staged agreement (loxley-rescue dark/ladder-2027, pushed or still only on this machine): Counsel's
  // paragraph between its payment markers, compared to the letter.
  const RESCUE = path.join(ROOT, '..', 'loxley-rescue'), AG = 'canon/agreements/PROPOSED-elopement-hosting-2027-payment.md';
  // (No fetch here: nothing is run in the Forge's checkout but `git show` of the refs as they stand; its ask of 2026-12-23.)
  let forge = null, ref = null;
  for (const r of ['origin/dark/refund-words', 'origin/dark/hold-alt', 'origin/dark/checkout-2027', 'origin/dark/ladder-2027', 'dark/ladder-2027']) {
    const g = sh('git', ['-C', RESCUE, 'show', r + ':' + AG]);
    if (g.status === 0) { forge = g.stdout; ref = r; break; }
  }
  if (forge) {
    const m = /<!-- payment:begin -->\n([\s\S]*?)\n<!-- payment:end -->/.exec(forge);
    const theirs = m ? m[1].trim() : '';
    const at = sh('git', ['-C', RESCUE, 'rev-parse', '--short', ref]).stdout.trim();
    if (theirs === C.agreement_paragraph) check(true, 'THE FORGE\'S STAGED AGREEMENT (' + ref + ' at ' + at + ', ' + AG + '): its payment paragraph equals the one here to the letter (Counsel\'s card sentences of Dec 22)');
    else if (theirs === C.agreement_paragraph_previous) check(false, 'THE FORGE\'S RESTAGE IS NOT ON ' + ref + ' YET (at ' + at + '): its payment paragraph is still the one staged on Dec 21. Do not commit or call a hash final until it is pushed.');
    else check(false, 'the Forge\'s staged payment paragraph (' + ref + ' at ' + at + ') is neither Counsel\'s card-sentence draft nor the one before it: settle it with the Chief before either side moves');
    // The Forge's restage of 2026-12-21 gives the two screens their own marked blocks (hold-screen, retainer-screen).
    for (const [name, mine] of [['hold-screen', C.hold_screen.join(' ')]].concat(C.hold_screen_alt ? [['hold-screen-alt', C.hold_screen_alt.join(' ')]] : []).concat([ ['retainer-screen', C.retainer_screen.join(' ')], ['retainer-screen-inside-30', C.retainer_screen_inside_30.join(' ')], ['day-page', C.day_page], ['day-page-inside-30', C.day_page_inside_30], ['retainer-screen-inside-30-parity', C.retainer_screen_inside_30_parity.join(' ')], ['day-page-inside-30-parity', C.day_page_inside_30_parity]])) {
      const b = new RegExp('<!-- ' + name + ':begin -->\\n([\\s\\S]*?)\\n<!-- ' + name + ':end -->').exec(forge);
      if (b) check(b[1].trim() === mine, 'and its ' + name + ' block equals the pair printed here to the letter');
      else note('the Forge\'s staged agreement (' + ref + ' at ' + at + ') has no ' + name + ' block yet; the screen\'s pair is compared with it the day it has');
    }
    // The three screen lines, each a marked block named for the engine's code, in the Forge's second staged file.
    const LINES = 'canon/agreements/PROPOSED-checkout-2027-screen-lines.md', lf = sh('git', ['-C', RESCUE, 'show', ref + ':' + LINES]);
    for (const [name, mine] of [['payment_unanswered', C.line_payment_unanswered], ['card_declined', C.line_card_declined], ['rest_page_open', C.line_rest_page_open]]) {
      const b = lf.status === 0 ? new RegExp('<!-- ' + name + ':begin -->\\n([\\s\\S]*?)\\n<!-- ' + name + ':end -->').exec(lf.stdout) : null;
      check(!!b && b[1] === mine, 'the screen line for ' + name + ' equals the Forge\'s block in ' + LINES + ' to the byte' + (b ? '' : ' (NOT ON ' + ref + ' YET)'));
    }
    // Counsel's line over the payment paragraph: the Forge's block payment-as-of-today, where its branch carries it.
    let lab = null, labRef = null;
    for (const r of ['origin/dark/ladder-2027', 'origin/dark/checkout-2027', 'dark/checkout-2027-inv']) {
      const g = sh('git', ['-C', RESCUE, 'show', r + ':' + AG]);
      const b = g.status === 0 ? /<!-- payment-as-of-today:begin -->\n([\s\S]*?)\n<!-- payment-as-of-today:end -->/.exec(g.stdout) : null;
      if (b) { lab = b[1]; labRef = r; break; }
    }
    if (lab === null) note('the Forge\'s block payment-as-of-today is on none of its branches this machine can read; the label here stands unchecked against it');
    else {
      check(lab === C.payment_label, 'the payment paragraph\'s label equals the Forge\'s block payment-as-of-today to the byte (' + labRef + ')' + (/^origin\//.test(labRef) ? '' : ' :: READ FROM A LOCAL BRANCH, NOT YET ON ORIGIN: do not call this hash final'));
      const hb = /<!-- payment-if-signed-after:begin -->\n([\s\S]*?)\n<!-- payment-if-signed-after:end -->/.exec(sh('git', ['-C', RESCUE, 'show', labRef + ':' + AG]).stdout);
      check(!!hb && hb[1] === C.payment_later_heading && C.payment_later_heading.split('{{date}}').length === 2, 'the second piece\'s heading equals the Forge\'s block payment-if-signed-after to the byte, with one {{date}} in it');
    }
    const sheet = sh('git', ['-C', RESCUE, 'show', ref + ':gatehouse/ladder_2027.json']);
    if (sheet.status === 0) {
      const co = JSON.parse(sheet.stdout).checkout || {};
      check(co.hold_cents === N.hold_cents && co.hold_hours === N.hold_hours && co.retainer_pct === N.deposit_pct && co.balance_days_before === N.balance_days_before,
        'and the Forge\'s staged sheet holds the same four numbers ($' + co.hold_cents / 100 + ', ' + co.hold_hours + ' hours, ' + co.retainer_pct + '%, ' + co.balance_days_before + ' days)');
    }
  } else note('the Forge\'s staged agreement is not on loxley-rescue dark/ladder-2027 yet; these sentences are compared with it the day it is');
  const py = (code) => sh('python3', ['-c', 'import sys; sys.path.insert(0, "scripts/site"); import checkout_hold as H; ' + code], { cwd: ROOT, env: Object.assign({}, process.env, { LF_PREVIEW_HOLD: '' }) }).stdout.trim();
  const HASH = py('print(H.sha256())');
  check(py('print(H.APPROVED_SHA256 is None and not H.on() and H.SMS_B is False)') === 'True', 'the switch is off as committed: no approved hash, no preview flag, Version B off');
  const pageFile = path.join(ROOT, 'docs', 'briefs', '2026-12-21-checkout-hold-hash-page.md');
  // Since the checkout is live (2026-12-28) the two pages are the record of what he read, and each names the branch he
  // read it from. That one name is taken from the page itself; every other letter must be the one the words make today.
  const asMade = (file, pick) => { const m = /^Branch (dark\/checkout-[a-z-]+)\. Nothing here is live\./m.exec(fs.readFileSync(file, 'utf8')); return m ? py('H.branch = lambda: "' + m[1] + '"; sys.stdout.write(H.hash_page("' + pick + '"))') : null; };
  check(fs.existsSync(pageFile) && fs.readFileSync(pageFile, 'utf8').trim() === asMade(pageFile, 'standing'), 'the hash page on disk is the one the words make (hash ' + HASH.slice(0, 12) + '...)');
  // Each choice of hold line has its page: the standing one above, and Counsel's alternative here, with its own hash.
  const altFile = path.join(ROOT, 'docs', 'briefs', '2026-12-24-checkout-hold-alt-line-hash-page.md');
  if (C.hold_screen_alt) {
    const ALT = py('print(H.sha256_for("alt"))');
    check(fs.existsSync(altFile) && fs.readFileSync(altFile, 'utf8').trim() === asMade(altFile, 'alt') && fs.readFileSync(altFile, 'utf8').indexOf(ALT) >= 0, 'the alternative hold line\'s hash page on disk is the one its words make (hash ' + ALT.slice(0, 12) + '...)');
    const feet = [[pageFile, HASH], [altFile, ALT]].map(([f, h]) => { const x = fs.readFileSync(f, 'utf8'); return x.split('`' + h + '`').length - 1 >= 1 && new RegExp('The hash, again: ' + h + '\\s*$').test(x) && x.indexOf('The hash, again: ' + (h === HASH ? ALT : HASH)) < 0; });
    check(feet[0] && feet[1], 'each hash page opens AND closes on its own hash, never the other choice\'s (a fault the Chief found on 2026-12-25: the alternative\'s page closed on the standing hash)');
    const br = sh('git', ['rev-parse', '--abbrev-ref', 'HEAD'], { cwd: ROOT }).stdout.trim();
    check(!/^dark\/checkout-/.test(br) || [pageFile, altFile].every((f) => fs.readFileSync(f, 'utf8').indexOf('Branch ' + br + '. Nothing here is live.') >= 0), 'each hash page names the branch it sits on (' + br + ')');
    check(ALT !== HASH && py('print(H.sha256_for("standing") == H.sha256() and H.HOLD_LINE == "standing")') === 'True', 'as committed the standing line is the one built, and the two choices have two hashes');
    check(C.hold_screen.length === 3 && C.hold_screen_alt.length === 3 && C.hold_screen[0] === C.hold_screen_alt[0] && C.hold_screen[2] === C.hold_screen_alt[2] && C.hold_screen[1] !== C.hold_screen_alt[1], 'the two lines differ in their second sentence and in nothing else: "' + C.hold_screen_alt[1] + '"');
  }

  // ------------------------------------------------------------------ off
  console.log('OFF, as committed');
  const b = sh('python3', ['scripts/site/build_v2.py'], { cwd: ROOT, env: Object.assign({}, process.env, { LF_PREVIEW_HOLD: '' }) });
  check(b.status === 0, 'the build runs');
  let d = sh('git', ['status', '--porcelain', '--', '*.html', 'css', 'sitemap.xml', 'llms.txt', 'private'], { cwd: ROOT }).stdout.trim();
  check(d === '', 'a rebuild leaves every built file as committed' + (d ? ': ' + d : ''));
  d = sh('git', ['diff', '--stat', 'main', '--', ':/*.html', ':!private', 'css', 'sitemap.xml', 'llms.txt', 'robots.txt', 'netlify.toml', 'images'], { cwd: ROOT }).stdout.trim();
  check(d === '', 'every page, stylesheet and picture is main\'s byte for byte' + (d ? ': ' + d : ''));
  // The private demo of the Invitation carries js/offer.js inside its own two files, so they move with the script and
  // with nothing else: with the script's own lines taken out, they are main's.
  const demo = sh('git', ['diff', 'main', '--', 'private'], { cwd: ROOT }).stdout.split('\n').filter((l) => /^[+-](?![+-])/.test(l)).map((l) => l.slice(1));
  const script = sh('git', ['diff', 'main', '--', 'js/offer.js'], { cwd: ROOT }).stdout.split('\n').filter((l) => /^[+-](?![+-])/.test(l)).map((l) => l.slice(1).trim());
  const stray = demo.filter((l) => l.trim() && script.indexOf(l.trim()) < 0);
  check(stray.length === 0, 'the private Invitation demo (two files that carry js/offer.js inside them) differs from main by the script\'s own lines and nothing else' + (stray.length ? ': ' + stray[0].slice(0, 80) : ''));
  d = sh('git', ['diff', '--stat', 'main', '--', 'js'], { cwd: ROOT }).stdout.trim().split('\n').filter((l) => /\|/.test(l)).map((l) => l.split('|')[0].trim());
  // The checkout's script is on main now, so on main nothing differs; on a branch js/offer.js alone may.
  check(d.every((f) => f === 'js/offer.js'), 'no script but js/offer.js differs from main' + (d.length ? ': ' + d.join(', ') : ' (none does here)') + ' (the private offer page\'s; scripts/site/check_offer.js proves it as before)');

  // ------------------------------------------------------------------ the preview copy
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'lf-hold-'));
  const copy = path.join(tmp, 'site');
  // THE FIRST TEXT BOX: held back as shipped (checkout_hold.SMS_A false). This check proves BOTH states, none dropped:
  //   node check_hold.js            the box as shipped: every row that needed the box now needs its ABSENCE
  //   SMS=on node check_hold.js     the box drawn in the private copy (LF_PREVIEW_SMS=1): every box row as before
  const BOX = process.env.SMS === 'on' || py('print(H.SMS_A)') === 'True';
  console.log('THE TEXT BOX in this run: ' + (BOX ? 'DRAWN' : 'HELD BACK (as shipped): each box row requires its absence'));
  const pc = sh('sh', [path.join(__dirname, 'preview_copy.sh'), copy, 'LF_PREVIEW_HOLD=1'].concat(HOLD_PICK === 'alt' ? ['LF_PREVIEW_HOLD_LINE=alt'] : []).concat(BOX ? ['LF_PREVIEW_SMS=1'] : []));
  check(pc.status === 0, 'the preview copy builds (LF_PREVIEW_HOLD=1)' + (pc.status ? ': ' + (pc.stdout + pc.stderr).slice(-300) : ''));
  if (pc.status !== 0) { console.log('\n' + passes + ' passed, ' + (failures) + ' failed'); process.exit(1); }
  const readOn = (n) => fs.readFileSync(path.join(copy, n), 'utf8');

  console.log('ON: the pages as built');
  const changed = fs.readdirSync(copy).filter((f) => f.endsWith('.html') && fs.existsSync(path.join(ROOT, f)) && readOn(f) !== fs.readFileSync(path.join(ROOT, f), 'utf8')).sort();
  const landing = changed.filter((f) => !['book.html', 'elopements.html', 'elopement-offer.html', 'your-day.html', 'privacy.html', 'terms.html'].includes(f));
  // With the box held back, the inquiry forms do not change at all: only the pages that carry the checkout's own words do.
  const FORMS = ['elopements.html', 'book.html'];
  const everyPage = fs.readdirSync(copy).filter((f) => f.endsWith('.html'));
  const boxAnywhere = everyPage.filter((f) => /name="sms_opt_in"|class="lf-sms"|name="sms_phone"/.test(readOn(f)) || visibleText(readOn(f)).indexOf(C.sms_a_box) >= 0 || visibleText(readOn(f)).indexOf(C.sms_a_disclosure) >= 0);
  // /privacy: Counsel's text-message paragraph went LIVE on 2026-12-28 with the unified privacy page (privacy_pixel.py, his
  // hash 95b7c64c), ahead of this switch. So this switch no longer changes /privacy: the page must carry the paragraph
  // exactly once with the switch on AND as committed, and be the same page in both. On a tree where the paragraph is not
  // yet live, the old rule holds: the switch must change /privacy and put the paragraph there once.
  const PTXT = py('print(H.WORDS["privacy"])').trim();
  const count = (t) => t.split(PTXT).length - 1;
  const privLive = count(fs.readFileSync(path.join(ROOT, 'privacy.html'), 'utf8')) === 1;
  const must = (BOX ? ['book.html', 'elopements.html'] : []).concat(['elopement-offer.html', 'your-day.html', 'terms.html']).concat(privLive ? [] : ['privacy.html']);
  if (!BOX) {
    check(boxAnywhere.length === 0, 'THE BOX HELD BACK: on no page of the built site is there a text box, its words, its fine print or a mobile number field (' + everyPage.length + ' pages read)' + (boxAnywhere.length ? ': ' + boxAnywhere.join(', ') : ''));
    const stray = changed.filter((f) => !must.includes(f));
    check(must.every((f) => changed.includes(f)) && stray.length === 0, 'THE BOX HELD BACK: the switch changes exactly the offer page, /your-day and /terms' + (privLive ? '' : ', /privacy') + '; no inquiry form\'s page changes by a byte, since only the box changed them (changed: ' + changed.join(', ') + ')');
  }
  if (BOX) check(must.every((f) => changed.includes(f)) && changed.includes('privacy.html') === !privLive
    && landing.every((f) => /class="lf-sms"/.test(readOn(f))), 'the switch changes the two forms\' pages, the offer page, /your-day, /terms' + (privLive ? '' : ', /privacy') + ', and the ' + landing.length + ' landing pages that lift a form; no other page');
  check(PTXT.length > 60 && count(readOn('privacy.html')) === 1, '/privacy carries Counsel\'s text-message paragraph exactly once with the switch on' + (privLive ? ' (it is live already, since the unified privacy page; this switch leaves /privacy byte for byte as committed)' : ' (this switch puts it there)'));
  // The preview builds the picked hold line, so it prints that pick's hash: the standing one, or the alternative's.
  const PICKED = HOLD_PICK === 'alt' ? py('print(H.sha256_for("alt"))') : HASH;
  check(fs.readFileSync(path.join(copy, 'build.log'), 'utf8').indexOf('words sha256 ' + PICKED + ' (ON, preview') >= 0, 'the build prints the one hash, ' + PICKED + (HOLD_PICK === 'alt' ? ' (the alternative hold line\'s)' : ''));
  const pv = visibleText(readOn('privacy.html')), tv = visibleText(readOn('terms.html'));
  check(pv.indexOf(C.privacy) >= 0 && /do not share mobile numbers or text message consent with third parties or affiliates for marketing or promotional purposes/.test(pv),
    '/privacy carries Counsel\'s paragraph, with the sentence Twilio requires on mobile numbers and consent');
  check(tv.indexOf(C.terms) >= 0 && /<h2>Text Messages<\/h2>/.test(readOn('terms.html')), '/terms carries Counsel\'s paragraph under its heading');
  for (const f of ['elopements.html', 'book.html'].concat(landing)) {
    const h = readOn(f), boxes = h.match(/<input type="checkbox"[^>]*name="sms_opt_in"[^>]*>/g) || [];
    if (!BOX) { check(boxes.length === 0 && visibleText(h).indexOf(C.sms_a_box) < 0 && visibleText(h).indexOf(C.sms_a_disclosure) < 0 && !/name="sms_offers"/.test(h), '/' + f.replace('.html', '') + ': THE BOX HELD BACK: no box, none of its words, no second box'); continue; }
    const okBox = boxes.length === 1 && !/\bchecked\b|\brequired\b/.test(boxes[0]) && /value="yes"/.test(boxes[0]);
    const v = visibleText(h);
    check(okBox && v.indexOf(C.sms_a_box) >= 0 && v.indexOf(C.sms_a_disclosure) >= 0 && /<a href="\/privacy">Privacy<\/a> · <a href="\/terms">Terms<\/a>/.test(h) && !/name="sms_offers"/.test(h),
      '/' + f.replace('.html', '') + ': one box, empty, not required, Counsel\'s words and both links; no second box');
  }
  const d2 = C.sms_a_disclosure;
  check(/Loxley Forest/.test(d2) && /Message frequency varies/.test(d2) && /Message and data rates may apply/.test(d2) && /STOP/.test(d2) && /HELP/.test(d2) && /Not required to book/.test(d2),
    'the sign-up words name Loxley Forest, say how often, the rates line, STOP and HELP, and that it is not required');

  // ------------------------------------------------------------------ the browser
  const off = await serve(ROOT), on = await serve(copy);
  const browser = await chromium.launch({ executablePath: EXE });
  const errors = [];
  async function open(srv, engine, hash) {
    const base = 'http://127.0.0.1:' + srv.address().port;
    const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
    const rec = { checkouts: [], holds: [], offerHolds: [], offerReads: 0, booked: 0, mounts: 0 };
    await ctx.route('**/*', async (route) => {
      const req = route.request(), u = new URL(req.url());
      if (u.origin === base) return route.continue();
      if (/fonts\.(googleapis|gstatic)\.com$/.test(u.hostname)) return route.continue();
      if (u.hostname === 'book.loxleyforest.com') {
        const json = (o, s) => route.fulfill({ status: s || 200, contentType: 'application/json', headers: { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': 'Content-Type' }, body: JSON.stringify(o) });
        if (req.method() === 'OPTIONS') return json({});
        let body = {}; try { body = JSON.parse(req.postData() || '{}'); } catch (e) {}
        if (u.pathname === '/v1/funnel') return json({ ok: true });
        // engine.offers: one answer per read, the last one repeating (an offer read again after a hold or a refusal).
        if (u.pathname === '/v1/offer') { rec.offerReads++; const o = engine.offers ? engine.offers[Math.min(rec.offerReads, engine.offers.length) - 1] : engine.offer; return json(o || { error: 'not found' }, o ? 200 : 404); }
        if (u.pathname === '/v1/offer/hold') { rec.offerHolds.push(body); const a = engine.offerHold || { status: 404, body: { error: 'not found' } }; return json(a.body, a.status); }
        if (/^\/v1\/(your-day|ladder)\/dates$/.test(u.pathname)) return json({ package: 'x', dates: [{ check_in: '2027-02-12', check_out: '2027-02-14' }, { check_in: '2027-02-19', check_out: '2027-02-21' }] });
        if (u.pathname === '/v1/your-day') return json(engine.day || { error: 'not found' }, engine.day ? 200 : 404);
        if (u.pathname === '/v1/booked') { rec.booked++; return json(engine.booked || { error: 'not found' }, engine.booked ? 200 : 404); }
        if (u.pathname === '/v1/invitation') return json(engine.invite || { error: 'not found' }, engine.invite ? 200 : 404);
        if (u.pathname === '/v1/invitation/hold') { rec.holds.push(body); return json(engine.holdAnswer || { token: TOKEN }); }
        if (u.pathname === '/v1/offer/checkout') { rec.checkouts.push(body); const a = engine.checkout || { status: 200, body: { client_secret: 'cs_test_x' } }; return json(a.body, a.status); }
        return json({ error: 'not found' }, 404);
      }
      if (u.hostname === 'js.stripe.com') {
        rec.mounts++;
        return route.fulfill({ status: 200, contentType: 'text/javascript',
          body: 'window.Stripe=function(){return{initEmbeddedCheckout:function(){return Promise.resolve({mount:function(t){document.querySelector(t).textContent="stripe test mount"},destroy:function(){}})}}};' });
      }
      return route.fulfill({ status: 200, contentType: /\.js|gtm|gtag/.test(u.pathname) ? 'text/javascript' : 'text/plain', body: '' });
    });
    const page = await ctx.newPage();
    page.on('pageerror', (e) => errors.push(String(e)));
    await page.goto(base + '/elopement/offer#' + hash);
    await page.waitForFunction(() => { const b = document.querySelector('[data-eo-body]'), w = document.querySelector('[data-eo-wait]'); return (b && !b.hidden) || (w && !w.hidden && w.textContent.trim().length > 12); }, null, { timeout: 15000 }).catch(() => {});
    await page.waitForTimeout(300);
    return { ctx, page, rec };
  }
  const T = (page, sel) => page.evaluate((s) => { const n = document.querySelector(s); return n ? n.textContent.replace(/\s+/g, ' ').trim() : null; }, sel);
  const bodyText = (page) => page.evaluate(() => document.getElementById('eo').innerText.replace(/\s+/g, ' '));
  async function shot(page, name) { if (SHOTS) { fs.mkdirSync(SHOTS, { recursive: true }); await page.screenshot({ path: path.join(SHOTS, name + '.png'), fullPage: true }); } }
  const OFFER = '#offer='.slice(1) + TOKEN, INV = 'invite=' + INVITE + '&for=' + encodeURIComponent(GREETING);

  console.log('OFF: the live page');
  {
    const { ctx, page } = await open(off, { offer: offer({ due_today_cents: undefined, sms: undefined }) }, OFFER);
    const t = await bodyText(page);
    check(/Half today/.test(t) && !(await page.$('.lf-sms')) && t.indexOf('Retainer deposit') < 0, 'the engine as it is today: "Half today", no text box, no staged word');
    await ctx.close();
  }
  {
    const { ctx, page, rec } = await open(off, { offer: offer({ staged_terms: TERMS }) }, OFFER);
    const t = await bodyText(page);
    check(/Questions\? Call or text Mick/.test(t) && !/Half today|Retainer deposit|Sign and pay/.test(t) && rec.checkouts.length === 0,
      'the engine sends staged terms to a page with no approved words: only the "Questions?" line, never "Half today" beside a 30% amount');
    await ctx.close();
  }

  console.log('ON: the engine not yet switched (no staged terms)');
  {
    const { ctx, page } = await open(on, { offer: offer({ due_today_cents: undefined, sms: undefined }) }, OFFER);
    const t = await bodyText(page);
    check(/Half today/.test(t) && !(await page.$('.lf-sms')) && t.indexOf('Retainer deposit') < 0 && t.indexOf(HOLD_SCREEN[0]) < 0, 'today\'s screens exactly: "Half today", no box, none of Counsel\'s sentences');
    await ctx.close();
  }

  console.log('ON: the retainer step (a made offer, the engine sending staged terms)');
  {
    const o = offer({ staged_terms: TERMS });
    const { ctx, page, rec } = await open(on, { offer: o }, OFFER);
    check((await T(page, 'label[for="eo-way-deposit"] .eo-way__label')) === C.retainer_label, 'the way to pay is labelled "' + C.retainer_label + '"');
    const line = await T(page, 'label[for="eo-way-deposit"] .eo-way__line');
    check(line === merged(C.retainer_screen), 'under it, Counsel\'s retainer pair word for word: "' + (line || '').slice(0, 70) + '..."');
    check(!/\$\d/.test((line || '').replace(/\$750/g, '')), 'the pair names no amount but the $750: the page works out nothing');
    check((await T(page, '#eo-paybtn')) === 'Sign and pay ' + calm(o.due_today_cents), 'the pay button names the engine\'s own figure for today (' + calm(o.due_today_cents) + ', the rest of the retainer after the $750), not one worked out on the page');
    check(!/Half today/.test(await bodyText(page)), '"Half today" is nowhere');
    const box = await page.evaluate(() => { const i = document.getElementById('eo-sms_opt_in'); return i ? { checked: i.checked, required: i.required, inTick: !!i.closest('.gh-agree'), type: i.type } : null; });
    if (!BOX) {
      // THE BOX HELD BACK at the sign step: nothing of it on the screen, the mobile number field cannot open, and the
      // request the page sends when the couple signs says nothing about texts.
      check(box === null && !(await page.$('.lf-sms')) && !(await page.$('.eo-sms')) && !(await page.$('.lf-sms__phone')) && !(await page.$('#eo-sms-phone')) && !(await page.$('#eo-sms_offers')), 'THE BOX HELD BACK at the sign step: no box, no fine print, no mobile number field, no second box');
      check((await bodyText(page)).indexOf(C.sms_a_box) < 0 && (await bodyText(page)).indexOf('Mobile number') < 0 && (await bodyText(page)).indexOf('Reply STOP') < 0, 'and none of its words on the screen');
      await shot(page, 'retainer-step');
      await page.click('#eo-paybtn'); await page.waitForTimeout(300);
      check(rec.checkouts.length === 0 && /type your full name/i.test(await T(page, '#eo-error')), 'nothing typed: nothing is sent, the page asks for the name and the agreement\'s tick');
      await page.fill('#eo-name', 'Ana Example'); await page.check('#eo-tick');
      await page.click('#eo-paybtn'); await page.waitForTimeout(600);
      const sent0 = rec.checkouts[0] || {};
      check(rec.checkouts.length === 1 && !('sms_opt_in' in sent0) && !('sms_phone' in sent0) && !('sms_offers' in sent0) && sent0.accepted === true && sent0.mode === 'deposit', 'signed and paid: the post carries NO sms_opt_in, no number, no offers key');
      check((await T(page, '#eo-pay')) === 'stripe test mount', 'and the card step opens in place');
      await ctx.close();
    } else {
    check(box && box.type === 'checkbox' && box.checked === false && box.required === false && box.inTick === false, 'THE BOX: there, empty, not required, its own box apart from the agreement\'s');
    check((await T(page, '.eo-sms .lf-sms__box span')) === C.sms_a_box && (await T(page, '.eo-sms .lf-sms__fine')) === C.sms_a_disclosure
      && (await page.evaluate(() => Array.prototype.map.call(document.querySelectorAll('.eo-sms .lf-sms__fine a'), (a) => a.getAttribute('href')).join(','))) === '/privacy,/terms',
      'its words are Counsel\'s, with Privacy and Terms as links');
    check(!(await page.$('#eo-sms_offers')), 'no second box (Version B is off)');
    await shot(page, 'retainer-step');
    // tied to nothing: the box alone signs nothing
    await page.check('#eo-sms_opt_in');
    check((await page.evaluate(() => document.getElementById('eo-tick').checked)) === false, 'ticking the box does not tick the agreement');
    check((await page.evaluate(() => !document.querySelector('.lf-sms__phone').hidden)) && (await T(page, '.lf-sms__phone label')) === 'Mobile number', 'ticked, with no number on file: the mobile number field opens');
    await page.click('#eo-paybtn'); await page.waitForTimeout(300);
    check(rec.checkouts.length === 0 && /type your full name/i.test(await T(page, '#eo-error')), 'the box ticked and nothing else: nothing is sent, the page still asks for the name and the agreement\'s tick');
    await page.uncheck('#eo-sms_opt_in');
    await page.fill('#eo-name', 'Ana Example'); await page.check('#eo-tick');
    check((await page.evaluate(() => document.getElementById('eo-sms_opt_in').checked)) === false, 'the agreement\'s tick does not tick the box');
    await page.click('#eo-paybtn'); await page.waitForTimeout(600);
    const sent = rec.checkouts[0] || {};
    check(rec.checkouts.length === 1 && sent.sms_opt_in === false && !('sms_phone' in sent) && sent.accepted === true && sent.mode === 'deposit',
      'NOT REQUIRED: signed and paid with the box empty; the post says sms_opt_in false and carries no number');
    check((await T(page, '#eo-pay')) === 'stripe test mount', 'and the card step opens in place');
    await ctx.close();
    }
  }
  if (BOX) {
    const { ctx, page, rec } = await open(on, { offer: offer({ staged_terms: TERMS }) }, OFFER);
    await page.check('#eo-sms_opt_in'); await page.fill('#eo-sms-phone', '706-555-0100');
    await page.fill('#eo-name', 'Ana Example'); await page.check('#eo-tick'); await page.click('#eo-paybtn'); await page.waitForTimeout(600);
    const sent = rec.checkouts[0] || {};
    check(sent.sms_opt_in === true && sent.sms_phone === '706-555-0100', 'ticked by the couple: the post says sms_opt_in true with the number they typed');
    await ctx.close();
  }
  {
    const { ctx, page } = await open(on, { offer: offer({ staged_terms: TERMS, sms: { phone_on_file: true } }) }, OFFER);
    if (!BOX) check(!(await page.$('#eo-sms_opt_in')) && !(await page.$('.lf-sms__phone')), 'THE BOX HELD BACK, a number already on file: still no box and no field');
    else { await page.check('#eo-sms_opt_in');
    check(await page.evaluate(() => document.querySelector('.lf-sms__phone').hidden), 'a number already on file: no field opens'); }
    await ctx.close();
  }
  {
    const { ctx, page, rec } = await open(on, { offer: offer({ staged_terms: Object.assign({}, TERMS, { hold_cents: 50000 }) }) }, OFFER);
    const t = await bodyText(page);
    check(/Questions\? Call or text Mick/.test(t) && !/Retainer deposit|Half today|Sign and pay/.test(t) && rec.checkouts.length === 0,
      'the engine sends other numbers than the sentences name ($500, not $750): the page closes to its "Questions?" line');
    await ctx.close();
  }

  console.log('ON: THE REFUND WORDS FOLLOW THE ENGINE (its retainer_screen_words and day_page_words; both sets staged under the one hash)');
  {
    const whole = { modes: ['full'], retainer_cents: 148500, balance_cents: 0, balance_due: null };
    const line = async (over) => { const s = await open(on, { offer: offer(Object.assign({ staged_terms: TERMS, due_today_cents: 500200 }, whole, over)) }, OFFER);
      const r = { line: await T(s.page, 'label[for="eo-way-full"] .eo-way__line'), pay: !!(await s.page.$('#eo-paybtn')), label: await T(s.page, 'label[for="eo-way-full"] .eo-way__label'), all: await bodyText(s.page) }; await s.ctx.close(); return r; };
    const STD = merged(C.retainer_screen_inside_30), PAR = merged(C.retainer_screen_inside_30_parity);
    check(C.retainer_screen_inside_30_parity.length === 2 && C.retainer_screen_inside_30_parity[0] === C.retainer_screen_inside_30[0] && C.retainer_screen_inside_30_parity[1] !== C.retainer_screen_inside_30[1], 'the two inside-thirty pay lines share their first sentence and differ in the second: "' + C.retainer_screen_inside_30_parity[1] + '"');
    let r = await line({});
    check(r.line === STD && r.pay, 'the engine sends no retainer_screen_words (as shipped): the standing inside-thirty line, exactly as before');
    r = await line({ retainer_screen_words: C.retainer_screen_inside_30.join(' ') });
    check(r.line === STD && r.pay, 'the engine sends the standing inside-thirty block: that line, word for word');
    r = await line({ retainer_screen_words: C.retainer_screen_inside_30_parity.join(' ') });
    check(r.line === PAR && r.all.indexOf(C.retainer_screen_inside_30[1]) < 0 && r.pay && r.label === 'All of it today', 'the engine sends Counsel\'s inside-thirty refund block (its four approved): THE PAGE FOLLOWS WITH NO STEP HERE: "' + (r.line || '').slice(-84) + '"');
    r = await line({ retainer_screen_words: 'A line nobody approved: all of it back if you cancel.' });
    check((r.line || '') === '' && r.all.indexOf('nobody approved') < 0 && r.all.indexOf(C.retainer_screen_inside_30[1]) < 0 && r.pay, 'the engine sends a line that is none of the staged three: no line is printed there; the way to pay and the pay button stand');
    r = await line({ retainer_screen_words: C.retainer_screen.join(' ') });
    check(r.line === merged(C.retainer_screen) && r.pay, 'never a mix: whichever staged block the engine names is the one printed, here the retainer screen\'s own');
  }
  console.log('ON: inside thirty days (staged terms on, the engine offers no retainer)');
  {
    // The engine's shape for such a day: the whole due at signing, no balance; its own figure for today when a hold was paid.
    // (The engine still sends the 30% as retainer_cents inside thirty days, the agreement names it; no sentence here prints it.)
    const whole = { modes: ['full'], retainer_cents: 148500, balance_cents: 0, balance_due: null };
    const o = offer(Object.assign({ staged_terms: TERMS, due_today_cents: 500200 }, whole));
    const { ctx, page, rec } = await open(on, { offer: o }, OFFER);
    const t = await bodyText(page), pair = merged(C.retainer_screen_inside_30);
    check((await T(page, 'label[for="eo-way-full"] .eo-way__label')) === 'All of it today' && !(await page.$('#eo-way-deposit')), 'one way to pay, under the live label "All of it today"');
    const line = await T(page, 'label[for="eo-way-full"] .eo-way__line');
    check(line === pair, 'under it, Counsel\'s inside-thirty-days pair word for word: "' + (line || '').slice(0, 70) + '..."');
    check(!/\$\d/.test((line || '').replace(/\$750/g, '')), 'the pair names no amount but the $750: the page works out nothing');
    check(t.indexOf(C.retainer_screen[1]) < 0 && !/no balance later|Half today|Retainer deposit/.test(t), 'neither "thirty days before you arrive", the live whole-amount line, "Half today" nor the retainer label is on the screen');
    check((await T(page, '#eo-paybtn')) === 'Sign and pay ' + calm(500200), 'the pay button names the engine\'s own figure for today (' + calm(500200) + '), not one worked out on the page');
    check(!!(await page.$('#eo-sms_opt_in')) === BOX, BOX ? 'the text box stands at the sign step as on any staged offer' : 'THE BOX HELD BACK inside thirty days too: no text box at the sign step');
    await shot(page, 'retainer-step-inside-30');
    await page.fill('#eo-name', 'Ana Example'); await page.check('#eo-tick'); await page.click('#eo-paybtn'); await page.waitForTimeout(600);
    check(rec.checkouts.length === 1 && rec.checkouts[0].mode === 'full', 'signed: the post says mode full');
    await ctx.close();
    const two = await open(on, { offer: offer(Object.assign({ staged_terms: TERMS, due_today_cents: undefined }, whole)) }, OFFER);
    check((await T(two.page, '#eo-paybtn')) === 'Sign and pay ' + calm(o.total_cents), 'the engine sends no figure for today: the button names its total (' + calm(o.total_cents) + ')');
    await two.ctx.close();
    const three = await open(on, { offer: offer(Object.assign({ due_today_cents: undefined, sms: undefined }, whole)) }, OFFER);
    const t3 = await bodyText(three.page);
    check(/no balance later/.test(t3) && t3.indexOf(C.retainer_screen_inside_30[0]) < 0, 'the engine not yet switched, inside thirty days: the live whole-amount line as today, none of Counsel\'s pair');
    await three.ctx.close();
    const four = await open(on, { offer: offer({ staged_terms: TERMS }) }, OFFER);
    const l4 = await T(four.page, 'label[for="eo-way-full"] .eo-way__line');
    check(/no balance later/.test(l4 || '') && (await bodyText(four.page)).indexOf(C.retainer_screen_inside_30[0]) < 0, 'outside thirty days (the engine offers the retainer): "All of it today" keeps its live line; the inside-thirty pair is nowhere');
    await four.ctx.close();
    const inv = await open(on, { invite: invitation(Object.assign({ staged_terms: TERMS, day_page_words: C.day_page_inside_30 }, whole)) }, INV);
    const subs = await inv.page.evaluate(() => Array.prototype.map.call(document.querySelectorAll('.eo-sub'), (n) => n.textContent.replace(/\s+/g, ' ').trim()));
    check(subs.indexOf(C.day_page_inside_30) >= 0 && subs.indexOf(pair) < 0 && !/Inside thirty days the whole of it/.test(await bodyText(inv.page)), 'the Invitation for such a day: its money line is Counsel\'s inside-thirty day-page sentence as the engine sent it; neither the retainer screen\'s pair nor the live "Inside thirty days the whole of it..."');
    await inv.ctx.close();
  }

  console.log('ON: the engine\'s 2027 checkout (its F16): the Hold step on a made offer, the rest on the held card, its refusals');
  {
    // The engine's own shape for a 2027 offer: one way to pay, hold {state, until, hours}, due_today_cents.
    const o27 = (state, over) => offer(Object.assign({ staged_terms: TERMS, modes: ['deposit'], hold: { state: state, until: state === 'authorized' ? '2027-01-10T17:00:00+00:00' : null, hours: 48 } }, over || {}));
    const sign = async (page) => { await page.fill('#eo-name', 'Ana Example'); await page.check('#eo-tick'); await page.click('#eo-paybtn'); await page.waitForTimeout(700); };
    const QUESTIONS = /Questions\? Call or text Mick/;
    for (const state of ['none', 'paying', 'failed', 'released']) {
      const { ctx, page } = await open(on, { offer: o27(state) }, OFFER);
      check((await T(page, '#eo-hold-h')) === 'Hold your date' && (await T(page, '.eo-hold')) === merged(HOLD_SCREEN) && (await T(page, '#eo-holdbtn')) === 'Hold our date' && !(await page.$('#eo-paybtn')) && !(await page.$('#eo-tick')),
        'a made offer, hold.state "' + state + '": the Hold step (the live heading and button, Counsel\'s hold pair) and no sign step');
      await ctx.close();
    }
    {
      const { ctx, page } = await open(on, { offer: o27('captured') }, OFFER);
      const t = await bodyText(page);
      check(QUESTIONS.test(t) && !(await page.$('#eo-paybtn')) && !(await page.$('#eo-holdbtn')), 'hold.state "captured" on an offer still open (it should never be; money is already taken): no pay button, no Hold, only the "Questions?" line');
      await ctx.close();
    }
    {
      const { ctx, page, rec } = await open(on, { offers: [o27('none'), o27('authorized')], offerHold: { status: 200, body: { client_secret: 'cs_test_hold', amount_cents: 75000, hours: 48, status: 'paying' } } }, OFFER);
      const ag = await page.evaluate(() => { const b = document.querySelector('.gh-agreement'), h = document.getElementById('eo-holdbtn');
        return b && h ? { shown: b.checkVisibility(), text: b.innerText.replace(/\s+/g, ' ').trim(), before: !!(b.compareDocumentPosition(h) & Node.DOCUMENT_POSITION_FOLLOWING), lead: !!document.getElementById('eo-ag-h'),
          inputs: b.querySelectorAll('input, fieldset').length, named: b.getAttribute('aria-labelledby'), title: (document.getElementById('eo-ag-title') || {}).textContent || '' } : null; });
      check(ag && ag.shown && ag.before && /A made-up paragraph\./.test(ag.text), 'THE AGREEMENT IS ON THE HOLD STEP, above the Hold button: the engine\'s own text in its box; no word written');
      check(ag && ag.lead === false && !/Last, the agreement/.test(await bodyText(page)) && ag.named === 'eo-ag-title' && ag.title === 'Elopement Hosting Agreement', 'no line stands above it there ("Last, the agreement..." belongs to the sign step); the box is named by the agreement\'s own heading');
      check(!(await page.$('#eo-tick')) && !(await page.$('#eo-name')), 'and nothing is signed there: no name field, no tick');
      const lead = await T(page, '[data-eo-lead]');
      check(lead === 'Mick here. You\'ll walk in the way everyone does, ten minutes under the trees, until the laurel opens up and the bridge is there. Everything for your day is below. ' + C.opening_hold,
        'THE OPENING on the Hold step ends with the Writer\'s sentence, every other word the live one: "' + C.opening_hold + '"');
      await shot(page, 'offer-hold-step');
      await page.click('#eo-holdbtn'); await page.waitForTimeout(700);
      check(rec.offerHolds.length === 1 && rec.offerHolds[0].token === TOKEN && Object.keys(rec.offerHolds[0]).join() === 'token', 'Hold our date: POST /v1/offer/hold with the token and nothing else');
      check((await T(page, '#eo-pay')) === 'stripe test mount' && rec.checkouts.length === 0, 'the engine\'s hold page opens in place; nothing is signed or charged');
      check(await page.evaluate(() => document.getElementById('eo-holdbtn').getClientRects().length === 0 && document.getElementById('eo-hold-h').getClientRects().length === 0 && document.querySelector('.gh-agreement').getClientRects().length === 0), 'and the Hold step, its agreement box with it, is off the screen in fact (no box drawn), not only marked hidden: nothing sits above the card form');
      await ctx.close();
    }
    {
      // READ-ONLY on the Hold step: an agreement that asks a question shows its text there without the question or its
      // choices; the sign step asks it once.
      const asks = { text: '# Elopement Hosting Agreement\n\nA made-up paragraph.\n\n## Photography\n\nPhotography of your ceremony is included.\n\nMay we? [[choice:marketing-release]]\n\n## The Legal Part\n\nA made-up last paragraph.\n', version: 'v-asks',
        choices: [{ id: 'marketing-release', question: 'May we?', options: ['Yes, and we would be proud to', 'Yes, but please leave our names out of it', 'Not for now, ask us again when we have seen them'], default: null }] };
      const h = await open(on, { offer: o27('none', { agreement: asks }) }, OFFER);
      const a1 = await h.page.evaluate(() => { const b = document.querySelector('.gh-agreement'); return { t: b.innerText.replace(/\s+/g, ' ').trim(), n: b.querySelectorAll('input, fieldset, legend').length }; });
      check(a1.n === 0 && !/May we\?|Yes, and we would be proud|\[\[choice/.test(a1.t) && /Photography of your ceremony is included\./.test(a1.t) && /A made-up last paragraph\./.test(a1.t),
        'the Hold step\'s agreement is READ-ONLY: its text whole but for the question, which is not asked there (no choices, no marker left behind)');
      await h.ctx.close();
      const s2 = await open(on, { offer: o27('authorized', { agreement: asks }) }, OFFER);
      const a2 = await s2.page.evaluate(() => { const b = document.querySelector('.gh-agreement'); return { n: b.querySelectorAll('input[type=radio]').length, t: b.innerText, lead: (document.getElementById('eo-ag-h') || {}).textContent || '' }; });
      check(a2.n === 3 && /May we\?/.test(a2.t) && /^Last, the agreement\./.test(a2.lead), 'the SIGN step asks that question once, with its three choices, under its own live line, as today');
      await s2.ctx.close();
    }
    {
      const { ctx, page, rec } = await open(on, { offers: [o27('none'), o27('authorized')], offerHold: { status: 200, body: { client_secret: null, amount_cents: 75000, hours: 48, status: 'authorized' } } }, OFFER);
      await page.click('#eo-holdbtn'); await page.waitForTimeout(900);
      check(rec.offerReads === 2 && !!(await page.$('#eo-paybtn')) && !(await page.$('#eo-holdbtn')) && rec.mounts === 0, 'the card is already held (no page to open): the offer is read again and shows the sign step');
      await ctx.close();
    }
    {
      const { ctx, page } = await open(on, { offer: o27('none'), offerHold: { status: 409, body: { error: 'hold_opening' } } }, OFFER);
      await page.click('#eo-holdbtn'); await page.waitForTimeout(600);
      const e = await T(page, '#eo-error');
      check(/try again in a moment/.test(e) && (await page.evaluate(() => !document.getElementById('eo-holdbtn').disabled)), 'hold_opening: the live try-again line, and the button works again');
      await ctx.close();
    }
    {
      const { ctx, page } = await open(on, { offer: o27('none'), offerHold: { status: 503, body: { error: 'hold_unavailable' } } }, OFFER);
      await page.click('#eo-holdbtn'); await page.waitForTimeout(600);
      check(/try again in a moment/.test(await T(page, '#eo-error')), 'hold_unavailable: the live try-again line');
      await ctx.close();
    }
    {
      const { ctx, page } = await open(on, { offer: o27('none'), offerHold: { status: 409, body: { error: 'rest_page_open' } } }, OFFER);
      await page.click('#eo-holdbtn'); await page.waitForTimeout(600);
      const e = await T(page, '#eo-error');
      check(e === C.line_rest_page_open && (await page.evaluate(() => !document.getElementById('eo-holdbtn').disabled)), 'rest_page_open: the Writer\'s line word for word under the Hold button, which works again for a later try');
      check(await page.evaluate(() => { const n = document.getElementById('eo-error'), c = getComputedStyle(n); return n.classList.contains('eo-note') && c.color !== 'rgb(140, 58, 42)' && c.borderLeftWidth === '3px'; }), 'and it is drawn as the page\'s calm note (the gold rule, not the red of an error)');
      await ctx.close();
    }
    {
      const { ctx, page } = await open(on, { offer: o27('none'), offerHold: { status: 409, body: { error: 'offer_closed' } } }, OFFER);
      await page.click('#eo-holdbtn'); await page.waitForTimeout(600);
      check(!(await page.$('#eo-holdbtn')) && QUESTIONS.test(await bodyText(page)), 'offer_closed at the Hold: the live ended line');
      await ctx.close();
    }
    {
      // back from Stripe's hold page: /v1/booked says the card is held and names the offer
      const { ctx, page, rec } = await open(on, { offer: o27('authorized'), booked: { kind: 'offer_hold', status: 'hold', offer_token: TOKEN, hold: { status: 'authorized', amount_cents: 75000, until: '2027-01-10T17:00:00+00:00' } } }, 'x');
      await page.goto('http://127.0.0.1:' + on.address().port + '/elopement/offer?session_id=cs_test_back'); await page.waitForTimeout(1500);
      check(rec.booked >= 1 && !!(await page.$('#eo-paybtn')) && !(await page.$('#eo-holdbtn')), 'back from the hold page: /v1/booked says "hold" with the offer\'s token, and the offer opens at its sign step');
      await ctx.close();
    }
    {
      const { ctx, page, rec } = await open(on, { booked: { kind: 'offer_hold' } }, 'x');
      await page.goto('http://127.0.0.1:' + on.address().port + '/elopement/offer?session_id=cs_test_back'); await page.waitForTimeout(1500);
      check(rec.booked >= 1 && /Something went wrong/.test(await bodyText(page)) && !(await page.$('#eo-paybtn')), 'back from a hold page still paying, lapsed or let go (no status, no token): the live failure line, nothing to sign');
      await ctx.close();
    }
    {
      const { ctx, page, rec } = await open(on, { offer: o27('authorized'), checkout: { status: 200, body: { client_secret: null, confirmed: true, stay: 7, total_cents: 575200, due_now_cents: 73500, later: [], manage_token: 'm' } } }, OFFER);
      check((await T(page, 'label[for="eo-way-deposit"] .eo-way__label')) === C.retainer_label && !(await page.$('#eo-way-full')), 'held: the sign step, one way to pay, "' + C.retainer_label + '"');
      const lead2 = await T(page, '[data-eo-lead]');
      check(lead2.slice(-C.opening_was.length) === C.opening_was && lead2.indexOf(C.opening_hold) < 0, 'once the card is held the opening ends with the live sentence again ("' + C.opening_was + '"): signing is at the bottom');
      await sign(page);
      const t = await bodyText(page);
      check(rec.checkouts.length === 1 && rec.mounts === 0 && /The date is yours\./.test(t) && !/Something went wrong/.test(t), 'THE REST WENT ON THE HELD CARD (client_secret null, confirmed true): the live "The date is yours." end; no card form is mounted and no failure is said');
      await shot(page, 'rest-on-held-card');
      await ctx.close();
    }
    {
      const { ctx, page, rec } = await open(on, { offers: [o27('authorized'), o27('authorized', { clearing: true })], checkout: { status: 200, body: { client_secret: null, confirmed: false, stay: 7 } } }, OFFER);
      await sign(page);
      check(rec.offerReads === 2 && rec.mounts === 0 && !/The date is yours|Something went wrong/.test(await bodyText(page)), 'client_secret null and not confirmed: the offer is read again and the page says what the engine says; no card form, no "The date is yours"');
      await ctx.close();
    }
    {
      const { ctx, page, rec } = await open(on, { offer: o27('authorized'), checkout: { status: 200, body: { client_secret: 'cs_test_bank', confirmed: false } } }, OFFER);
      await sign(page);
      check((await T(page, '#eo-pay')) === 'stripe test mount', 'the bank wants the couple (a client_secret): the card step opens in place, as today');
      await ctx.close();
    }
    {
      // a reload after that line: the engine answers status open, clearing true and nothing else of the page
      const bare = { status: 'open', clearing: true, package: { key: 'the-vow', name: 'The Canopy Vow' }, check_in: '2027-05-14', check_out: '2027-05-16' };
      let r = await open(on, { offer: Object.assign({ clearing_of: 'card' }, bare) }, OFFER), t = await bodyText(r.page);
      check(t.indexOf(C.line_payment_unanswered) >= 0 && QUESTIONS.test(t) && !/bank payment/i.test(t) && !(await r.page.$('#eo-paybtn')), 'A RELOAD while the card charge is unanswered (clearing, clearing_of "card"): the Writer\'s line again, never the bank sentence, no pay button');
      await r.ctx.close();
      r = await open(on, { offer: bare }, OFFER); t = await bodyText(r.page);
      check(/bank payment is on its way/i.test(t) && t.indexOf(C.line_payment_unanswered) < 0, 'a bank payment clearing (no clearing_of key): the live bank sentence, exactly as today');
      await r.ctx.close();
      r = await open(on, { offer: Object.assign({ clearing_of: 'something-new' }, bare) }, OFFER); t = await bodyText(r.page);
      check(QUESTIONS.test(t) && !/bank payment/i.test(t) && t.indexOf(C.line_payment_unanswered) < 0 && !(await r.page.$('#eo-paybtn')), 'a clearing_of value the page does not know: no pay button, only the "Questions?" line');
      await r.ctx.close();
      r = await open(off, { offer: Object.assign({ clearing_of: 'card' }, bare) }, OFFER); t = await bodyText(r.page);
      check(QUESTIONS.test(t) && !/bank payment/i.test(t) && !(await r.page.$('#eo-paybtn')), 'the same answer on a page with no approved words: no pay button, only the "Questions?" line');
      await r.ctx.close();
    }
    {
      const { ctx, page, rec } = await open(on, { offers: [o27('authorized'), o27('none')], checkout: { status: 422, body: { error: 'hold_needed' } } }, OFFER);
      await sign(page); await page.waitForTimeout(300);
      check(rec.offerReads === 2 && (await T(page, '#eo-holdbtn')) === 'Hold our date' && !(await page.$('#eo-paybtn')), 'hold_needed at signing: the offer is read again and shows the Hold step');
      await ctx.close();
    }
    {
      // hold_changed (the Forge's ruling after the real-engine run, 2026-12-22): the engine keeps answering "authorized", so
      // reading again would loop. No sign step, no Hold step, only the "Questions?" line; and the same when the offer says so itself.
      const { ctx, page, rec } = await open(on, { offer: o27('authorized'), checkout: { status: 422, body: { error: 'hold_changed' } } }, OFFER);
      await sign(page); await page.waitForTimeout(300);
      const t = await bodyText(page);
      check(rec.offerReads === 1 && rec.checkouts.length === 1 && QUESTIONS.test(t) && !(await page.$('#eo-paybtn')) && !(await page.$('#eo-holdbtn')), 'hold_changed at signing: NO LOOP: the offer is not read again; no sign step, no Hold step, only the "Questions?" line');
      await ctx.close();
      const two = await open(on, { offer: o27('authorized', { hold: { state: 'authorized', until: '2027-01-10T17:00:00+00:00', hours: 48, changed: true } }) }, OFFER);
      const t2 = await bodyText(two.page);
      check(QUESTIONS.test(t2) && !(await two.page.$('#eo-paybtn')) && !(await two.page.$('#eo-holdbtn')), 'an offer that reads hold.changed true: the same, from the first read');
      await two.ctx.close();
    }
    {
      // an old return link reopened after the stay is booked: the hold reads captured, with the offer's token and no status
      const { ctx, page, rec } = await open(on, { offer: offer({ status: 'booked' }), booked: { kind: 'offer_hold', offer_token: TOKEN, hold: { status: 'captured', amount_cents: 75000, until: null } } }, 'x');
      await page.goto('http://127.0.0.1:' + on.address().port + '/elopement/offer?session_id=cs_test_old'); await page.waitForTimeout(1500);
      const t = await bodyText(page);
      check(rec.booked >= 1 && /The date is yours\./.test(t) && !/Something went wrong/.test(t), 'an old return link after the stay is booked (the hold captured, the offer\'s token sent): "The date is yours.", not the failure line');
      await ctx.close();
    }
    {
      const { ctx, page } = await open(on, { offer: o27('authorized'), checkout: { status: 402, body: { error: 'card_declined' } } }, OFFER);
      await sign(page);
      const e = await T(page, '#eo-error');
      check(e === C.line_card_declined && !/Something went wrong/.test(await bodyText(page)) && (await page.evaluate(() => !document.getElementById('eo-paybtn').disabled)), 'card_declined: the sign step stays with the Writer\'s line word for word, and the pay button works again');
      check(await page.evaluate(() => { const n = document.getElementById('eo-error'), c = getComputedStyle(n); return n.classList.contains('eo-note') && c.color !== 'rgb(140, 58, 42)'; }), 'and it is drawn as the page\'s calm note, not in red');
      await shot(page, 'card-declined');
      await ctx.close();
    }
    {
      const { ctx, page } = await open(on, { offer: o27('authorized'), checkout: { status: 503, body: { error: 'payment_unanswered' } } }, OFFER);
      await sign(page);
      const t = await bodyText(page);
      check(t.indexOf(C.line_payment_unanswered) >= 0 && QUESTIONS.test(t) && !/Something went wrong|The date is yours/.test(t) && !(await page.$('#eo-paybtn')), 'payment_unanswered: THE PAY BUTTON IS GONE; the page says the Writer\'s line word for word and its "Questions?" line');
      await shot(page, 'payment-unanswered');
      await ctx.close();
    }
    {
      // the Invitation's Hold when the card hold could not open: the offer page, with its own Hold step
      const { ctx, page, rec } = await open(on, { invite: invitation({ staged_terms: TERMS }), offer: o27('none'), holdAnswer: { token: TOKEN, client_secret: null, hold: { client_secret: null, error: 'hold_unavailable' } } }, INV);
      await page.click('#eo-askbtn'); await page.waitForTimeout(900);
      check(rec.holds.length === 1 && rec.mounts === 0 && (await T(page, '#eo-holdbtn')) === 'Hold our date', 'the Invitation\'s Hold answered with no hold page: the made offer opens with its own Hold step');
      await ctx.close();
    }
  }

  console.log('ON: the hold step (the Invitation, the engine offering a hold on staged terms)');
  {
    const inv = invitation({ staged_terms: TERMS, day_page_words: C.day_page });   // the engine's sentence for the day (the sixth tip's key on the Invitation too)
    const { ctx, page, rec } = await open(on, { invite: inv, holdAnswer: { token: TOKEN, client_secret: 'cs_test_hold' } }, INV);
    check((await T(page, '#eo-hold-h')) === 'Hold your date', 'the live heading, "Hold your date"');
    const foot = await page.evaluate(() => { const p = document.querySelector('.eo-hold'); return p ? p.textContent : null; });
    check(foot === HOLD_SCREEN.join(' '), 'under it, Counsel\'s hold pair word for word: "' + (foot || '').slice(0, 60) + '..."');
    const subs = await page.evaluate(() => Array.prototype.map.call(document.querySelectorAll('.eo-sub'), (n) => n.textContent.replace(/\s+/g, ' ').trim()));
    check(subs.indexOf(C.day_page) >= 0 && subs.indexOf(merged(C.retainer_screen)) < 0 && !/Half, /.test(await bodyText(page)), 'the money line above is Counsel\'s day-page sentence as the engine sent it (the retainer screen\'s pair is for the sign step alone); "Half" is gone');
    {
      // THE PAYMENT PART OF THE AGREEMENT above the Hold button (the engine's payment_paragraph with Counsel's label).
      const PP = 'A $750 hold on your card keeps your dates for 48 hours. Your non-refundable retainer is **$1,485.00**, 30% of your package price before taxes and fees.';
      const withPP = (over) => invitation(Object.assign({ staged_terms: TERMS, day_page_words: C.day_page, payment_paragraph: PP, payment_paragraph_label: C.payment_label }, over || {}));
      const see = async (inviteAnswer) => { const o = await open(on, { invite: inviteAnswer, holdAnswer: { token: TOKEN, client_secret: 'cs_test_hold' } }, INV);
        const r = await o.page.evaluate(() => { const s = document.querySelector('.eo-payterms'), b = document.getElementById('eo-askbtn'); return { there: !!s, label: s ? s.querySelector('#eo-payterms-h').textContent : null, text: s ? s.querySelector('.eo-payterms__box').innerText.replace(/\s+/g, ' ').trim() : null,
          strong: s ? s.querySelectorAll('.eo-payterms__box strong').length : 0, inputs: s ? s.querySelectorAll('input, button, a').length : 0, before: !!(s && b && (s.compareDocumentPosition(b) & Node.DOCUMENT_POSITION_FOLLOWING)), all: document.getElementById('eo').innerText }; });
        return Object.assign(r, o); };
      let v = await see(withPP());
      check(v.there && v.label === C.payment_label && v.text === PP.replace(/\*\*/g, '') && v.strong === 1 && v.inputs === 0 && v.before, 'A HOLD INVITATION: Counsel\'s line, then the engine\'s payment paragraph as sent (its bold kept), read-only, above the Hold button');
      await shot(v.page, 'hold-invitation-payment-part');
      await v.page.click('#eo-askbtn'); await v.page.waitForTimeout(700);
      check(await v.page.evaluate(() => document.querySelector('.eo-payterms').getClientRects().length === 0), 'it leaves the screen with the Hold step when the card form opens');
      await v.ctx.close();
      v = await see(withPP({ payment_paragraph_label: undefined }));
      check(!v.there && v.all.indexOf('$1,485.00') < 0, 'the engine sends the paragraph with NO label: nothing of it shows'); await v.ctx.close();
      v = await see(withPP({ payment_paragraph_label: 'Some other line nobody approved.' }));
      check(!v.there && v.all.indexOf('nobody approved') < 0, 'a label that is not the approved one: nothing of it shows'); await v.ctx.close();
      v = await see(withPP({ payment_paragraph: undefined }));
      check(!v.there && v.all.indexOf(C.payment_label) < 0, 'the label with no paragraph: nothing shows, not even the line'); await v.ctx.close();
      v = await see(withPP({ hold: { mode: 'ask', hours: 48, until: null } }));
      check(!v.there, 'an ASK Invitation: not shown (ruled for the Hold kind only)'); await v.ctx.close();
      // the second piece: the paragraph as it would read a day or two into the hold, under Counsel's heading with the engine's date
      const HEAD = C.payment_later_heading.replace('{{date}}', 'Thursday, December 24, 2026');
      const LATER = { heading: HEAD, paragraph: 'A $750 hold on your card keeps your dates for 48 hours. Because you book within thirty days of arrival, we charge the rest of your total of **$5,752.00** then.', from: '2026-12-24' };
      const two = (s) => s.page.evaluate(() => { const b = document.querySelectorAll('.eo-payterms .eo-payterms__box'), h = document.getElementById('eo-payterms-later-h'); return { boxes: b.length, heading: h ? h.textContent : null, second: b[1] ? b[1].innerText.replace(/\s+/g, ' ').trim() : null,
        order: !!(b[0] && h && (b[0].compareDocumentPosition(h) & Node.DOCUMENT_POSITION_FOLLOWING)) }; });
      v = await see(withPP({ payment_paragraph_later: LATER }));
      let t2 = await two(v);
      check(t2.boxes === 2 && t2.heading === HEAD && t2.second === LATER.paragraph.replace(/\*\*/g, '') && t2.order, 'the engine sends the second piece: directly under the first, Counsel\'s heading with the engine\'s date ("' + HEAD + '"), then that paragraph');
      await shot(v.page, 'hold-invitation-payment-part-with-later'); await v.ctx.close();
      v = await see(withPP({ payment_paragraph_later: Object.assign({}, LATER, { heading: 'From Thursday on, something else:' }) }));
      t2 = await two(v);
      check(v.there && t2.boxes === 1 && t2.heading === null && v.all.indexOf('something else') < 0, 'a heading that is not Counsel\'s: the second piece is left out; the first stands'); await v.ctx.close();
      v = await see(withPP({ payment_paragraph_label: undefined, payment_paragraph_later: LATER }));
      check(!v.there && v.all.indexOf(HEAD) < 0, 'no label: neither piece shows'); await v.ctx.close();
      // THE MADE OFFER'S HOLD STEP (Counsel, 2026-12-23): the whole agreement, his one line above it, the later
      // paragraph below it and above the Hold button; never a separate payment paragraph, whatever the engine sends.
      const madeWith = (over) => open(on, { offer: offer(Object.assign({ staged_terms: TERMS, modes: ['deposit'], hold: { state: 'none', until: null, hours: 48 }, agreement_label: C.agreement_label, payment_paragraph_later: LATER }, over || {})) }, OFFER);
      const readMade = (s) => s.page.evaluate(() => { const lab = document.getElementById('eo-ag-label'), ag = document.querySelector('.gh-agreement:not(.eo-payterms__box)'), s2 = document.querySelector('.eo-payterms'), b = document.getElementById('eo-holdbtn'), before = (x, y) => !!(x && y && (x.compareDocumentPosition(y) & Node.DOCUMENT_POSITION_FOLLOWING));
        return { label: lab ? lab.textContent : null, labelDrawn: !!(lab && lab.getClientRects().length), labelFirst: before(lab, ag), agreement: !!ag, boxes: s2 ? s2.querySelectorAll('.eo-payterms__box').length : 0, payLabel: !!document.getElementById('eo-payterms-h'),
          head: document.getElementById('eo-payterms-later-h') ? document.getElementById('eo-payterms-later-h').textContent : null, afterAgreement: before(ag, s2), beforeButton: before(s2, b), button: !!b }; });
      let made = await madeWith(); let m = await readMade(made);
      check(m.label === C.agreement_label && m.labelDrawn && m.labelFirst && m.agreement, 'THE MADE OFFER\'S HOLD STEP: Counsel\'s line stands above the whole agreement, letter for letter: "' + C.agreement_label + '"');
      check(m.boxes === 1 && m.head === LATER.heading && m.afterAgreement && m.beforeButton && m.button, 'and the later paragraph, under its heading with the engine\'s date, stands below the agreement and directly above the Hold button');
      check(!m.payLabel, 'no separate payment paragraph and no payment label on that step');
      await shot(made.page, 'offer-hold-step-agreement-label'); await made.ctx.close();
      made = await madeWith({ payment_paragraph: PP, payment_paragraph_label: C.payment_label }); m = await readMade(made);
      check(!m.payLabel && m.boxes === 1 && m.label === C.agreement_label, 'even if an engine sent the payment paragraph and its label on an offer, that step does not print them'); await made.ctx.close();
      made = await madeWith({ agreement_label: undefined }); m = await readMade(made);
      check(m.label === null && m.agreement && m.boxes === 1 && m.head === LATER.heading, 'the line absent (its block not approved): nothing stands above the agreement; the later paragraph still shows, for it rests on its own blocks'); await made.ctx.close();
      made = await madeWith({ agreement_label: 'Some other line nobody approved.' }); m = await readMade(made);
      check(m.label === null && m.agreement, 'any other line: nothing stands above the agreement'); await made.ctx.close();
      made = await madeWith({ payment_paragraph_later: undefined }); m = await readMade(made);
      check(m.label === C.agreement_label && m.boxes === 0 && m.head === null && m.button, 'no later paragraph sent: the line, the agreement, the Hold button, and nothing between'); await made.ctx.close();
      made = await madeWith({ payment_paragraph_later: Object.assign({}, LATER, { heading: 'From Thursday on, something else:' }) }); m = await readMade(made);
      check(m.boxes === 0 && m.head === null, 'a heading that is not the approved one with a date: the later paragraph is left out'); await made.ctx.close();
      const src = fs.readFileSync(path.join(ROOT, 'js', 'offer.js'), 'utf8');
      check(!/PAY_PART_ON_OFFER/.test(src) && /var hPart = offerLaterPart\(o\);/.test(src) && /var payPart = paidHold \? paymentPart\(o\) : null;/.test(src), 'in the script: the made offer\'s Hold step takes the later piece alone; the Invitation takes the label, the paragraph and the later piece');
      const held = await open(on, { offer: offer({ staged_terms: TERMS, modes: ['deposit'], hold: { state: 'authorized', until: '2027-01-10T17:00:00+00:00', hours: 48 }, agreement_label: C.agreement_label, payment_paragraph_later: LATER }) }, OFFER);
      check(!(await held.page.$('.eo-payterms')) && !(await held.page.$('#eo-ag-label')) && !!(await held.page.$('#eo-paybtn')), 'once the card is held (the sign step): the line and the later piece are gone; the agreement to sign stands as today'); await held.ctx.close();
    }
    {
      // An Invitation whose answer carries no day_page_words (The Falls, The Question; or an engine that does not send it yet): price only.
      const bare = await open(on, { invite: invitation({ staged_terms: TERMS, hold: { mode: 'ask', hours: 48, until: null } }) }, INV);
      const t = await bodyText(bare.page);
      const sb = await bare.page.evaluate(() => Array.prototype.map.call(document.querySelectorAll('.eo-sub'), (n) => n.textContent.replace(/\s+/g, ' ').trim()));
      check(sb.indexOf(C.day_page) < 0 && sb.indexOf(merged(C.retainer_screen)) < 0 && !/Half, |\$1,485|retainer/i.test(sb.join(' ')) && /\$5,752/.test(t) && !!(await bare.page.$('#eo-askbtn')), 'an ASK Invitation with no day_page_words in its answer: the price and the Ask button, and no money line at all (no pair, no retainer figure, no "Half")');
      await bare.ctx.close();
      const ask = await open(on, { invite: invitation({ staged_terms: TERMS, day_page_words: C.day_page, hold: { mode: 'ask', hours: 48, until: null } }) }, INV);
      const sa = await ask.page.evaluate(() => Array.prototype.map.call(document.querySelectorAll('.eo-sub'), (n) => n.textContent.replace(/\s+/g, ' ').trim()));
      check(sa.indexOf(C.day_page) >= 0 && !!(await ask.page.$('#eo-askbtn')), 'an ASK Invitation whose answer carries the sentence: Counsel\'s day-page sentence, then the ask line and its button');
      await ask.ctx.close();
    }
    const box = await page.evaluate(() => { const i = document.getElementById('eo-hold-sms_opt_in'); return i ? { checked: i.checked, required: i.required } : null; });
    if (BOX) check(box && box.checked === false && box.required === false, 'THE BOX: there, empty, not required');
    else check(box === null && !(await page.$('.lf-sms')) && !(await page.$('.lf-sms__phone')), 'THE BOX HELD BACK at the hold step: no box, no fine print, no mobile number field');
    await shot(page, 'hold-step');
    await page.click('#eo-askbtn'); await page.waitForTimeout(700);
    if (BOX) check(rec.holds.length === 1 && rec.holds[0].sms_opt_in === false && rec.holds[0].token === INVITE, 'Hold our date with the box empty: the post says sms_opt_in false');
    else check(rec.holds.length === 1 && !('sms_opt_in' in rec.holds[0]) && !('sms_phone' in rec.holds[0]) && rec.holds[0].token === INVITE, 'THE BOX HELD BACK: Hold our date posts the token and the names and NO sms_opt_in');
    check((await T(page, '#eo-pay')) === 'stripe test mount', 'the engine answers with a card step: it opens in place');
    check(await page.evaluate(() => document.getElementById('eo-askbtn').getClientRects().length === 0), 'and the Hold button is off the screen in fact, not only marked hidden');
    await ctx.close();
  }
  {
    const { ctx, page } = await open(on, { invite: invitation() }, INV);
    const foot = await T(page, '.eo-hold'), t = await bodyText(page);
    check(foot.indexOf(HOLD_SCREEN[0]) < 0 && /Half, /.test(t) && !(await page.$('.lf-sms')), 'the engine not yet switched: the live hold line and "Half, ..." as today, no box');
    await ctx.close();
  }

  console.log('ON: /your-day, a couple who has held nothing (Counsel\'s own pair; the engine sends the sentence as day_page_words)');
  {
    const day = (over) => Object.assign({ available: true, package: { key: 'the-vow', name: 'The Vow', includes: ['A made-up line'] }, check_in: '2027-02-12', check_out: '2027-02-14', nights: 2, extras: [], days: [], open_dates: [],
      lines: [{ label: 'The Vow', cents: 495000 }, { label: 'Georgia sales tax (8%)', cents: 39600 }, { label: 'Lumpkin County hotel-motel tax (8%)', cents: 39600 }, { label: 'Georgia hotel-motel fee ($5 a night)', cents: 1000 }],
      summary_lines: [{ label: 'The Vow', cents: 495000 }, { label: 'Taxes & fees', cents: 80200 }, { label: 'Total', cents: 575200 }], total_cents: 575200, modes: ['deposit'], retainer_cents: 148500, balance_cents: 426700,
      balance_due: '2027-01-13', ladder: '2027', staged_terms: TERMS, due_today_cents: 73500 }, over || {});
    const yd = async (answer) => {
      const o = await open(on, { day: answer }, 'x');
      await o.page.goto('http://127.0.0.1:' + on.address().port + '/your-day', { waitUntil: 'load' }); await o.page.waitForTimeout(1800);
      const d = await o.page.$('.yd-cal .gh-month button:not([disabled])'); if (d) { await d.click(); await o.page.waitForTimeout(900); }
      const r = await o.page.evaluate(() => ({ subs: Array.prototype.map.call(document.querySelectorAll('#eo .eo-sub'), (n) => n.textContent.replace(/\s+/g, ' ').trim()), all: document.getElementById('eo').innerText.replace(/\s+/g, ' '), ask: !!document.getElementById('eo-askbtn') }));
      await o.ctx.close(); return r;
    };
    let r = await yd(day({ day_page_words: C.day_page }));
    check(r.subs.indexOf(C.day_page) >= 0 && r.all.indexOf(C.retainer_screen[0]) < 0 && !/Half, /.test(r.all) && r.ask, 'a day more than thirty days out: the money line is Counsel\'s day-page sentence, word for word: "' + C.day_page.slice(0, 62) + '..."; the retainer screen\'s pair is not on /your-day');
    r = await yd(day({ day_page_words: C.day_page_inside_30, modes: ['full'], balance_cents: 0, balance_due: null, due_today_cents: 500200 }));
    check(r.subs.indexOf(C.day_page_inside_30) >= 0 && r.all.indexOf(C.retainer_screen_inside_30[0]) < 0, 'a day inside thirty days: Counsel\'s inside-thirty sentence, word for word: "' + C.day_page_inside_30.slice(0, 62) + '..."');
    r = await yd(day({ day_page_words: C.day_page_inside_30_parity, modes: ['full'], balance_cents: 0, balance_due: null, due_today_cents: 500200 }));
    check(r.subs.indexOf(C.day_page_inside_30_parity) >= 0 && r.subs.indexOf(C.day_page_inside_30) < 0, 'a day inside thirty days once the engine sends Counsel\'s refund words: that sentence, word for word: "...' + C.day_page_inside_30_parity.slice(-86) + '"');
    r = await yd(day({ day_page_words: 'A sentence nobody approved: half now, half later.' }));
    check(!/nobody approved|Half|retainer/i.test(r.subs.join(' ')) && r.all.indexOf('nobody approved') < 0 && r.ask && /\$5,752/.test(r.all), 'the engine sends a sentence that is NOT one of the two approved here: it is not printed; the page shows the day, the price and the Ask button with no money line');
    r = await yd(day());
    check(r.all.indexOf(C.day_page) < 0 && r.all.indexOf(C.retainer_screen[0]) < 0 && !/Half, /.test(r.all) && r.ask, 'the engine sends no day_page_words: no money line at all (never the retainer screen\'s pair, never "Half")');
    check(!/\{\{|\*\*/.test(C.day_page + C.day_page_inside_30), 'neither sentence carries a field to fill or a mark: each is printed as written');
    // PRICE ONLY (the Forge's planned shape for The Falls and The Question): the package, the dates, the rows and nothing of the terms.
    const po = { available: true, price_only: true, package: { key: 'the-falls', name: 'The Falls', includes: ['A made-up line'] }, check_in: '2027-06-11', check_out: '2027-06-14', nights: 3, extras: [], days: [], open_dates: [],
      lines: [{ label: 'The Falls', cents: 1050000 }, { label: 'Georgia sales tax (8%)', cents: 84000 }, { label: 'Lumpkin County hotel-motel tax (8%)', cents: 84000 }, { label: 'Georgia hotel-motel fee ($5 a night)', cents: 1500 }],
      summary_lines: [{ label: 'The Falls', cents: 1050000 }, { label: 'Taxes & fees', cents: 169500 }, { label: 'Total', cents: 1219500 }], total_cents: 1219500, ladder: '2027' };
    r = await yd(po);
    check(/The Falls ?\$10,500/.test(r.all) && /Total ?\$12,195/.test(r.all) && r.ask && r.subs.every((t) => !/Half|\$0|retainer|thirty days|whole of it|\$3,150/i.test(t)) && !/Half, |\$3,150|Inside thirty days the whole/.test(r.all),
      '/your-day, A PRICE-ONLY answer (The Falls): the price rows and the Ask button; no money line, no retainer figure ($3,150 is nowhere), never "Half" or "Inside thirty days the whole of it..."');
    const pinv = await open(on, { invite: Object.assign({}, po, { hold: { mode: 'ask', hours: 48, until: null } }) }, INV);
    const pt = await bodyText(pinv.page);
    check(/\$12,195/.test(pt) && !!(await pinv.page.$('#eo-askbtn')) && !/Half, |\$3,150|Inside thirty days the whole|retainer/i.test(pt), 'an Invitation, price only: the same: the price and the Ask button, no money line, no retainer figure');
    await pinv.ctx.close();
  }

  console.log('THE CALM SUMMARY (part of the words and the hash)');
  {
    const pol = on;      // the calm summary is part of the words since the restage of Dec 22: the one preview copy carries it
    const PW = JSON.parse(/<script type="application\/json" id="lf-hold-words">([\s\S]*?)<\/script>/.exec(fs.readFileSync(path.join(copy, 'elopement-offer.html'), 'utf8'))[1]).polish;
    check(fs.readFileSync(path.join(ROOT, 'elopement-offer.html'), 'utf8').indexOf('See each tax') < 0, 'OFF: the committed page carries no word of it');
    // The engine's 2027 answer as the Forge describes it: four itemised rows, and summary_lines beside them.
    const four = [{ label: 'The Vow', cents: 495000 }, { label: 'Georgia sales tax (8%)', cents: 39600 }, { label: 'Lumpkin County hotel-motel tax (8%)', cents: 39600 }, { label: 'Georgia hotel-motel fee ($5 a night)', cents: 1000 }];
    const three = [{ label: 'The Vow', cents: 495000 }, { label: 'Taxes & fees', cents: 80200 }, { label: 'Total', cents: 575200 }];
    const base = { staged_terms: TERMS, modes: ['deposit'], hold: { state: 'none', until: null, hours: 48 }, lines: four, total_cents: 575200 };
    const read = (page) => page.evaluate(() => { const q = (s) => Array.prototype.map.call(document.querySelectorAll(s), (n) => n.textContent.replace(/\s+/g, ' ').trim());
      const d = document.querySelector('.eo-each'); return { h: q('#eo-price-h'), rows: q('.eo-price:not(.eo-each .eo-price) li'), label: q('.eo-total__label')[0], sum: q('.eo-total__sum')[0], subs: q('.eo-sub'),
        each: d ? { open: d.open, summary: d.querySelector('summary').textContent, rows: Array.prototype.map.call(d.querySelectorAll('li'), (n) => n.textContent.replace(/\s+/g, ' ').trim()), drawn: d.querySelector('li').checkVisibility() } : null,   // a closed list keeps its boxes; checkVisibility() says whether it is shown
        lazy: Array.prototype.filter.call(document.querySelectorAll('.eo-photos img'), (i) => i.loading === 'lazy').length, imgs: document.querySelectorAll('.eo-photos img').length }; });
    {
      const { ctx, page } = await open(pol, { offer: offer(Object.assign({ summary_lines: three }, base)) }, OFFER);
      const s = await read(page);
      check(s.h.length === 0 && s.rows.join('|') === 'The Vow$4,950|Taxes & fees$802' && s.label === PW.total_label && s.label === 'Total' && s.sum === '$5,752',
        'the engine sends summary_lines: no heading; two rows in the engine\'s own labels, "Total", each amount the engine\'s with ".00" left off (' + s.rows.join(', ') + ', ' + s.label + ' ' + s.sum + ')');
      check(!s.subs.some((t) => /Taxes and fees included|All in/.test(t)) && !/The price, to the dollar|All in/.test(await bodyText(page)), 'neither "The price, to the dollar", "All in" nor "Taxes and fees included." is on the screen');
      check(s.each && s.each.open === false && s.each.drawn === false && s.each.summary === PW.see_each_tax && s.each.rows.join('|') === 'Georgia sales tax (8%)$396|Lumpkin County hotel-motel tax (8%)$396|Georgia hotel-motel fee ($5 a night)$10',
        'the engine\'s three tax rows (its package row is already above) are one tap away, closed when the page opens, under "' + PW.see_each_tax + '"');
      await page.click('.eo-each summary'); await page.waitForTimeout(200);
      check(await page.evaluate(() => document.querySelector('.eo-each li').checkVisibility()), 'tapped, the three rows are shown');
      check(s.imgs === 4 && s.lazy === 0, 'the four photographs under "Where it happens" load at once, none waits for the scroll');
      check((await T(page, '#eo-holdbtn')) === 'Hold our date', 'the Hold step stands under it as before');
      const held = await open(pol, { offer: offer(Object.assign({ summary_lines: three }, base, { hold: { state: 'authorized', until: '2027-01-10T17:00:00+00:00', hours: 48 }, due_today_cents: 73500 })) }, OFFER);
      check((await T(held.page, '#eo-paybtn')) === 'Sign and pay $735', 'the pay button drops ".00" by the same printer: "' + (await T(held.page, '#eo-paybtn')) + '"');
      await held.ctx.close();
      const odd2 = await open(pol, { offer: offer(Object.assign({ summary_lines: three }, base, { hold: { state: 'authorized', until: '2027-01-10T17:00:00+00:00', hours: 48 }, due_today_cents: 73550 })) }, OFFER);
      check((await T(odd2.page, '#eo-paybtn')) === 'Sign and pay $735.50', 'and keeps cents that are not zero: "' + (await T(odd2.page, '#eo-paybtn')) + '"');
      await odd2.ctx.close();
      await shot(page, 'calm-summary');
      await ctx.close();
    }
    {
      const odd = [{ label: 'The Vow', cents: 495050 }, { label: 'Taxes & fees', cents: 80208 }, { label: 'Total', cents: 575258 }];
      const { ctx, page } = await open(pol, { offer: offer(Object.assign({}, base, { summary_lines: odd, total_cents: 575258 })) }, OFFER);
      const s = await read(page);
      check(s.rows.join('|') === 'The Vow$4,950.50|Taxes & fees$802.08' && s.sum === '$5,752.58', 'cents that are not zero are printed to the cent, never rounded (' + s.rows.join(', ') + ', ' + s.sum + ')');
      await ctx.close();
    }
    {
      const { ctx, page } = await open(pol, { offer: offer(base) }, OFFER);
      const s = await read(page);
      check(s.h[0] === 'The price, to the dollar' && s.label === 'All in' && s.sum === '$5,752.00' && s.rows.length === 4 && !s.each, 'the engine sends no summary_lines: today\'s block exactly (the heading, the four rows with cents, "All in")');
      await ctx.close();
    }
    {
      const wrong = [{ label: 'The Vow', cents: 495000 }, { label: 'Taxes & fees', cents: 80200 }, { label: 'Total', cents: 575100 }];
      const { ctx, page } = await open(pol, { offer: offer(Object.assign({ summary_lines: wrong }, base)) }, OFFER);
      const s = await read(page);
      check(s.label === 'All in' && s.sum === '$5,752.00' && !s.each, 'summary_lines whose last row is not the engine\'s own total: today\'s block shows instead; the page adds nothing up and prints no second total');
      await ctx.close();
    }
  }

  console.log('THE BOX on the public forms, in the browser');
  for (const [srvPage, id] of [['/elopements', 'el-sms_opt_in'], ['/book', 'bk-sms_opt_in']]) {
    const base = 'http://127.0.0.1:' + on.address().port;
    const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true });
    await ctx.route('**/*', (r) => { const u = new URL(r.request().url()); return u.origin === base ? r.continue() : r.fulfill({ status: 200, contentType: 'text/plain', body: '' }); });
    const page = await ctx.newPage();
    await page.goto(base + srvPage, { waitUntil: 'load' }); await page.waitForTimeout(1200);
    if (!BOX) {
      const n = await page.evaluate(() => ({ boxes: document.querySelectorAll('[name="sms_opt_in"], .lf-sms, [name="sms_phone"]').length, posts: Array.prototype.map.call(document.forms, (f) => new FormData(f).has('sms_opt_in')).filter(Boolean).length, forms: document.forms.length, words: /Text me about my inquiry/.test(document.body.innerText) }));
      check(n.forms >= 1 && n.boxes === 0 && n.posts === 0 && n.words === false, srvPage + ': THE BOX HELD BACK: after every script has run there is no box on the page and none of its ' + n.forms + ' form' + (n.forms === 1 ? '' : 's') + ' posts sms_opt_in');
      await ctx.close(); continue;
    }
    const s = await page.evaluate((i) => { const e = document.getElementById(i); if (!e) return null; const f = e.form; const fd = new FormData(f);
      return { checked: e.checked, required: e.required, name: f.getAttribute('name'), posted: fd.has('sms_opt_in'), box: e.getBoundingClientRect().width }; }, id);
    check(s && s.checked === false && s.required === false && s.posted === false && s.box >= 20, srvPage + ': after every script has run the box is still empty, not required, and an untouched form posts no sms_opt_in');
    await page.evaluate((i) => document.getElementById(i).click(), id);
    const posted = await page.evaluate((i) => new FormData(document.getElementById(i).form).get('sms_opt_in'), id);
    check(posted === 'yes', srvPage + ': ticked by a person, the form posts sms_opt_in=yes');
    await ctx.close();
  }
  check(errors.length === 0, 'no script error in any run' + (errors.length ? ': ' + errors[0] : ''));

  await browser.close(); off.close(); on.close();
  fs.rmSync(tmp, { recursive: true, force: true });
  console.log('\n' + passes + ' passed, ' + failures + ' failed');
  process.exit(failures ? 1 : 0);
}
main().catch((e) => { console.error(e); process.exit(2); });
