#!/usr/bin/env python3
"""The dark check for the Dec 26 batch's plain lines (scripts/site/batch26.py, branch dark/dec26).
OFF, as committed: no hash set, no served file differs from main, a rebuild changes nothing, the hash page is the module's.
THE WORDS: each new sentence is in Mick's order in the Chief's log, letter for letter (when the log is on this machine).
ON, in a private preview copy: only the named pages and the pages' stylesheet differ, each page by exactly its named
lines; put the old lines back and it is main's byte for byte; no live approved hash has moved."""
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import batch26 as B

LOG = os.path.join(os.path.dirname(ROOT), 'chief', 'docs', 'log.md')
fails = 0


def check(ok, what):
    global fails
    fails += 0 if ok else 1
    print(('  ok   ' if ok else '  FAIL ') + what)


def run(*a, **k):
    return subprocess.run(a, capture_output=True, text=True, **k)


def read(p):
    return open(p, encoding='utf-8').read()


def differs_from_main():
    """Served files that differ from main AS THE BUILDER WRITES IT TODAY. From 2026-12-25 the builder leaves the home
    page's gift band out (its own end date, build_v2.GIVE_BAND_UNTIL), so until main's file is rebuilt the home page
    here may differ from main's by exactly that one block and nothing else."""
    out = []
    for l in run('git', 'diff', '--name-only', 'main', '--', '*.html', 'css', 'js', 'images', 'llms.txt', 'sitemap.xml', 'robots.txt', 'netlify.toml', cwd=ROOT).stdout.split('\n'):
        if not l:
            continue
        if l == 'index.html':
            theirs = run('git', 'show', 'main:index.html', cwd=ROOT).stdout
            if re.sub(r'    <!-- ========== GIVE A STAY:.*?</script>\n\n', '', theirs, count=1, flags=re.S) == read(os.path.join(ROOT, 'index.html')) and 'id="give-a-stay"' in theirs:
                continue
        out.append(l)
    return out


if B.approved():
    print('check_batch26: APPROVED on this tree at %s; the proof of an approved tree is check_go.py' % B.sha256())
    sys.exit(0)

print('OFF, as committed')
check(B.APPROVED_SHA256 is None and not B.on(), 'the switch is off and no hash is approved')
changed = differs_from_main()
check(changed == [], 'no page, stylesheet, script or picture differs from main as the builder writes it today (the home page\'s dated gift band aside, which the builder leaves out since Dec 25)' + (': ' + ', '.join(changed) if changed else ''))
b = run('python3', os.path.join(HERE, 'build_v2.py'), cwd=ROOT)
dirty = [l for l in run('git', 'status', '--short', cwd=ROOT).stdout.split('\n') if l.strip()]
check(b.returncode == 0 and dirty == [], 'a rebuild leaves every file as committed' + (': ' + dirty[0] if dirty else ''))
check(read(B.HASH_PAGE) == B.hash_page() and B.sha256() in read(B.HASH_PAGE), 'the hash page is what the module writes, and names ' + B.sha256())
for mod in ('ladder2027', 'elopements_air', 'writer_words', 'pictures22', 'holiday_banner', 'giveaway_note', 'cut_a', 'cut_b', 'cut_c'):
    m = __import__(mod)
    check(m.APPROVED_SHA256 == m.sha256() and m.on(), '%s: its live approved hash still stands (%s...); this batch moves none' % (mod, m.sha256()[:8]))

print('THE WORDS ARE HIS')
if os.path.exists(LOG):
    log = read(LOG)
    i = log.index("MICK'S ORDER OF 10:2")
    entry = log[i:log.index('\n## ', i)]
    k = log.find("MICK'S RULINGS OF 10:41 AM, Dec 23")
    rulings = log[k:log.index('\n## ', k)] if k >= 0 else ''
    k2 = log.find("MICK'S RULINGS OF 12:10 PM, Dec 23")
    rulings += log[k2:log.index('\n## ', k2)] if k2 >= 0 else ''
    for what, _f, old, new, _s in B.LINES:
        if old.startswith('Not a chatbot. ') and new == old[len('Not a chatbot. '):]:
            check('cut "Not a chatbot." on FAQ' in entry, what + ': his order is a cut, and the line is today\'s with only "Not a chatbot." gone')
        else:
            check(('"' + new) in (entry + rulings), what + ': "%s" is his, letter for letter from its opening quote mark (his order, or his answers of 10:41 AM)' % new)
else:
    print('  --   the Chief\'s log is not on this machine: the words are held by the hash alone')

print('THE GIFT BAND\'S LINE, BOTH CASES (the band has its own end date; the rule is only for that one line)')
gb = [l for l in B.LINES if l[4].startswith('<h2 class="lf-h2" id="gv-h">')]
check(len(gb) == 1, 'one line of the batch is the gift band\'s')
if gb:
    _w, _f, old, new, shell = gb[0]
    saved = B.PREVIEW
    B.PREVIEW = True
    try:
        with_band = 'x<section id="give-a-stay">' + shell.format(old) + '</section>y'
        got = B.apply('nothing.html', with_band)
        only = [l for l in B.LINES if l is gb[0]]
        keep = B.LINES[:]
        B.LINES[:] = only
        got = B.apply('index.html', with_band)
        check(got == 'x<section id="give-a-stay">' + shell.format(new) + '</section>y', 'the band is on the page (its date not yet passed, or set again): its line becomes "%s"' % new)
        got = B.apply('index.html', 'x<p>no band here</p>y')
        check(got == 'x<p>no band here</p>y', 'the builder has left the band out: that one line is passed over and nothing else is touched')
        stale = None
        try:
            B.apply('index.html', 'x<section id="give-a-stay"><h2 class="lf-h2" id="gv-h">Some other line.</h2></section>y')
        except SystemExit as e:
            stale = str(e)
        check(bool(stale) and 'stale' in stale, 'the band is on the page with a line that is not the one he changed: the build still stops, as for every other line')
        B.LINES[:] = keep
    finally:
        B.PREVIEW = saved
