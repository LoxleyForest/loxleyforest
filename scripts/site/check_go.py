#!/usr/bin/env python3
"""AFTER A GO: the proof for a tree where a switch has been approved by hash.

The dark checks (check_ladder.py, check_air.py, check_words.py, check_pictures.py, check_banner.js, check_hold.js)
prove a branch BEFORE its go: off, every page is main's; on, in a private preview copy, it does what the ticket says.
Once Mick's hash is set the switch is on in the committed tree, and those "off" rows no longer describe it. This is
the check for that moment (written 2026-12-22, after rehearsing the first go and finding none existed).

    python3 scripts/site/check_go.py [module=hash ...]

e.g.  python3 scripts/site/check_go.py ladder2027=81671818... elopements_air=13b68e83... writer_words=700c1b86...
Each `module=hash` is a hash Mick named: the switch must be approved at exactly that hash. With no argument it reports
every switch it finds and proves the rest for whichever are approved.

What it proves:
  1. Every switch is either off (no hash set) or ON AT THE HASH SET. A hash set that is not the words' own hash
     leaves the switch silently off: the go would "succeed" with nothing live. That is a failure here.
  2. A rebuild of the tree changes nothing: what is committed is what the builder writes, and it can be built twice.
  3. The committed pages are the private preview he was shown, byte for byte, once the preview's own marks (the
     "PREVIEW, NOT LIVE" panel and the "HIS TO CONFIRM" tags) are taken off the preview.
  4. No preview mark is in any committed page.
  5. With the ladder on: no old name, old price or old word of the ladder is left in what a visitor or a search
     engine reads on the elopement pages; /proposals is noindex.
  6. Tag Manager is on every page.
"""
import html
import importlib
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)

# module, its preview flag, what it is called here
SWITCHES = [('ladder2027', 'LF_PREVIEW_LADDER', 'the ladder'), ('elopements_air', 'LF_PREVIEW_AIR', 'the /elopements cuts'),
            ('writer_words', 'LF_PREVIEW_WORDS', 'the Writer\'s words'), ('pictures22', 'LF_PREVIEW_PICTURES', 'the pictures'),
            ('holiday_banner', 'LF_PREVIEW_BANNER', 'the holiday banner'), ('checkout_hold', 'LF_PREVIEW_HOLD', 'the checkout screens'),
            ('giveaway_note', 'LF_PREVIEW_GIVEAWAY_NOTE', 'the giveaway\'s dated line'), ('gift_lines', 'LF_PREVIEW_GIFT', 'the /gift lines'),
            ('cut_a', 'LF_PREVIEW_CUT_A', 'Cut A, the paragraph above /elopements\' footer'),
            ('cut_b', 'LF_PREVIEW_CUT_B', 'Cut B, the Not included line once below the cards'), ('cut_c', 'LF_PREVIEW_CUT_C', 'Cut C, the guest sentence'),
            ('batch26', 'LF_PREVIEW_BATCH26', 'the Dec 26 batch\'s plain lines'),
            ('quiet_pages', 'LF_PREVIEW_QUIET', 'the quiet pages: no tag on /proposals or its landing page'),
            ('privacy_pixel', 'LF_PREVIEW_PRIVACY', 'the /privacy words beside the advertising tags'),
            ('quiet_trails', 'LF_PREVIEW_QUIET_TRAILS', 'no trails of ours on the pages people read'),
            ('elope_guide_words', 'LF_PREVIEW_GUIDE', 'the elopement guide and its links'),
            ('weekend_strip', 'LF_PREVIEW_WEEKENDS', 'the open weekends on /elopements and the price line above the form'),
            ('form_question', 'LF_PREVIEW_QUESTION', 'the one question on the elopement form')]

fails = 0


def check(ok, what):
    global fails
    fails += 0 if ok else 1
    print(('  ok   ' if ok else '  FAIL ') + what)


def run(*a, **k):
    return subprocess.run(a, capture_output=True, text=True, **k)


def visible(t):
    t = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', t, flags=re.S)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t)))


