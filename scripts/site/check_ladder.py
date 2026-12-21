#!/usr/bin/env python3
"""The 2027 ladder, staged (scripts/site/ladder2027.py), in both states of its switch.

    python3 scripts/site/check_ladder.py

OFF, as committed: the build writes nothing that differs from main (every page, stylesheet, script, the sitemap
and llms.txt), and there is no proposals.html.
THE SHEET: no number is typed in the words; the words keep the rulings (no bridge count, no Crossing); and the day
the Forge's gatehouse/ladder_2027.json exists on loxley-rescue dark/ladder-2027, every cent here equals it.
ON, EVERY OTHER PAGE (W5, branch dark/ladder-2027-pages): the switch moves a named set of files and no other; no page
and not llms.txt prints the old ladder, The Crossing as a package, The Elevation, an old price, "half reserves" or a
number of people on the bridge; /your-day's picker, the landing pages' forms and llms.txt follow the sheet.
ON, in a preview copy outside the repo (LF_PREVIEW_LADDER=1): both pages are noindex; every dollar figure a visitor
can read on them is one the sheet holds, and each card prints its own; "the two of you and up to six guests" is
there and no number of people on the bridge, no "rated for", no Crossing, no old price; the form's options are the
four cards; the hidden schema's prices are the sheet's; /proposals posts as a proposal; the hash page on disk is
the one the words make.
AND: an approved hash with a line still WAITING refuses to build. Nothing in the repo is written.
"""
import html
import json
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE)
os.environ.pop('LF_PREVIEW_LADDER', None)
import ladder2027 as L

fails = 0


def check(ok, what):
    global fails
    print(('  ok   ' if ok else '  FAIL ') + what)
    fails += 0 if ok else 1


def run(*a, **k):
    return subprocess.run(a, capture_output=True, text=True, **k)


def visible(page):
    """What a visitor can read: no head, script, style, and not the preview's review panel."""
    body = page.split('<body', 1)[1]
    body = re.sub(r'<aside class="lf-review".*?</aside>', ' ', body, flags=re.S)
    body = re.sub(r'<(script|style|noscript)\b.*?</\1>', ' ', body, flags=re.S)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', body)))


print('OFF, as committed')
check(L.APPROVED_SHA256 is None and not L.on(), 'the switch is off: no approved hash, no preview flag')
b = run('python3', 'scripts/site/build_v2.py', cwd=ROOT)
check(b.returncode == 0, 'the build runs')
d = run('git', 'status', '--porcelain', '--', '*.html', 'css', 'js', 'sitemap.xml', 'llms.txt', 'robots.txt', cwd=ROOT).stdout.strip()
check(d == '', 'a rebuild leaves every built file as committed' + (': ' + d if d else ''))
d = run('git', 'diff', '--stat', 'main', '--', ':/*.html', ':!private', 'css', 'sitemap.xml', 'llms.txt', 'robots.txt', 'netlify.toml', 'images', cwd=ROOT).stdout.strip()
check(d == '', 'every page, stylesheet and picture is main\'s byte for byte' + (': ' + d if d else ''))
d = run('git', 'diff', '--name-only', 'main', '--', 'js', cwd=ROOT).stdout.split()
check(d == ['js/offer.js'], 'one script differs from main, js/offer.js: /your-day asks the staged read only for a package row that names it, and no live row does (check_ladder_days.js; check_offer.js as on main)')
demo = [l[1:].strip() for l in run('git', 'diff', 'main', '--', 'private', cwd=ROOT).stdout.split('\n') if re.match(r'^[+-](?![+-])', l)]
script = [l[1:].strip() for l in run('git', 'diff', 'main', '--', 'js/offer.js', cwd=ROOT).stdout.split('\n') if re.match(r'^[+-](?![+-])', l)]
check(all(l in script for l in demo if l), 'the private Invitation demo (two files that carry js/offer.js inside them) differs from main by the script\'s own lines and nothing else')
check(not os.path.exists(os.path.join(ROOT, 'proposals.html')), 'no proposals.html is written')

