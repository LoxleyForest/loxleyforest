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

# AFTER ITS GO this check has nothing true to say: it proves the branch BEFORE (off, every page is main's; on, in a
# private preview copy, it does what the ticket says). Once Mick's hash is set the switch is on in the committed tree.
# Then it says so and stops; scripts/site/check_go.py is the proof for an approved tree. (2026-12-22)
if L.approved():
    print('check_ladder: APPROVED on this tree at ' + L.sha256() + '. This check proves the switch before its go; it is on now. Run: python3 scripts/site/check_go.py')
    sys.exit(0)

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
d = run('git', 'diff', '--stat', 'main', '--', ':/*.html', ':!private', 'css', 'sitemap.xml', 'llms.txt', 'robots.txt', 'netlify.toml', cwd=ROOT).stdout.strip()
# Pictures: none of main's is changed or gone. New files are allowed only in a tree that also holds the pictures switch
# (scripts/site/pictures22.py; check_pictures.py proves which files those are and that no page names one while it is off).
pics = os.path.exists(os.path.join(HERE, 'pictures22.py'))
d += run('git', 'diff', '--stat', '--diff-filter=' + ('a' if pics else 'ACDMRT'), 'main', '--', 'images', cwd=ROOT).stdout.strip()
check(d == '', 'every page, stylesheet and picture is main\'s byte for byte' + (' (new picture files of the pictures switch aside: none of main\'s is changed or gone)' if pics else '') + (': ' + d if d else ''))
d = run('git', 'diff', '--name-only', 'main', '--', 'js', cwd=ROOT).stdout.split()
if os.path.exists(os.path.join(HERE, 'holiday_banner.py')):      # beside the banner's switch, its one new script (check_banner.js proves it)
    d = [x for x in d if x != 'js/holiday-banner.js' or run('git', 'cat-file', '-e', 'main:js/holiday-banner.js', cwd=ROOT).returncode == 0]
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
r = {'firelight': (295000, 1), 'the-vow': (495000, 2), 'the-crossing': (695000, 2), 'the-falls': (1050000, 3)}
check(all((L.P[k]['price_cents'], L.P[k]['nights']) == v for k, v in r.items()) and L.P['firelight']['check_in_days'] == ['mon', 'tue', 'wed', 'thu'] and sorted(L.P) == sorted(r)
      and (L.PS['sites']['canopy']['price_cents'], L.PS['sites']['waterfall']['price_cents'], L.PS['credit_cents'], L.PS['credit_days'], L.PS['nights'], L.TEASERS) == (225000, 245000, 50000, 60, 2, 5)
      and (L.CO['hold_cents'], L.CO['hold_hours'], L.CO['retainer_pct'], L.CO['balance_days_before']) == (75000, 48, 30, 30)
      and L.P['the-falls']['season'] == ['2027-06', '2027-12'] and L.P['the-falls']['weekends_per_month'] == 2 and L.fill('{stay_days}', 'the-falls') == 'Friday to Monday'
      and [L.P[k]['name'] for k in ('firelight', 'the-vow', 'the-crossing', 'the-falls')] == ['Firelight', 'The Vow', 'The Crossing', 'The Falls'],
      'the sheet holds his rulings of the morning of Dec 21 to the cent, under his names: Firelight $2,950, The Vow $4,950, The Crossing $6,950, The Falls $10,500 Friday to Monday, The Question, the hold and the 30%')
theirs = L.forge_bytes()
if theirs is None:
    print('  note the Forge\'s sheet (loxley-rescue dark/ladder-2027:%s) does not exist yet; the site\'s staged copy stands' % L.FORGE_FILE)
