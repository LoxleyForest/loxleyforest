#!/usr/bin/env python3
"""The dark check for cuts B and C on branch dark/cut-a (scripts/site/cut_b.py, cut_c.py).  python3 scripts/site/check_cut_bc.py
OFF, as committed: no hash set, no served file differs from main, a rebuild changes nothing, each hash page is its module's.
THE WORDS: each new sentence is in Counsel's memo letter for letter (when the memo is on this machine).
ON, each alone and both together, in private preview copies: only the pages named differ, each by exactly the lines named."""
import html
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import cut_b as CB
import cut_c as CC

MEMO = os.path.join(os.path.dirname(ROOT), 'chief', 'docs', 'briefs', '2026-12-23-counsel-two-kills.md')
fails = 0


def check(ok, what):
    global fails
    fails += 0 if ok else 1
    print(('  ok   ' if ok else '  FAIL ') + what)


def run(*a, **k):
    return subprocess.run(a, capture_output=True, text=True, **k)


def read(p):
    return open(p, encoding='utf-8').read()


def visible(t):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<style[^>]*>.*?</style>', ' ', t, flags=re.S))))


if CB.approved() or CC.approved():
    print('check_cut_bc: a switch here is APPROVED; the proof of an approved tree is check_go.py')
    sys.exit(0)

print('OFF, as committed')
check(CB.APPROVED_SHA256 is None and not CB.on() and CC.APPROVED_SHA256 is None and not CC.on(), 'both switches are off and no hash is approved')
changed = [l for l in run('git', 'diff', '--name-only', 'main', '--', '*.html', 'css', 'js', 'images', 'llms.txt', 'sitemap.xml', 'robots.txt', 'netlify.toml', cwd=ROOT).stdout.split('\n') if l]
check(changed == [], 'no page, stylesheet, script or picture differs from main' + (': ' + ', '.join(changed) if changed else ''))
b = run('python3', os.path.join(HERE, 'build_v2.py'), cwd=ROOT)
dirty = [l for l in run('git', 'status', '--short', cwd=ROOT).stdout.split('\n') if l.strip()]
check(b.returncode == 0 and dirty == [], 'a rebuild leaves every file as committed' + (': ' + dirty[0] if dirty else ''))
for M, nm in ((CB, 'B'), (CC, 'C')):
    check(read(M.HASH_PAGE) == M.hash_page() and M.sha256() in read(M.HASH_PAGE), 'cut %s: its hash page is what the module writes, and names %s' % (nm, M.sha256()))