print('THE SHEET')
check(L.SHEET.get('staged') is True, 'the sheet is marked STAGED')
check(L.typed_numbers() == [], 'no price, night count or guest count is typed in the words' + (': ' + ', '.join(L.typed_numbers()) if L.typed_numbers() else ''))
check(L.broken_rules() == [], 'the words keep the rulings: no bridge count, no "rated for", no Crossing' + (': ' + ', '.join(L.broken_rules()) if L.broken_rules() else ''))
# His rulings of Dec 21, to the cent, whoever's copy this is.
r = {'firelight-midweek': (295000, 1), 'the-canopy-vow': (495000, 2), 'the-bridge-and-cellar': (695000, 2), 'the-falls': (1050000, 3)}
check(all((L.P[k]['price_cents'], L.P[k]['nights']) == v for k, v in r.items()) and L.P['firelight-midweek']['check_in_days'] == ['mon', 'tue', 'wed', 'thu']
      and (L.PS['sites']['canopy']['price_cents'], L.PS['sites']['waterfall']['price_cents'], L.PS['credit_cents'], L.PS['credit_days'], L.PS['nights'], L.TEASERS) == (225000, 245000, 50000, 60, 2, 5)
      and (L.CO['hold_cents'], L.CO['hold_hours'], L.CO['retainer_pct'], L.CO['balance_days_before']) == (75000, 48, 30, 30)
      and L.P['the-falls']['season'] == ['2027-06', '2027-12'] and L.P['the-falls']['weekends_per_month'] == 2 and 'the-crossing' not in L.P,
      'the sheet holds his rulings of Dec 21 to the cent: four rungs, the proposal stay, the hold and the 30%; The Crossing is not on it')
theirs = L.forge_bytes()
if theirs is None:
    print('  note the Forge\'s sheet (loxley-rescue dark/ladder-2027:%s) does not exist yet; the site\'s staged copy stands' % L.FORGE_FILE)
else:
    ref, at = L.forge_ref()
    check(open(L.SHEET_PATH, 'rb').read() == theirs, 'THE SHEET IS THE FORGE\'S OWN: byte for byte its %s on %s at %s, so not one cent can differ' % (L.FORGE_FILE, ref, at))