check(B.sha256() == '2a3dfb13da69af2b3b92c800379aa686c3c4af32e5a7c53265eae031e238e188', 'the plain lines\' hash is the one sent to him: 2a3dfb13...')

print('ON, in a private preview copy')
with tempfile.TemporaryDirectory() as tmp:
    out = os.path.join(tmp, 'site')
    p = run('sh', os.path.join(HERE, 'preview_copy.sh'), out, 'LF_PREVIEW_BATCH26=1')
    check(p.returncode == 0, 'the preview copy builds')
    if p.returncode == 0:
        pages = sorted(f for f in os.listdir(ROOT) if f.endswith('.html'))
        files = pages + ['llms.txt', 'sitemap.xml'] + [d + '/' + f for d in ('css', 'js') for f in sorted(os.listdir(os.path.join(ROOT, d))) if os.path.isfile(os.path.join(ROOT, d, f))]
        differ = [f for f in files if read(os.path.join(ROOT, f)) != read(os.path.join(out, f))]
        rated = sorted(f for f in pages if 'class="lf-rating"' in read(os.path.join(ROOT, f)))
        want = sorted(set([l[1] for l in B.LINES if l[1] != '*'] + B.FORM_PAGES + rated)) + ['css/v2-pages.css']
        check(differ == want, 'exactly these served files differ: ' + ', '.join(want) + ('' if differ == want else ' | BUT: ' + ', '.join(differ)))
        for f in want[:-1]:
            a, c = read(os.path.join(ROOT, f)), read(os.path.join(out, f))
            back = c
            for o, n in zip(B.RATING_OLD, B.RATING_NEW):
                back = back.replace(n, o)
            mine = [l for l in B.LINES if l[1] == f or (l[1] == '*' and f in B.FORM_PAGES)]
            for what, _f, old, new, shell in mine:
                for esc in (False, True):
                    o2, n2 = (B._esc(old), B._esc(new)) if esc else (old, new)
                    if back.count(shell.format(n2)) == 1 and shell.format(o2) in a:
                        back = back.replace(shell.format(n2), shell.format(o2), 1)
            check(back == a, f + ': put back %s and it is main\'s byte for byte' % (('its %d line%s' % (len(mine), '' if len(mine) == 1 else 's') if mine else '') + (' and ' if mine and f in rated else '') + ('the rating row\'s two spaces' if f in rated else '')))
            for what, _f, old, new, shell in mine:
                if shell.startswith('<h2 class="lf-h2" id="gv-h">') and 'id="give-a-stay"' not in a:
                    check('id="give-a-stay"' not in c and new not in c, what + ': the builder has left the band out (past its date), so there is no line to change and none is printed')
                    continue
                vis = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', c)).replace('&#x27;', "'")
                check(new in vis and (old not in vis or new in old or old in new), what + ': reads "%s"' % new)
        css_a, css_c = read(os.path.join(ROOT, 'css/v2-pages.css')), read(os.path.join(out, 'css/v2-pages.css'))
        check(css_c.startswith(css_a) and css_c[len(css_a):].strip().endswith(B.CSS.strip()), 'the stylesheet is main\'s with the rating row\'s two rules added at its end and nothing else')
        e = read(os.path.join(out, 'elopements.html'))
        check('The Crossing' in e and '$6,950' in e, '/elopements still names The Crossing, the $6,950 package: only the stay chapter on / and /experiences is renamed')
        for f in B.FORM_PAGES:
            c = read(os.path.join(out, f))
            check(c.count('<option value="just-us">Just us</option>') == 1 and c.count('<option value="2-6">1 to 6 guests</option>') == 1 and '2 to 6 guests' not in c, f + ': the guest field reads "Just us", then "1 to 6 guests", and still sends just-us and 2-6')
        bk = read(os.path.join(out, 'book.html'))
        check("The forest knows you're coming. We'll be in touch soon." in bk.replace('&#x27;', "'"), '/book\'s note after a booking keeps its words')
        for cmd in (['python3', 'scripts/site/check_give_a_stay.py'], ['python3', 'scripts/site/check_forms.py'], ['python3', 'scripts/site/check_elopements_schema.py'], ['python3', 'scripts/site/check_pseo.py'], ['python3', 'scripts/site/check_reviews.py']):
            r = run(*cmd, cwd=out, env=dict(os.environ, LF_PREVIEW_BATCH26='1'))
            check(r.returncode == 0, 'in the preview copy, %s: %s' % (os.path.basename(cmd[1]), (r.stdout.strip().split('\n') or [''])[-1][:80]))

print('\ncheck_batch26: %d failed' % fails)
sys.exit(1 if fails else 0)