import ladder2027 as L
check(L.approved() and L.sha256() == L.APPROVED_SHA256, 'the ladder\'s approved hash still stands (%s...): these cuts touch none of its words' % L.sha256()[:8])
pages = sorted(f for f in os.listdir(ROOT) if f.endswith('.html'))
carry = sorted(f for f in pages if CC.SENTENCE in read(os.path.join(ROOT, f)))
check(carry == sorted(CC.NOTE_PAGES), 'today the guest sentence stands on five pages, the five the cut names: ' + ', '.join(carry))
e = read(os.path.join(ROOT, 'elopements.html'))
check(visible(e).count(CB.OLD) == CB.CARDS and CB.OLD not in read(os.path.join(ROOT, 'llms.txt')) and all(CB.OLD not in x for x in re.findall(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', e, flags=re.S)),
      'today the "Not included" line stands in the four cards on /elopements and nowhere else: not in the page\'s data for search engines, not in llms.txt')

print('THE WORDS ARE COUNSEL\'S')
if os.path.exists(MEMO):
    memo = read(MEMO)
    check(memo.count('> ' + CB.NEW[0] + '\n') == 1, 'cut B, the line below the cards: Counsel\'s exact text, letter for letter')
    check(memo.count('"' + CB.NEW[1] + '"') >= 1, 'cut B, the pizza sentence: Counsel\'s, letter for letter')
    check(memo.count('"' + CC.FAQ_FIRST + ' ' + CC.FAQ_NEW + '"') == 1, 'cut C, the FAQ answer: Counsel\'s two sentences, letter for letter')
else:
    print('  --   Counsel\'s memo is not on this machine: the words are held by the hashes alone')

FILES = pages + ['llms.txt', 'sitemap.xml'] + [d + '/' + f for d in ('css', 'js') for f in sorted(os.listdir(os.path.join(ROOT, d))) if os.path.isfile(os.path.join(ROOT, d, f))]


def preview(flags, what):
    tmp = tempfile.mkdtemp()
    out = os.path.join(tmp, 'site')
    p = run('sh', os.path.join(HERE, 'preview_copy.sh'), out, *flags)
    check(p.returncode == 0, what + ': the preview copy builds')
    return out if p.returncode == 0 else None


def differing(out):
    return [f for f in FILES if read(os.path.join(ROOT, f)) != read(os.path.join(out, f))]


def b_rows(c, a, what):
    v = visible(c)
    check(CB.OLD not in v and 'class="lf-pkg__not"' not in c, what + ': no card carries the "Not included" line')
    new = ' '.join(CB.NEW)
    check(v.count(new) == 1 and c.count(CB.ANCHOR + CB.NEW_HTML) == 1, what + ': the new line stands once, directly under "Each is for the two of you and up to six guests."')
    cards_end, anchor = c.rindex('</article>', 0, c.index(CB.ANCHOR)), c.index(CB.ANCHOR)
    check(visible(c[cards_end:anchor]).strip() == '', what + ': no other text stands between the cards and those two lines (Counsel\'s condition)')
    check(c.count('paid at the winery') == a.count('paid at the winery') and a.count('paid at the winery') >= 2, what + ': "paid at the winery" stays in its cards, as many times as on main (%d)' % a.count('paid at the winery'))


print('CUT B ALONE, in a private preview copy')
out = preview(['LF_PREVIEW_CUT_B=1'], 'cut B')
if out:
    check(differing(out) == ['elopements.html'], 'exactly one served file differs: elopements.html')
    a, c = e, read(os.path.join(out, 'elopements.html'))
    old = CB.OLD_HTML if CB.OLD_HTML in a else CB.OLD_HTML_PLAIN
    check(a.replace(old, '').replace(CB.ANCHOR, CB.ANCHOR + CB.NEW_HTML, 1) == c, 'the page is main\'s with the four card lines out and the one line in, and not a byte else')
    b_rows(c, a, 'cut B')

print('CUT C ALONE, in a private preview copy')
out = preview(['LF_PREVIEW_CUT_C=1'], 'cut C')
if out:
    check(differing(out) == sorted(CC.NOTE_PAGES), 'exactly five served files differ, the five named: ' + ', '.join(differing(out)))
    for f in CC.NOTE_PAGES:
        a, c = read(os.path.join(ROOT, f)), read(os.path.join(out, f))
        want = a.replace(CC.NOTE_HTML, '', 1)
        if f == CC.FAQ_PAGE:
            want = want.replace(CC.FAQ_OLD_HTML, CC.FAQ_NEW_HTML, 1)
        check(want == c and CC.SENTENCE not in c, f + ': main\'s page with the form note out' + (' and the FAQ answer\'s second sentence replaced' if f == CC.FAQ_PAGE else '') + ', and not a byte else')
        check('name="guest_count"' in c and '2 to 6 guests' in c, f + ': the guest-count field and its two choices are as they were')
    c = read(os.path.join(out, 'elopements.html'))
    check(visible(c).count(CC.FAQ_FIRST + ' ' + CC.FAQ_NEW) == 1, '/elopements: the answer to "%s" reads "%s %s"' % (CC.FAQ_QUESTION, CC.FAQ_FIRST, CC.FAQ_NEW))
    check(all(CC.SENTENCE not in read(os.path.join(out, f)) for f in pages), 'the sentence is on no page')

print('B AND C TOGETHER (and Cut A, if it is in this tree), in a private preview copy')
flags = ['LF_PREVIEW_CUT_B=1', 'LF_PREVIEW_CUT_C=1'] + (['LF_PREVIEW_CUT_A=1'] if os.path.exists(os.path.join(HERE, 'cut_a.py')) else [])
out = preview(flags, 'together')
if out:
    check(differing(out) == sorted(CC.NOTE_PAGES), 'the same five files differ and no other')
    c = read(os.path.join(out, 'elopements.html'))
    b_rows(c, e, 'together')
    check(CC.SENTENCE not in c and visible(c).count(CC.FAQ_NEW) == 1, 'together: the guest sentence is gone and Counsel\'s stands once')
    for cmd in (['python3', 'scripts/site/check_forms.py'], ['python3', 'scripts/site/check_elopements_schema.py'], ['python3', 'scripts/site/check_pseo.py']):
        r = run(*cmd, cwd=out, env=dict(os.environ, **dict(x.split('=') for x in flags)))
        check(r.returncode == 0, 'together, in the preview copy, %s: %s' % (os.path.basename(cmd[1]), (r.stdout.strip().split('\n') or [''])[-1][:80]))

print('\ncheck_cut_bc: %d failed' % fails)
sys.exit(1 if fails else 0)