print('ON, in a preview copy (LF_PREVIEW_LADDER=1)')
with tempfile.TemporaryDirectory() as tmp:
    out = os.path.join(tmp, 'site')
    p = run('sh', os.path.join(HERE, 'preview_copy.sh'), out, 'LF_PREVIEW_LADDER=1')
    check(p.returncode == 0, 'the preview copy builds' + ('' if p.returncode == 0 else ': ' + (p.stdout + p.stderr)[-300:]))
    if p.returncode == 0:
        el = open(os.path.join(out, 'elopements.html'), encoding='utf-8').read()
        pr = open(os.path.join(out, 'proposals.html'), encoding='utf-8').read()
        log = open(os.path.join(out, 'build.log')).read()
        check('words sha256 ' + L.sha256() in log and 'ON, preview' in log, 'the build prints the one hash, ' + L.sha256())
        for name, page in (('/elopements', el), ('/proposals', pr)):
            check(re.search(r'<meta name="robots" content="noindex[^"]*">', page.split('</head>')[0]) is not None, name + ' is noindex')
            check('class="lf-review"' in page and L.sha256() in page, name + ' carries the review panel with the hash')
            vis = visible(page)
            bad = re.findall(r'rated for|\beight\b|\b8 (?:people|guests)|The Crossing|The Elevation|\bThe Vow\b', vis)
            check(bad == [], name + ': no number of people on the bridge, no "rated for", no Crossing, no bare "The Vow"' + (': ' + ', '.join(bad) if bad else ''))
        sheet_money = {L.money(v) for o in (L.PS, L.CO, L.PS['sites']['canopy'], L.PS['sites']['waterfall']) for k, v in o.items() if k in ('price_cents', 'credit_cents', 'hold_cents')} | {L.price(s) for s in L.P}
        for name, page in (('/elopements', el), ('/proposals', pr)):
            seen = set(re.findall(r'\$\d[\d,]*(?:\.\d\d)?', visible(page)))
            check(seen and seen <= sheet_money, name + ': every dollar figure a visitor reads is the sheet\'s (' + ', '.join(sorted(seen)) + ')'
                  + ('' if seen <= sheet_money else '; NOT the sheet\'s: ' + ', '.join(sorted(seen - sheet_money))))
        cards = re.findall(r'class="lf-h3 lf-pkg__name"[^>]*>([^<]*)</h3>\s*<p class="lf-pkg__price">(\$[\d,]+) <span>plus tax</span>', el)
        want = [(c['name'], L.price(c['slug'])) for c in L.CARDS]
        check(cards == want, 'the four cards, in order, each at its sheet price: ' + ', '.join(n + ' ' + p for n, p in cards))
        check(visible(el).count('the two of you and up to six guests') >= 2, '"the two of you and up to six guests" stands under the cards and in the guest answer')
        check('half reserves your date' not in visible(el), 'the old "half reserves your date" is gone; the money sentence is a marked slot for Counsel\'s words')
        links = re.findall(r'class="lf-link lf-pkg__go" data-package="([a-z0-9-]+)"', el)
        opts = re.findall(r'<option value="([a-z0-9-]+)"', el.split('id="el-package"')[1].split('</select>')[0])
        slugs = [c['slug'] for c in L.CARDS]
        check(links == slugs and opts == slugs + ['not-sure'] and 'data-list=' not in el.split('id="packages"')[1].split('</section>')[0],
              'every card\'s link and the form\'s options name the four cards; no list link remains (' + ', '.join(opts) + ')')
        data = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', el, re.S).group(1))
        data = data if isinstance(data, dict) and 'offers' in data else next(x for x in (data if isinstance(data, list) else data.get('@graph', [])) if 'offers' in x)
        got = [(o['name'], o['price']) for o in data['offers']]
        check(got == [(c['name'], L.P[c['slug']]['price_cents'] // 100) for c in L.CARDS], 'the hidden schema offers the same four at the sheet\'s prices')
        check(not any(w in json.dumps(data) for w in ('Zero-Chef', 'estate wine', 'rated for')), 'no WAITING line is in the schema')
        check('<option value="proposal" selected>' in pr and 'name="page" value="/proposals"' in pr and 'name="form-name" value="booking-inquiry"' in pr,
              '/proposals posts /book\'s own form with Proposal picked and the page named')
        pv = visible(pr)
        check(all(L.money(c) in pv for c in (L.PS['sites']['canopy']['price_cents'], L.PS['sites']['waterfall']['price_cents'], L.PS['credit_cents'])) and 'within 60 days' in pv and 'Two nights' in pv and 'Five teaser' in pv,
              '/proposals prints the one stay: both prices, two nights, five teasers, the credit and its sixty days, from the sheet')
        waiting = len(re.findall(r'class="[^"]*lf-wait[" ]', el.split('</aside>')[-1])) + len(re.findall(r'class="[^"]*lf-wait[" ]', pr.split('</aside>')[-1]))
        check(waiting == len(L.open_lines()), 'every open line is marked on the pages (%d of %d)' % (waiting, len(L.open_lines())))
        # ---- THE REST OF THE SITE (W5): every page and llms.txt, on the same switch
        print('ON: every other page, and llms.txt')
        import glob
        files = sorted(os.path.basename(f) for f in glob.glob(os.path.join(out, '*.html'))) + ['llms.txt']
        changed = [f for f in files if not os.path.exists(os.path.join(ROOT, f)) or open(os.path.join(out, f), encoding='utf-8').read() != open(os.path.join(ROOT, f), encoding='utf-8').read()]
        want_changed = ['christmas-new-years-elopement.html', 'elope-in-dahlonega.html', 'elopement-offer.html', 'elopements.html', 'eloping-from-atlanta.html',
                        'proposals.html', 'your-day.html', 'llms.txt']   # the romantic page's bridge sentence went live with the bridge cut (2026-12-21)
        check(sorted(changed) == sorted(want_changed), 'the switch moves these and no other: ' + ', '.join(changed))
        old = re.compile(r"The Crossing|\bThe Vow\b|Firelight(?! Midweek)|The Elevation|\$(?:4,500|6,500|2,500|3,750)\b|rated for|engineer's|half reserves|October 2027|One weekend a month|Friday, Saturday or Sunday|June 30, 2027|\beight people|\b8 people|people at (?:a|one) time|up to five more|get on the list for 2027")
        # Not read here: the private offer page's own "Half today" and "Half, ..." (its approved words). Those are the
        # checkout's, and branch dark/checkout-hold replaces them, with the engine, on its own switch (W3).
        # The two places a page says "The Crossing" and means the walk across the bridge, the first chapter of a stay,
        # not the package (listed for his ruling); and a comment in /elopements' own script.
        allowed = {('index.html', 'Chapter one The Crossing Your first steps across the rope bridge.'), ('experiences.html', 'Chapter one The Crossing')}
        left = []
        for f in files:
            t = open(os.path.join(out, f), encoding='utf-8').read()
            t = re.sub(r'<aside class="lf-review".*?</aside>', ' ', t, flags=re.S)
            t = re.sub(r'^\s*//.*$', ' ', t, flags=re.M)                      # a script's own comments are not words a reader takes
            flat = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t)))
            for m in old.finditer(flat):
                ctx = flat[max(0, m.start() - 12):m.end() + 42]
                if not any(f == af and a in ctx for af, a in allowed):
                    left.append(f + ' "' + m.group(0) + '"')
        check(not left, 'NO PAGE and not llms.txt prints the old ladder, The Crossing as a package, The Elevation, an old price, "half reserves", the old Falls season or a number of people on the bridge (%d files read, visible words and hidden data)' % len(files)
              + (': ' + '; '.join(sorted(set(left))[:6]) if left else ''))
        seen_all = set()
        for f in files:
            t = re.sub(r'<aside class="lf-review".*?</aside>', ' ', open(os.path.join(out, f), encoding='utf-8').read(), flags=re.S)
            if re.search(r'The (?:Canopy Vow|Bridge and Cellar)|Firelight Midweek', t):
                seen_all |= set(re.findall(r'\$\d[\d,]*(?:\.\d\d)?', html.unescape(re.sub(r'<[^>]+>', ' ', t))))
        check(seen_all <= sheet_money, 'on every page that names a new rung, every dollar figure is the sheet\'s (' + ', '.join(sorted(seen_all)) + ')'
              + ('' if seen_all <= sheet_money else '; NOT: ' + ', '.join(sorted(seen_all - sheet_money))))
        yd = open(os.path.join(out, 'your-day.html'), encoding='utf-8').read()
        rows = json.loads(re.search(r'<script type="application/json" id="lf-yd-packages">(.*?)</script>', yd, re.S).group(1))
        check(rows == L.your_day_rows() and [r['key'] for r in rows] == ['the-bridge-and-cellar', 'the-canopy-vow'] and all(r['dates'] == '/v1/ladder/dates' for r in rows), '/your-day\'s picker: ' + ', '.join(r['name'] + ' ' + r['price'] for r in rows) + ', from the sheet, each naming the engine\'s staged read for its open days')
        ydw = json.loads(re.search(r'<script type="application/json" id="lf-offer-words">(.*?)</script>', yd, re.S).group(1))
        check(ydw.get('yd_falls_note') == '' and ydw.get('ready') is True, '/your-day no longer says The Falls opens in October 2027; its approved words and their hash are untouched, the page still ready')
        for f in ('elopement-offer.html', 'your-day.html'):
            t = open(os.path.join(out, f), encoding='utf-8').read()
            check(all(f'<template data-eo-photos="{k}">' in t for k in L.PHOTOS_LIKE), f + ': a set of photographs for each of the four rungs')
        for f in ('christmas-new-years-elopement.html', 'elope-in-dahlonega.html', 'eloping-from-atlanta.html'):
            t = open(os.path.join(out, f), encoding='utf-8').read()
            o = re.findall(r'<option value="([a-z0-9-]+)"', t.split('name="package"')[1].split('</select>')[0])
            check(o == slugs + ['not-sure'], '/' + f[:-5] + ': its form lists the four rungs')
        dah = open(os.path.join(out, 'elope-in-dahlonega.html'), encoding='utf-8').read()
        check('How many people can be on the bridge?' not in dah and 'sixty feet in the air.' in dah, '/elope-in-dahlonega: the bridge question and its answer are gone from the page and its hidden data; the ceremony answer ends at "sixty feet in the air."')
        ll = open(os.path.join(out, 'llms.txt'), encoding='utf-8').read()
        sec = ll[ll.index('## Elopements'):ll.index('\n## ', ll.index('## Elopements') + 5)]
        bullets = re.findall(r'^- ([^,]+), (\$[\d,]+) plus tax:', sec, re.M)
        check(bullets == want and 'A couple inquires for their date with the form there.' in sec and ll[:ll.index('## Elopements')] == open(os.path.join(ROOT, 'llms.txt'), encoding='utf-8').read()[:ll.index('## Elopements')],
              'llms.txt: its elopements section lists the four rungs at the sheet\'s prices in the cards\' own lines; the rest of the file is main\'s')
        others = run('git', 'diff', '--no-index', '--stat', ROOT + '/index.html', out + '/index.html').stdout.strip()
        check(others == '', 'the home page in the preview is main\'s')

print('THE HASH PAGE and the guard')
on_disk = open(L.HASH_PAGE, encoding='utf-8').read() if os.path.exists(L.HASH_PAGE) else ''
check(on_disk == L.hash_page(), 'docs/briefs/2026-12-21-ladder-2027-hash-page.md is the page the words make (hash ' + L.sha256()[:12] + '...)')
L.APPROVED_SHA256 = L.sha256()
try:
    L.guard()
    refused = not L.open_lines()
except SystemExit as e:
    refused = 'WAITING' in str(e)
L.APPROVED_SHA256 = None
check(refused, 'approved by hash with %d lines still WAITING: the build refuses' % len(L.open_lines()))

print('\ncheck_ladder: %d failed' % fails)
sys.exit(1 if fails else 0)
