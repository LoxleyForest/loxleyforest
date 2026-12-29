#!/usr/bin/env python3
"""The dark check for the proposal page's own form (scripts/site/proposal_form.py, branch dark/proposal-form).
  python3 scripts/site/check_proposal_form.py
BOTH SIDES ARE BUILT ON EVERY TREE. Before approval: the old site is this tree, the new one a private preview copy.
Once approved: the new site is this tree as committed, and the old one is built in a private copy with the hash taken
out and no preview flag. Every row is read between the two, so no row leans on main or ends early.
It proves: exactly two served files differ, /proposals and its confirmation page; /proposals is the old page but for
the form and the one line above it; the form asks the Writer's five questions in order and nothing else; what leaves is
gone; what the booking server reads is as the Forge named it; the page is still quiet; the confirmation page is the old
one but for its one line; /book, the landing pages and /success keep theirs."""
import html
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import proposal_form as PF
import quiet_pages as Q

fails = 0


def check(ok, what):
    global fails
    fails += 0 if ok else 1
    print(('  ok   ' if ok else '  FAIL ') + what)


def run(*a, **k):
    return subprocess.run(a, capture_output=True, text=True, **k)


def read(p):
    return open(p, encoding='utf-8').read()


def vis(t):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style)[^>]*>.*?</\1>|<!--.*?-->', ' ', t, flags=re.S)))).strip()


def form_of(t):
    return re.search(r'<form\b.*?</form>', t, flags=re.S).group(0)


CLEAN = {k: v for k, v in os.environ.items() if not k.startswith('LF_PREVIEW_')}
APPROVED = PF.approved()
b = run('python3', os.path.join(HERE, 'build_v2.py'), cwd=ROOT, env=CLEAN)
dirty = [l for l in run('git', 'status', '--short', cwd=ROOT).stdout.split('\n') if l.strip()]
print(('APPROVED, as committed (at %s)' % PF.sha256()) if APPROVED else 'OFF, as committed')
check((PF.APPROVED_SHA256 == PF.sha256() and PF.on()) if APPROVED else (PF.APPROVED_SHA256 is None and not PF.on()), 'the switch is ' + ('on at the approved hash' if APPROVED else 'off and no hash is approved'))
check(b.returncode == 0 and dirty == [], 'a rebuild leaves every file as committed' + (': ' + dirty[0] if dirty else ''))
check(read(PF.HASH_PAGE) == PF.hash_page() and PF.sha256() in read(PF.HASH_PAGE), 'the hash page is what the module writes, and names ' + PF.sha256())
W = PF.WORDS
check(not any('—' in v or '–' in v for v in W.values()), 'no dash of either long kind in the words')
check(not re.search(r'\b(text you|newsletter|subscribe|sms)\b', ' '.join(W.values()), flags=re.I), 'the words offer no text message and no newsletter')