def unmark(t, name=''):
    """A preview page with the preview's own marks taken off, as an approved build writes it."""
    if name == 'elopements.html':      # the ladder's private preview of /elopements is noindex; the live page never is
        t = t.replace('  <meta name="robots" content="noindex, nofollow, noarchive">\n</head>', '</head>', 1)
    t = re.sub(r'[ \t]*<aside class="lf-review"[^>]*>.*?</aside>\n?', '', t, flags=re.S)
    t = re.sub(r'<(\w+) class="((?:[^"]*? )?)lf-wait"><span class="lf-wait__tag">[^<]*</span> ',
               lambda m: '<%s%s>' % (m.group(1), (' class="%s"' % m.group(2).strip()) if m.group(2).strip() else ''), t)
    return t


named = dict(a.split('=', 1) for a in sys.argv[1:] if '=' in a)
unknown = [k for k in named if k not in [s[0] for s in SWITCHES]]
if unknown:
    sys.exit('check_go: no such switch: ' + ', '.join(unknown))

print('THE SWITCHES')
on, mods = [], {}
for name, flag, what in SWITCHES:
    if not os.path.exists(os.path.join(HERE, name + '.py')):
        if name in named:
            check(False, f'{what}: Mick named a hash for it and its module is not in this tree')
        continue
    if os.environ.get(flag) == '1':
        sys.exit(f'check_go: {flag} is set; this check reads the tree as committed, without any preview flag')
    m = importlib.import_module(name)
    mods[name] = m
    h, set_ = m.sha256(), m.APPROVED_SHA256
    if set_ is None:
        print(f'  --   {what}: off (no hash set); its words hash is {h}')
        if name in named:
            check(False, f'{what}: Mick named {named[name][:8]}... and no hash is set in {name}.py')
        continue
    check(set_ == h and m.on(), f'{what}: ON at {h}' if set_ == h else
          f'{what}: A HASH IS SET THAT IS NOT ITS WORDS\' HASH, so the switch is silently OFF (set {set_}, the words hash {h})')
    if name in named:
        check(named[name] == h, f'{what}: that is the hash Mick named' if named[name] == h else f'{what}: Mick named {named[name][:12]}... and the tree is at {h[:12]}...')
    if set_ == h:
        on.append((name, flag, what))
if not on:
    print('\nno switch is approved in this tree: nothing for this check to prove. Use the dark checks.')
    sys.exit(1 if fails else 0)

print('THE TREE AS COMMITTED')
check(run('git', 'status', '--porcelain', cwd=ROOT).stdout.strip() == '', 'nothing is uncommitted: this reads the tree exactly as committed')
pages = sorted(f for f in os.listdir(ROOT) if f.endswith('.html'))
marks = [f for f in pages + ['llms.txt'] if re.search(r'<aside class="lf-review"|lf-wait__tag|class="(?:[^"]* )?lf-wait"|PREVIEW, NOT LIVE|HIS TO CONFIRM', open(os.path.join(ROOT, f), encoding='utf-8').read())]
check(marks == [], 'no committed page carries a preview mark' + (': ' + ', '.join(marks) if marks else ''))

print('THE COMMITTED PAGES AGAINST THE PREVIEW HE WAS SHOWN (the same switches by their preview flags, in a private copy)')
with tempfile.TemporaryDirectory() as tmp:
    out = os.path.join(tmp, 'site')
    p = run('sh', os.path.join(HERE, 'preview_copy.sh'), out, *[f'{flag}=1' for _, flag, _ in on])
    check(p.returncode == 0, 'the preview copy builds')
    if p.returncode == 0:
        differ, marked = [], 0
        files = pages + ['llms.txt', 'sitemap.xml', 'robots.txt'] + [d + '/' + f for d in ('css', 'js') for f in sorted(os.listdir(os.path.join(ROOT, d))) if os.path.isfile(os.path.join(ROOT, d, f))]
        for f in files:
            a, c = os.path.join(ROOT, f), os.path.join(out, f)
            if not os.path.exists(a) or not os.path.exists(c):
                if os.path.exists(a) != os.path.exists(c):
                    differ.append(f + (' (only in the preview)' if os.path.exists(c) else ' (only committed)'))
                continue
            ta, tc = open(a, encoding='utf-8').read(), open(c, encoding='utf-8').read()
            if ta == tc:
                continue
            if unmark(tc, f) == ta:
                marked += 1
                continue
            differ.append(f)
        extra = sorted(f for f in os.listdir(out) if f.endswith('.html') and f not in pages)
        check(differ == [] and extra == [], f'every one of {len(files)} served files is the preview\'s, byte for byte, once the preview\'s marks are off ({marked} pages carried marks)'
              + (': DIFFER ' + ', '.join(differ[:8]) if differ else '') + (': ONLY IN THE PREVIEW ' + ', '.join(extra) if extra else ''))

