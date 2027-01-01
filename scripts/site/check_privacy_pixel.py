#!/usr/bin/env python3
"""The dark check for the /privacy words (scripts/site/privacy_pixel.py, branch dark/privacy-pixel).  python3 scripts/site/check_privacy_pixel.py
OFF, as committed: no hash set, no served file differs from main, the hash page is the module's.
THE WORDS: every staged sentence is in Counsel's memo letter for letter; no em dash in any of them.
ON, in private preview copies: alone, only privacy.html differs and the proposal line is NOT printed; with the quiet
pages on too, the proposal line is printed; the visible page differs from main's by exactly the sentences named."""
import html
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import privacy_pixel as PP
import quiet_pages as Q
import privacy_page as S1

fails = 0


def check(ok, what):
    global fails
    fails += 0 if ok else 1
    print(('  ok   ' if ok else '  FAIL ') + what)


def run(*a, **k):
    return subprocess.run(a, capture_output=True, text=True, **k)


def read(p):
    return open(p, encoding='utf-8').read()


def paras(t):
    t = t[t.index('lf-legal__text'):t.index('lf-legal-sign')]
    return [re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', p))).strip() for p in re.findall(r'<p>(.*?)</p>', t, flags=re.S)]


def built_without(*modules):
    """/privacy as the builder writes it with these switches' hashes taken out: a private copy, no preview flag."""
    with tempfile.TemporaryDirectory() as t2:
        o = os.path.join(t2, 'site')
        clean = {k: v for k, v in os.environ.items() if not k.startswith('LF_PREVIEW_')}      # no preview flag reaches this build
        r = run('sh', os.path.join(HERE, 'preview_copy.sh'), o, env=clean)
        assert r.returncode == 0, r.stdout[-300:]
        for mod in modules:
            mp = os.path.join(o, 'scripts', 'site', mod.__name__ + '.py')
            m = read(mp)
            line = [l for l in m.split('\n') if l.startswith('APPROVED_SHA256 = ')]
            assert len(line) == 1 and mod.sha256() in line[0]
            open(mp, 'w', encoding='utf-8').write(m.replace(line[0], 'APPROVED_SHA256 = None'))
        assert run('python3', 'scripts/site/build_v2.py', cwd=o, env=clean).returncode == 0
        return read(os.path.join(o, PP.PAGE))


# THE ONE PRIVACY PAGE (privacy_page.py, dark/privacy-page) works on top of this switch's page. Once it is approved, this
# check reads the page with the one privacy page taken out; check_privacy_page.py holds the page as committed.
LATER = [m for m in (S1,) if m.approved()]

if PP.approved():
    # APPROVED on this tree: the OFF rows cannot hold, so the same things are proven of the page AS COMMITTED.
    print('APPROVED, as committed (at %s)' % PP.sha256())
    check(PP.APPROVED_SHA256 == PP.sha256() and PP.on(), 'the switch is on at the approved hash')
    t0 = built_without(*LATER) if LATER else read(os.path.join(ROOT, PP.PAGE))
    committed = paras(t0)
    want = [w for w in PP.page_words() if Q.on() or w != PP.QUIET_LINE]
    check(committed == want, ('/privacy with the one privacy page taken out' if LATER else '/privacy as committed') + ' reads exactly as the hash page prints it, %d paragraphs in order' % len(want))
    check((PP.QUIET_LINE in committed) == Q.on(), 'the proposal line is %s, and the quiet pages are %s' % ('printed' if PP.QUIET_LINE in committed else 'not printed', 'on' if Q.on() else 'off'))
    check(not any(g in t0 for g in ('Period.', "That's it.", 'for one purpose', 'No personal data is sold', 'Microsoft', 'Clarity')), 'not on the committed page: "Period.", "That\'s it.", "for one purpose", "No personal data is sold", Microsoft, Clarity')
    main_head = run('git', 'show', 'main:' + PP.PAGE, cwd=ROOT).stdout
    b = run('python3', os.path.join(HERE, 'build_v2.py'), cwd=ROOT)
    dirty = [l for l in run('git', 'status', '--short', cwd=ROOT).stdout.split('\n') if l.strip() and not l.strip().endswith('.py')]
    check(b.returncode == 0 and dirty == [], 'a rebuild leaves every served file as it stands' + (': ' + dirty[0] if dirty else ''))
    check(read(PP.HASH_PAGE) == PP.hash_page() and PP.sha256() in read(PP.HASH_PAGE), 'the hash page is what the module writes')
else:
    print('OFF, as committed')
    check(PP.APPROVED_SHA256 is None and not PP.on(), 'the switch is off and no hash is approved')
    # Only the pages this switch can touch are compared with main: a row that compares the WHOLE tree with main goes
    # falsely red the day this branch meets another that is ahead of main by its own pages (the lesson of Dec 26).
    changed = [f for f in [PP.PAGE] if run('git', 'show', 'main:' + f, cwd=ROOT).stdout != read(os.path.join(ROOT, f))]
    check(changed == [], 'the pages this switch can touch are main\'s, byte for byte: ' + ', '.join([PP.PAGE]) + ('; DIFFER: ' + ', '.join(changed) if changed else ''))
    check(read(PP.HASH_PAGE) == PP.hash_page() and PP.sha256() in read(PP.HASH_PAGE) and 'PROPOSED' in read(PP.HASH_PAGE), 'the hash page is what the module writes, says PROPOSED, and names ' + PP.sha256())

print('THE WORDS')
memo = read(PP.MEMO)
for i, s_ in enumerate(PP.page_words()):
    check(('%d. %s' % (i + 1, s_)) in memo, 'paragraph %d is in Counsel\'s memo letter for letter, in that place: "%s..."' % (i + 1, s_[:60]))
staged = [PP.NEW_2, PP.NEW_5] + PP.NEW_7 + [PP.QUIET_LINE, PP.TEXTS]
check(not any('\u2014' in s_ or '\u2013' in s_ for s_ in staged), 'no dash of either long kind in any staged sentence')
check(not any(w in ' '.join(PP.page_words()) for w in ('Microsoft', 'Clarity')), 'the page names neither Microsoft nor Clarity')
check(all(c in memo for c in PP.CONDITIONS), 'the five things he must confirm are Counsel\'s list, letter for letter')

print('THE TEXT-MESSAGE PARAGRAPH AND THE CHECKOUT BRANCHES (read by git show; nothing there is touched)')
HASHES = {'origin/dark/checkout-hold': ('0db0247ced971595e00d3b7ad979a9086079b353060b69cc252fb0748173e8aa', '2806f8886981b7111c2a17d14acc095c0636d8cda59b687893fad1c1228c3ba2'),
          'origin/dark/checkout-paragraph': ('6f338c6fab699cdc0f0bd6eb153436429a5e19d171bf81be1ebef111b6dcaddf', '3dbfbaf47b6b67cbfc7c61941fd05dbf2194b43ced8bd5e0d875a0af31a531f1')}
for ref, (h1, h2) in HASHES.items():
    p1 = run('git', 'show', ref + ':docs/briefs/2026-12-21-checkout-hold-hash-page.md', cwd=ROOT).stdout
    p2 = run('git', 'show', ref + ':docs/briefs/2026-12-24-checkout-hold-alt-line-hash-page.md', cwd=ROOT).stdout
    if not p1:
        print('  --   %s is not on this machine\'s refs; skipped' % ref)
        continue
    check(PP.TEXTS in p1 and PP.TEXTS in p2, ref + ': its two hash pages carry the same text-message paragraph, letter for letter')
    check(h1 in p1 and h2 in p2, ref + ': its two hashes stand as they were (%s..., %s...)' % (h1[:8], h2[:8]))
import importlib
os.environ['LF_PREVIEW_PRIVACY'] = '1'
PV = importlib.reload(PP)
def page_before():
    """/privacy as the builder writes it with THIS switch off. Before approval that is the committed page. On an approved
    tree the committed page already carries the words, so it is built in a private copy with the hash taken out."""
    if not PP.approved():
        return read(os.path.join(ROOT, PP.PAGE))
    return built_without(PP, *LATER)


src = page_before()
# Is the checkout (Go 2) on in this tree? Then the builder itself prints the text-message paragraph on /privacy, once,
# whatever this switch does, and the "Go 2 first" case below is no longer a simulation: it is this tree.
try:
    import checkout_hold as _H
    GO2 = _H.on()
except Exception:
    GO2 = False
check(PP.OLD_5 in src and PP.OLD_7 in src and src.count(PP.TEXTS) == (1 if GO2 else 0), 'with this switch off the builder still writes the old page (the never-share sentence, the cookies sentence, ' + ('and the text-message paragraph once, printed by the checkout, which is on in this tree' if GO2 else 'no text-message paragraph') + '): the switch alone makes the change')
first = src if GO2 else src.replace(PP.LAST_START, PP.P % PP.TEXTS + PP.LAST_START, 1)   # the page as Go 2 would hand it over
check(PV.apply(PP.PAGE, first).count(PP.TEXTS) == 1 and PV.apply(PP.PAGE, first) == PV.apply(PP.PAGE, src), ('with Go 2 on in this tree' if GO2 else 'if Go 2 goes on first') + ', the paragraph prints ONCE and the page is the same page')
del os.environ['LF_PREVIEW_PRIVACY']
importlib.reload(PP)

old = paras(run('git', 'show', 'main:' + PP.PAGE, cwd=ROOT).stdout) if not PP.approved() else None
if PP.approved():
    print('\ncheck_privacy_pixel: %d failed' % fails)
    sys.exit(1 if fails else 0)
with tempfile.TemporaryDirectory() as tmp:
    # BOTH STATES ARE PROVEN ON EVERY TREE. Before the quiet pages are approved: the page alone (quiet off), then with the
    # quiet preview flag (quiet on). Once they are approved on this tree they are on in every build, so: the page as it
    # will ship (quiet on), then the same with the quiet pages' hash TAKEN OUT in the private copy (quiet off).
    cases = ((('ON, the quiet pages approved and on', ['LF_PREVIEW_PRIVACY=1'], True, False), ('ON, the quiet pages\' hash taken out in the private copy', ['LF_PREVIEW_PRIVACY=1'], False, True))
             if Q.approved() else (('ON alone', ['LF_PREVIEW_PRIVACY=1'], False, False), ('ON with the quiet pages', ['LF_PREVIEW_PRIVACY=1', 'LF_PREVIEW_QUIET=1'], True, False)))
    for label, flags, quiet, unset in cases:
        out = os.path.join(tmp, 'q' if quiet else 'a')
        p = run('sh', os.path.join(HERE, 'preview_copy.sh'), out, *flags)
        if unset and p.returncode == 0:
            qp = os.path.join(out, 'scripts', 'site', 'quiet_pages.py')
            src = read(qp)
            line = [l for l in src.split('\n') if l.startswith('APPROVED_SHA256 = ')]
            assert len(line) == 1 and Q.sha256() in line[0]
            open(qp, 'w', encoding='utf-8').write(src.replace(line[0], 'APPROVED_SHA256 = None'))
            p = run('python3', 'scripts/site/build_v2.py', cwd=out, env=dict(os.environ, LF_PREVIEW_PRIVACY='1'))
        print(label + ', in a private preview copy')
        check(p.returncode == 0, 'the preview copy builds' + ('' if p.returncode == 0 else ': ' + p.stdout[-200:]))
        if p.returncode:
            continue
        differ = sorted(f for f in os.listdir(out) if f.endswith('.html') and (not os.path.exists(os.path.join(ROOT, f)) or read(os.path.join(ROOT, f)) != read(os.path.join(out, f))))
        # What differs from the COMMITTED pages: /privacy always; the quiet pair when this case turns them on over a tree
        # where they are off; /proposals and the proposal guide when this case turns them off over a tree where they are on (it is tagged again).
        want = sorted([PP.PAGE] + (list(Q.PAGES) if quiet and not Q.approved() else []) + ([Q.PAGE, Q.GUIDE] if unset else []))
        check(differ == want, 'the pages that differ from the committed ones: ' + ', '.join(differ))
        new = paras(read(os.path.join(out, PP.PAGE)))
        expect = []
        for t in old:
            if t == PP.OLD_2:
                expect.append(PP.NEW_2)
            elif t == PP.OLD_5:
                expect.append(PP.NEW_5)
            elif t == PP.OLD_7:
                expect += PP.NEW_7 + ([PP.QUIET_LINE] if quiet else [])
            elif PP.OLD_8_PART in t:
                expect += [PP.TEXTS, t.replace(PP.OLD_8_PART, PP.NEW_8_PART)]
            else:
                expect.append(t)
        if quiet:
            check(new == PP.page_words(), 'the page reads exactly as the hash page prints it, thirteen paragraphs in order')
        check(new == expect, '/privacy reads as main\'s, paragraph for paragraph, but for the sentences named (%d paragraphs, were %d)' % (len(new), len(old)))
        check((PP.QUIET_LINE in new) == quiet, 'the proposal line is ' + ('printed: the quiet pages are on' if quiet else 'NOT printed: the quiet pages are off, so it would be untrue'))
        t = read(os.path.join(out, PP.PAGE))
        check(not any(g in t for g in ('Period.', "That's it.", 'for one purpose', 'No personal data is sold', 'Microsoft', 'Clarity')), 'not on the page: "Period.", "That\'s it.", "for one purpose", "No personal data is sold", Microsoft, Clarity')
        check(all('href="https://%s"' % a in t for a in PP.ADDRESSES), 'the two addresses open as links')
        head = lambda x: x[:x.index('<main')]
        check(head(t) == head(read(os.path.join(ROOT, PP.PAGE))), 'nothing above the page\'s words moved: the same head, the same Tag Manager, the same header')

print('\ncheck_privacy_pixel: %d failed' % fails)
sys.exit(1 if fails else 0)