with tempfile.TemporaryDirectory() as tmp:
    if APPROVED:
        old = os.path.join(tmp, 'off')
        r = run('sh', os.path.join(HERE, 'preview_copy.sh'), old, env=CLEAN)
        mp = os.path.join(old, 'scripts', 'site', 'proposal_form.py')
        m = read(mp)
        line = [l for l in m.split('\n') if l.startswith('APPROVED_SHA256 = ')]
        assert r.returncode == 0 and len(line) == 1 and PF.sha256() in line[0]
        open(mp, 'w', encoding='utf-8').write(m.replace(line[0], 'APPROVED_SHA256 = None'))
        ok = run('python3', 'scripts/site/build_v2.py', cwd=old, env=CLEAN).returncode == 0
        new, label = ROOT, 'ON, as committed, against the old site built in a private copy with the hash taken out'
    else:
        new = os.path.join(tmp, 'on')
        ok = run('sh', os.path.join(HERE, 'preview_copy.sh'), new, 'LF_PREVIEW_PROPOSAL_FORM=1', env=CLEAN).returncode == 0
        old, label = ROOT, 'ON, in a private preview copy'
    print(label)
    check(ok, 'both sites build')
    if ok:
        served = sorted(f for f in os.listdir(new) if f.endswith('.html')) + ['llms.txt', 'sitemap.xml', 'css/v2-pages.css', 'js/global.js']
        differ = sorted(f for f in served if not os.path.exists(os.path.join(old, f)) or read(os.path.join(old, f)) != read(os.path.join(new, f)))
        check(differ == sorted([PF.PAGE, PF.LANDING]), 'exactly two served files differ: ' + ', '.join(differ))
        a, c = read(os.path.join(old, PF.PAGE)), read(os.path.join(new, PF.PAGE))
        fa, fc = form_of(a), form_of(c)
        check('Which treehouse?' in fa and 'What brings you to Loxley?' in fa and PF.OLD_ABOVE in a, 'the old /proposals still asks "Which treehouse?" and "What brings you to Loxley?": the switch alone makes the change')
        check(a.replace(fa, '<FORM>').replace(PF.OLD_ABOVE, '<ABOVE>') == c.replace(fc, '<FORM>').replace(W['above_the_form'], '<ABOVE>'), '/proposals is the old page byte for byte but for the form and the one line above it (the card, its prices, the header, the script that fills the ad click)')
        v = vis(c[c.index('id="inquiry"'):c.index('</form>')])
        order = [W['above_the_form'], W['q1_name'], W['q2_email'], W['q3_phone'], W['q4_nights'], W['q4_arriving'], W['q4_leaving'], W['q4_helper'], W['q5_secret'], W['q5_helper'], W['button']]
        at = [v.find(x) for x in order]
        check(all(i >= 0 for i in at) and at == sorted(at), 'the form reads the Writer\'s lines, every one, in his order')
        said = vis(fc).replace("Don't fill this out:", '').strip()
        check(said == ' '.join(order[1:]), 'and NOTHING else is said in the form: "' + said[:60] + '..."')
        gone = [o for o in PF.OUT if o in c]
        check(gone == [] and 'select' not in fc.lower(), 'gone from /proposals: ' + ', '.join('"%s"' % o for o in PF.OUT[:4]) + ' and the rest of the stay form\'s labels; no pick-list is left' + (': STILL THERE ' + ', '.join(gone) if gone else ''))
        fields = [(t, dict(re.findall(r'([\w-]+)="([^"]*)"', x)).get('name'), dict(re.findall(r'([\w-]+)="([^"]*)"', x)).get('type', t), 'required' in x) for t, x in re.findall(r'<(input|textarea)\b([^>]*)>', fc)]
        shown = [(n, ty, rq) for _t, n, ty, rq in fields if ty != 'hidden' and n != 'bot-field']
        check(shown == [('name', 'text', True), ('email', 'email', True), ('phone', 'tel', False), ('checkin', 'date', False), ('checkout', 'date', False), ('message', 'textarea', False)], 'six boxes: name and email required; phone, the two dates and the secret are not')
        hid_old = re.findall(r'<input type="hidden" name="([^"]+)"', fa)
        hid_new = re.findall(r'<input type="hidden" name="([^"]+)"', fc)
        check(hid_new == hid_old + ['occasion'] and 'name="form-name" value="booking-inquiry"' in fc and 'name="occasion" value="proposal"' in fc and 'name="treehouse"' not in fc and 'name="referral"' not in fc,
              'what the booking server reads: the same Netlify form "booking-inquiry", every hidden field the stay form carries (the page, the ad click, the road in), plus the hidden marker occasion = proposal; no treehouse, no referral')
        check(re.search(r'<form[^>]*name="booking-inquiry"[^>]*data-netlify="true"[^>]*data-netlify-honeypot="bot-field"[^>]*action="/success-proposal.html"', fc) is not None and "name=\"bot-field\"" in fc, 'it posts to Netlify with the honeypot and lands on the proposal form\'s own page')
        marks = [m for m in Q.TAG_MARKS if m in c] + [m for m in Q.TAG_MARKS if m in read(os.path.join(new, PF.LANDING))]
        check(marks == [] and Q.REFERRER in c and 'content="noindex' in c, 'STILL QUIET: no advertising or analytics tag on /proposals or its confirmation page; no referrer sent; noindex')
        check(not re.search(r'sms_opt_in|lf-sms|newsletter|name="list"', fc), 'no text-message box and no newsletter box in the form')
        la, lc = read(os.path.join(old, PF.LANDING)), read(os.path.join(new, PF.LANDING))
        check(la.replace('<p class="lf-lead">%s</p>' % PF.OLD_AFTER, '<p class="lf-lead">%s</p>' % W['after_sending'], 1) == lc and la != lc, 'the confirmation page is the old one byte for byte but for its one line: "%s"' % W['after_sending'])
        for f in ('book.html', 'success.html', 'romantic-getaways-near-atlanta.html', 'where-to-propose-north-georgia.html'):
            t = read(os.path.join(new, f))
            check(t == read(os.path.join(old, f)) and W['button'] not in t and W['after_sending'] not in t, f + ' is untouched: it keeps the stay form or its own line')
        env = dict(CLEAN) if APPROVED else dict(CLEAN, LF_PREVIEW_PROPOSAL_FORM='1')
        f2 = run('python3', 'scripts/site/check_forms.py', cwd=new, env=env)
        check(f2.returncode == 0 and 'quiet page, uncounted on purpose' in f2.stdout, 'the forms check on the new site: ' + f2.stdout.strip().split('\n')[-1][:150])
        g2 = run('python3', 'scripts/ensure_gtm.py', '--check', cwd=new, env=env)
        check(g2.returncode == 0 and '2 quiet pages carry none' in g2.stdout, 'the deploy step on the new site: ' + g2.stdout.strip().split('\n')[-1][:120])

print('\ncheck_proposal_form: %d failed' % fails)
sys.exit(1 if fails else 0)