if 'ladder2027' in [n for n, _, _ in on]:
    print('THE LADDER, ON: what a visitor and a search engine read')
    L = mods['ladder2027']
    old = re.compile(r'The Elevation|Canopy Vow|Bridge and Cellar|Firelight Midweek|The Morning After|\$2,500|\$4,500|\$6,500|\$3,750|champagne toast|half reserves|Half today|October 2027|rated for')
    where = ['elopements.html', 'proposals.html', 'elope-in-dahlonega.html', 'eloping-from-atlanta.html', 'christmas-new-years-elopement.html',
             'where-to-propose-north-georgia.html', 'romantic-getaways-near-atlanta.html', 'faq.html', 'index.html', 'treehouses.html', 'success-elopement.html', 'llms.txt']
    hits = []
    for f in where:
        path = os.path.join(ROOT, f)
        if not os.path.exists(path):
            hits.append(f + ' is missing')
            continue
        t = open(path, encoding='utf-8').read()
        data = ' '.join(re.findall(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', t, flags=re.S))
        for m in sorted(set(x.group(0) for x in old.finditer(visible(t) + ' ' + data))):
            hits.append(f'{f}: "{m}"')
    check(hits == [], f'no old name, price or word of the ladder is on {len(where)} pages a couple or a search engine reads' + (': ' + '; '.join(hits[:8]) if hits else ''))
    e = open(os.path.join(ROOT, 'elopements.html'), encoding='utf-8').read()
    want = [L.price(c['slug']) for c in L.CARDS]
    check(all(w in visible(e) for w in want), '/elopements prints the sheet\'s four prices: ' + ', '.join(want))
    pr = open(os.path.join(ROOT, 'proposals.html'), encoding='utf-8').read() if os.path.exists(os.path.join(ROOT, 'proposals.html')) else ''
    check('<meta name="robots" content="noindex' in pr, '/proposals is written and is NOINDEX (the hash page he read says "Noindex until he says otherwise.")')
    check('<meta name="robots" content="noindex' not in e, '/elopements is NOT noindex: the page the ads land on can be found')
    linked = [f for f in pages if re.search(r'href="/?proposals(?:\.html)?"', open(os.path.join(ROOT, f), encoding='utf-8').read())]
    check(linked == [] and 'proposals' not in open(os.path.join(ROOT, 'sitemap.xml'), encoding='utf-8').read(), '/proposals is linked from no page and is not in the sitemap ("linked from nowhere until he says where")' + (': linked from ' + ', '.join(linked) if linked else ''))
    y = open(os.path.join(ROOT, 'your-day.html'), encoding='utf-8').read()
    check('"dates": "/v1/ladder/dates"' in y and ('data-guard27="day"' in y) == (L.GUARD_27 == 'day'), '/your-day\'s picker names the 2027 dates read, and carries the guard\'s staged form (' + L.GUARD_27 + ')')

print('A REBUILD')
b = run('python3', os.path.join(HERE, 'build_v2.py'), cwd=ROOT)
check(b.returncode == 0, 'the builder runs' + ('' if b.returncode == 0 else ': ' + (b.stderr or b.stdout).strip().split('\n')[-1][:160]))
dirty = [l for l in run('git', 'status', '--porcelain', cwd=ROOT).stdout.split('\n') if l.strip()]
check(dirty == [], 'a rebuild changes nothing: what is committed is what the builder writes (and it has now been built at least twice)' + (': ' + ', '.join(d.strip() for d in dirty[:6]) if dirty else ''))
for name, flag, what in on:
    line = [l for l in b.stdout.split('\n') if mods[name].sha256() in l]
    if line:      # (a switch whose module prints nothing at build is held by the rows above alone)
        check(any('ON' in l for l in line), f'the build itself reports {what} ON at its hash')

print('EVERY PAGE')
g = run('python3', os.path.join(ROOT, 'scripts', 'ensure_gtm.py'), '--check', cwd=ROOT)
check(g.returncode == 0, 'Tag Manager is on every page')

print('\ncheck_go: %d failed (%d switch%s on: %s)' % (fails, len(on), '' if len(on) == 1 else 'es', ', '.join(w for _, _, w in on)))
sys.exit(1 if fails else 0)