else:
    ref, at = L.forge_ref()
    if 'the-canopy-vow' in json.loads(theirs).get('packages', {}):
        print('  note THE FORGE HAS NOT RESTAGED ITS SHEET YET (%s at %s still holds this morning\'s keys). The site runs on its stand-in under his final names; the byte-for-byte comparison is OPEN until the Forge restages.' % (ref, at))
        check('site_stand_in' in L.SHEET, 'and the sheet here says plainly that it is the site\'s stand-in')
    else:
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
            bad = re.findall(r'rated for|\beight\b|\b8 (?:people|guests)|The Elevation|The Bridge and Cellar|The Canopy Vow|Firelight Midweek', vis)
            check(bad == [], name + ': no number of people on the bridge, no "rated for", none of the names he dropped' + (': ' + ', '.join(bad) if bad else ''))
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
        check(not re.search(r'[Cc]hampagne|\btoast|The Morning After|[Pp]rivate dinner|rated for', json.dumps(data)), 'the hidden schema says no champagne, toast, "Morning After" or private dinner')
        check('<option value="proposal" selected>' in pr and 'name="page" value="/proposals"' in pr and 'name="form-name" value="booking-inquiry"' in pr,
              '/proposals posts /book\'s own form with Proposal picked and the page named')
        pv = visible(pr)
        check(all(L.money(c) in pv for c in (L.PS['sites']['canopy']['price_cents'], L.PS['sites']['waterfall']['price_cents'], L.PS['credit_cents'])) and 'within 60 days' in pv and 'Two nights' in pv and '5 same-night teasers and the full gallery' in pv,
              'The Question prints his list: both prices, two nights, the five teasers and the gallery, the credit and its sixty days, the numbers from the sheet')
        # THE CARDS ARE HIS LISTS, line for line; and the copy locks hold on the ladder's own words.
        for c in L.CARDS:
            block = el.split('data-package="%s"' % c['slug'])[0].rsplit('<article', 1)[1]
            got = [re.sub(r'<span class="lf-wait__tag">.*?</span> ', '', x) for x in re.findall(r'<li[^>]*>(.*?)</li>', block)]
            check(got == [L.fill(t, c['slug']) for t, _ in c['items']], c['name'] + ': its card is his list, line for line (%d lines), ending in The Dawn Table' % len(got))
        cards_html = el.split('id="packages"')[1].split('</section>')[0]
        ll0 = open(os.path.join(out, 'llms.txt'), encoding='utf-8').read()
        own = visible('<body>' + cards_html) + ' ' + visible(pr) + ' ' + ll0[ll0.index('## Elopements'):ll0.index('\n## ', ll0.index('## Elopements') + 5)]
        locks = re.findall(r"[Cc]hampagne|\\b[Tt]oast|[Bb]ottle|The Morning After|[Ww]ood[- ]fired|[Pp]rivate dinner|[Pp]rivate chef|Builder's Tour|[Aa] bouquet, a boutonniere|half reserves", own)
        check(not locks, 'THE COPY LOCKS on the cards, The Question and llms.txt\'s elopements section: no champagne, toast or bottle (canon law 2), no "The Morning After", no "wood-fired", no private dinner' + (': ' + ', '.join(sorted(set(locks))) if locks else ''))
        check(own.count('The Dawn Table, a gift from us: the morning after, a brunch made from scratch and carried by hand across the bridge to your door') >= 8, 'The Dawn Table stands on every card and in every llms.txt line, in Counsel\'s words, "a gift from us"')
        check(cards_html.count('An afternoon tasting reserved for you at a licensed local winery, paid at the winery.') == 2 and "COUNSEL'S LINE" not in cards_html, 'the winery line is Counsel\'s, "paid at the winery.", on The Crossing and The Falls only (confirmed by him Dec 21; no mark)')
        stay = ' '.join(visible(open(os.path.join(out, f), encoding='utf-8').read()) for f in ('index.html', 'treehouses.html', 'experiences.html', 'book.html'))
        check(not re.search(r'[Ss]auce|[Tt]opping', stay) and 'fresh dough' in stay, 'the STAY pages (/, /treehouses, /experiences, /book) name the pizza\'s dough only: no sauce, no toppings (those are ours for an elopement, his ruling of Dec 21)')
        check(cards_html.count('Pizza on the Sky Deck is ours too.') == 4, 'each card\'s "Not included" line is the live one, whole, ending "Pizza on the Sky Deck is ours too."')
        # ---- THE REST OF THE SITE (W5): every page and llms.txt, on the same switch
        print('ON: every other page, and llms.txt')
        import glob
        files = sorted(os.path.basename(f) for f in glob.glob(os.path.join(out, '*.html'))) + ['llms.txt']
        changed = [f for f in files if not os.path.exists(os.path.join(ROOT, f)) or open(os.path.join(out, f), encoding='utf-8').read() != open(os.path.join(ROOT, f), encoding='utf-8').read()]
        want_changed = ['christmas-new-years-elopement.html', 'elope-in-dahlonega.html', 'elopement-offer.html', 'elopements.html', 'eloping-from-atlanta.html',
                        'proposals.html', 'your-day.html', 'llms.txt']   # the romantic page's bridge sentence went live with the bridge cut (2026-12-21)
        check(sorted(changed) == sorted(want_changed), 'the switch moves these and no other: ' + ', '.join(changed))
        old = re.compile(r"The Elevation|The Bridge and Cellar|The Canopy Vow|Firelight Midweek|\$(?:4,500|6,500|2,500|3,750)\b|rated for|engineer's|half reserves|October 2027|One weekend a month|Friday, Saturday or Sunday|June 30, 2027|\beight people|\b8 people|people at (?:a|one) time|up to five more|get on the list for 2027")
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
                left.append(f + ' "' + m.group(0) + '"')
        check(not left, 'NO PAGE and not llms.txt prints The Elevation, a name he dropped, an old price ($2,500, $3,750, $4,500, $6,500), "half reserves", the old Falls season or a number of people on the bridge (%d files read, visible words and hidden data)' % len(files)
              + (': ' + '; '.join(sorted(set(left))[:6]) if left else ''))
        seen_all = set()
        for f in files:
            t = re.sub(r'<aside class="lf-review".*?</aside>', ' ', open(os.path.join(out, f), encoding='utf-8').read(), flags=re.S)
            if f in changed:
                seen_all |= set(re.findall(r'\$\d[\d,]*(?:\.\d\d)?', visible(t) if '<body' in t else t))
        check(seen_all <= sheet_money, 'on every page that names a new rung, every dollar figure is the sheet\'s (' + ', '.join(sorted(seen_all)) + ')'
              + ('' if seen_all <= sheet_money else '; NOT: ' + ', '.join(sorted(seen_all - sheet_money))))
        yd = open(os.path.join(out, 'your-day.html'), encoding='utf-8').read()
        rows = json.loads(re.search(r'<script type="application/json" id="lf-yd-packages">(.*?)</script>', yd, re.S).group(1))
        check(rows == L.your_day_rows() and [r['key'] for r in rows] == ['the-crossing', 'the-vow'] and all(r['dates'] == '/v1/ladder/dates' for r in rows), '/your-day\'s picker: ' + ', '.join(r['name'] + ' ' + r['price'] for r in rows) + ', from the sheet, each naming the engine\'s staged read for its open days')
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
check(L.open_lines() == [], 'no line is WAITING: every card is his list')
L.APPROVED_SHA256 = L.sha256()
L.WORDS['p_items'].append(['a line still waiting on words', 'waiting'])
L.APPROVED_SHA256 = L.sha256()
try:
    L.guard()
    refused = False
except SystemExit as e:
    refused = 'WAITING' in str(e)
L.WORDS['p_items'].pop()
L.APPROVED_SHA256 = None
check(refused, 'and the guard still stands: a line marked WAITING under an approved hash refuses to build')
L.WORDS['cards'][0]['items'].append(['A champagne toast', None])
caught = 'champagne' in L.broken_rules()
L.WORDS['cards'][0]['items'].pop()
check(caught and L.broken_rules() == [], 'a planted "A champagne toast" on a card stops the build; as written the words break no lock')

print('\ncheck_ladder: %d failed' % fails)
sys.exit(1 if fails else 0)
