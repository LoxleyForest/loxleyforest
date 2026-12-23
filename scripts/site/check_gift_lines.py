#!/usr/bin/env python3
"""The dark check for branch dark/gift-lines: the six /gift lines without the champagne words (gift_lines.py) and the
giveaway's one dated line (giveaway_note.py).  python3 scripts/site/check_gift_lines.py

OFF, as committed: no hash set, no built file differs from main, a rebuild changes nothing.
ON, in a private preview copy (never committed): only gift.html, gift-card.html and giveaway.html differ; every changed
line on the gift pages is one of Counsel's six, letter for letter as his memo's table has it (when the memo is at hand);
no gift page names champagne, wine or a toast; the giveaway page gains exactly one line, Counsel's, above the rules, and
not one word of the rules or their approved hash moves.
"""
import html
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import gift_lines as GL
import giveaway_note as GN

MEMO = os.path.join(os.path.dirname(ROOT), 'chief', 'docs', 'briefs', '2026-12-22-counsel-hold-pair-and-gift.md')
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


if GL.approved() or GN.approved():
    print('check_gift_lines: a switch here is APPROVED; the proof of an approved tree is check_go.py')
    sys.exit(0)

print('OFF, as committed')
check(GL.APPROVED_SHA256 is None and not GL.on() and GN.APPROVED_SHA256 is None and not GN.on(), 'both switches are off and no hash is approved')
changed = [l for l in run('git', 'diff', '--name-only', 'main', '--', '*.html', 'css', 'js', 'images', 'llms.txt', 'sitemap.xml', 'robots.txt', 'netlify.toml', cwd=ROOT).stdout.split('\n') if l]
check(changed == [], 'no page, stylesheet, script or picture differs from main' + (': ' + ', '.join(changed) if changed else ''))
b = run('python3', os.path.join(HERE, 'build_v2.py'), cwd=ROOT)
dirty = [l for l in run('git', 'status', '--short', cwd=ROOT).stdout.split('\n') if l.strip()]
check(b.returncode == 0 and dirty == [], 'a rebuild leaves every file as committed' + (': ' + dirty[0] if dirty else ''))
check(read(GL.HASH_PAGE) == GL.hash_page() and GL.sha256() in read(GL.HASH_PAGE), 'the gift lines\' hash page is what the module writes, and names ' + GL.sha256())
check(read(GN.HASH_PAGE) == GN.hash_page() and GN.sha256() in read(GN.HASH_PAGE), 'the giveaway line\'s hash page is what the module writes, and names ' + GN.sha256())

print('THE WORDS ARE COUNSEL\'S')
if os.path.exists(MEMO):
    memo = read(MEMO)
    for _t, key, place, line, old, new in GL.SWAPS:
        check(memo.count('| %s | %s |' % (old, new)) == 1, 'line %d (%s): old and new are one row of Counsel\'s table, letter for letter' % (line, key))
    check(memo.count('"%s"' % GN.LINE) == 1, 'the giveaway line is Counsel\'s sentence, letter for letter')
else:
    print('  --   Counsel\'s memo is not on this machine: the words are held by the hashes alone')
for _t, key, place, line, old, new in GL.SWAPS:
    a, c = old.split(' '), new.split(' ')
    gone = [w for w in a if w not in c]
    check(set(gone) <= {'champagne', 'and'} and 'champagne' in gone and 'champagne' not in new.lower(), 'line %d: the words gone are %s; added: %s' % (line, ' '.join(gone), ' '.join(w for w in c if w not in a) or 'none'))

print('ON, in a private preview copy')
with tempfile.TemporaryDirectory() as tmp:
    out = os.path.join(tmp, 'site')
    p = run('sh', os.path.join(HERE, 'preview_copy.sh'), out, 'LF_PREVIEW_GIFT=1', 'LF_PREVIEW_GIVEAWAY_NOTE=1')
    check(p.returncode == 0, 'the preview copy builds')
    if p.returncode == 0:
        files = sorted(f for f in os.listdir(ROOT) if f.endswith('.html')) + ['llms.txt', 'sitemap.xml'] + [d + '/' + f for d in ('css', 'js') for f in sorted(os.listdir(os.path.join(ROOT, d))) if os.path.isfile(os.path.join(ROOT, d, f))]
        differ = [f for f in files if read(os.path.join(ROOT, f)) != read(os.path.join(out, f))]
        check(differ == ['gift-card.html', 'gift.html', 'giveaway.html'], 'of %d served files, exactly three differ: gift-card.html, gift.html, giveaway.html' % len(files) + ('' if differ == ['gift-card.html', 'gift.html', 'giveaway.html'] else ': ' + ', '.join(differ)))
        olds, news = [s[4] for s in GL.SWAPS], [s[5] for s in GL.SWAPS]
        for f in ('gift.html', 'gift-card.html'):
            a, c = read(os.path.join(ROOT, f)), read(os.path.join(out, f))
            back = c
            for o, n in zip(olds, news):
                back = back.replace(n, o).replace(html.escape(n, quote=False), html.escape(o, quote=False))
            check(back == a, f + ': put Counsel\'s six old lines back and the page is main\'s byte for byte, so nothing else moved')
            v = visible(c)
            hit = re.findall(r'champagne|\bwine\b|\btoast\b|mimosa|prosecco', v, flags=re.I)
            check(hit == [], f + ': no champagne, wine, toast, mimosa or prosecco in anything it holds' + (': ' + ', '.join(sorted(set(hit))) if hit else ''))
        a, c = read(os.path.join(ROOT, 'giveaway.html')), read(os.path.join(out, 'giveaway.html'))
        added = '\n      <p class="gw-kept"><em>%s</em></p>' % GN.LINE
        check(c.replace(added, '', 1) == a and c.count(GN.LINE) == 1, 'giveaway.html: one line more than main\'s, Counsel\'s, and every other byte is main\'s (the rules as published, champagne and all)')
        sec = c.index('class="lf-sec lf-light lf-legal gw"')
        check(sec < c.index(GN.LINE) < c.index('<h2>', sec), 'the line is first in the rules section, above its first heading')
        src = read(os.path.join(HERE, 'pages', 'giveaway.py'))
        w = src[src.index('\nWORDS = {'):src.index('\nWORDS.update(')]
        check(GN.LINE not in w and 'kept as they were published' not in w, 'the line is not in the giveaway\'s WORDS: the rules\' approved hash cannot move')
        for cmd in (['python3', 'scripts/site/check_giveaway.py'], ['node', 'scripts/site/check_gift.js']):
            r = run(*cmd, cwd=out, env=dict(os.environ, LF_PREVIEW_GIFT='1', LF_PREVIEW_GIVEAWAY_NOTE='1'))
            last = (r.stdout.strip().split('\n') or [''])[-1][:110]
            check(r.returncode == 0, 'in the preview copy, %s: %s' % (os.path.basename(cmd[1]), last))

print('\ncheck_gift_lines: %d failed' % fails)
sys.exit(1 if fails else 0)
