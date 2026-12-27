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


print('OFF, as committed')
check(PP.APPROVED_SHA256 is None and not PP.on(), 'the switch is off and no hash is approved')
changed = [l for l in run('git', 'diff', '--name-only', 'main', '--', '*.html', 'css', 'js', 'images', 'llms.txt', 'sitemap.xml', 'robots.txt', 'netlify.toml', cwd=ROOT).stdout.split('\n') if l]
check(changed == [], 'no page, stylesheet, script or picture differs from main' + (': ' + ', '.join(changed) if changed else ''))
check(read(PP.HASH_PAGE) == PP.hash_page() and PP.sha256() in read(PP.HASH_PAGE) and 'PROPOSED' in read(PP.HASH_PAGE), 'the hash page is what the module writes, says PROPOSED, and names ' + PP.sha256())

print('THE WORDS')
memo = read(PP.MEMO)
staged = [PP.NEW_5] + PP.NEW_7 + [PP.QUIET_LINE]
for s in staged:
    check(s in memo, 'in Counsel\'s memo letter for letter: "' + s[:70] + '..."')
check('change "%s" to "%s"' % (PP.OLD_8_PART, PP.NEW_8_PART) in memo and 'delete "That\'s it."' in memo, 'the two small changes are the memo\'s: the removal words, and "That\'s it." deleted')
check(not any('—' in s or '–' in s for s in staged), 'no dash of either long kind in any staged sentence')
check(all(c.split(' (the builder')[0].rstrip('.') in memo.replace('\n', ' ') for c in PP.CONDITIONS), 'the three things he must confirm are Counsel\'s OWNER CONFIRMS notes')

old = paras(read(os.path.join(ROOT, PP.PAGE)))
with tempfile.TemporaryDirectory() as tmp:
    for label, flags, quiet in (('ON alone', ['LF_PREVIEW_PRIVACY=1'], False), ('ON with the quiet pages', ['LF_PREVIEW_PRIVACY=1', 'LF_PREVIEW_QUIET=1'], True)):
        out = os.path.join(tmp, 'q' if quiet else 'a')
        p = run('sh', os.path.join(HERE, 'preview_copy.sh'), out, *flags)
        print(label + ', in a private preview copy')
        check(p.returncode == 0, 'the preview copy builds' + ('' if p.returncode == 0 else ': ' + p.stdout[-200:]))
        if p.returncode:
            continue
        differ = sorted(f for f in os.listdir(out) if f.endswith('.html') and (not os.path.exists(os.path.join(ROOT, f)) or read(os.path.join(ROOT, f)) != read(os.path.join(out, f))))
        want = sorted([PP.PAGE] + (list(Q.PAGES) if quiet else []))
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
            else:
                expect.append(t.replace(PP.OLD_8_PART, PP.NEW_8_PART))
        check(new == expect, '/privacy reads as main\'s, paragraph for paragraph, but for the sentences named (%d paragraphs, were %d)' % (len(new), len(old)))
        check((PP.QUIET_LINE in new) == quiet, 'the proposal line is ' + ('printed: the quiet pages are on' if quiet else 'NOT printed: the quiet pages are off, so it would be untrue'))
        t = read(os.path.join(out, PP.PAGE))
        check(not any(g in t for g in ('Period.', "That's it.", 'for one purpose', 'No personal data is sold')), 'gone from the page: "Period.", "That\'s it.", "for one purpose", "No personal data is sold"')
        check(all('href="https://%s"' % a in t for a in PP.ADDRESSES), 'the four addresses open as links')
        head = lambda x: x[:x.index('<main')]
        check(head(t) == head(read(os.path.join(ROOT, PP.PAGE))), 'nothing above the page\'s words moved: the same head, the same Tag Manager, the same header')

print('\ncheck_privacy_pixel: %d failed' % fails)
sys.exit(1 if fails else 0)
