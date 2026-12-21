#!/usr/bin/env python3
""""Stone-fired", never "wood-fired" (branch stone-fired, off main; the Chief's word of 2026-12-21 on Mick's copy lock of
that morning: "Stone-fired pizza (NOT wood-fired)"; the oven is the Gozney, stone-fired).

ONE WORD CHANGES, seven times, and nothing else: "wood-fired" becomes "stone-fired" on /, /treehouses, /experiences and
in llms.txt, in what a visitor reads and in the hidden data the search engines read.

    python3 scripts/site/stone_fired.py            prints the hash and checks the branch; nothing is written
    python3 scripts/site/stone_fired.py --page     also writes the hash page

THE BRANCH IS BUILT WITH THE CHANGE IN. It does not merge until Mick's own yes names the hash; the merge is the live
change. NOT TOUCHED, his to rule: "champagne brunch" on the Golden Arrow's ratified card (/gift, /gift/card) and in
the giveaway's rules; the /elopements lines go with the 2027 ladder on its switch.
"""
import glob
import hashlib
import html
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
HASH_PAGE = os.path.join(ROOT, 'docs', 'briefs', '2026-12-21-stone-fired-hash-page.md')

# (page, where, as it reads after). "Before" is the same line with "wood-fired" (or "Wood-fired") in its place.
ROWS = [
    ('/', 'the list of what a stay includes, its "Fire & Flour" line, visible', 'Fire & Flour: fresh dough and a stone-fired oven on your sky deck'),
    ('/', 'hidden data for search engines, the amenities', 'A stone-fired pizza oven on the sky deck, with fresh dough'),
    ('/treehouses', 'the same list, visible', 'Fire & Flour: fresh dough and a stone-fired oven on your sky deck'),
    ('/treehouses', 'hidden data, the amenities', 'A stone-fired pizza oven on the sky deck, with fresh dough'),
    ('/treehouses', 'hidden data, the description', 'a private deck and a stone-fired pizza oven on the sky deck.'),
    ('/experiences', 'the search snippet and the share text', 'Curated experiences in the canopy of North Georgia. Stone-fired pizza with the builder. Stargazing above the trees. Dawn in the treetops. Forest trails on 42 private acres.'),
    ('llms.txt', 'the treehouse, its second line', 'a private deck, a stone-fired pizza oven on the sky deck with fresh dough, a fire pit on the forest floor'),
]
FILES = {'/': 'index.html', '/treehouses': 'treehouses.html', '/experiences': 'experiences.html', 'llms.txt': 'llms.txt'}


def sha256():
    return hashlib.sha256(json.dumps(ROWS, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()


def was(now):
    return now.replace('Stone-fired', 'Wood-fired').replace('stone-fired', 'wood-fired')


def flat(text):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', text)))


def hash_page():
    L = ['# "Stone-fired", never "wood-fired" · four files, one word · the one hash page · for Mick\'s own yes', '',
         f'Branch stone-fired. Nothing here is live until it merges. **The hash: `{sha256()}`.**', '',
         'Your copy lock of Dec 21: "Stone-fired pizza (NOT wood-fired)". One word changes, seven times, and nothing else.', '']
    for i, (page, where, now) in enumerate(ROWS, 1):
        L += [f'## {i}. {page}: {where}', '', '**Today:** ' + was(now), '', '**After:** ' + now, '']
    L += ['Not touched, yours to rule: "champagne brunch" on the Golden Arrow\'s card (/gift, /gift/card: ratified words, cards already sold) and in the giveaway\'s rules. The /elopements lines go with the 2027 ladder.',
          '', f'The hash, again: {sha256()}']
    return '\n'.join(L) + '\n'


def check():
    fails = 0

    def ok(cond, what):
        nonlocal fails
        print(('  ok   ' if cond else '  FAIL ') + what)
        fails += 0 if cond else 1
    pages = sorted(glob.glob(os.path.join(ROOT, '*.html'))) + [os.path.join(ROOT, 'llms.txt')]
    hits = [os.path.basename(f) for f in pages if re.search(r'wood[- ]?fired', open(f, encoding='utf-8').read(), re.I)]
    ok(len(pages) > 25 and not hits, 'none of the %d built pages, nor llms.txt, says "wood-fired", in its words or its hidden data' % (len(pages) - 1) + (': ' + ', '.join(hits) if hits else ''))
    src = subprocess.run(['git', 'grep', '-il', '-E', 'wood[- ]?fired', '--', 'scripts/site/build_v2.py', 'scripts/site/pages', 'scripts/site/pseo', 'js'], cwd=ROOT, capture_output=True, text=True).stdout.split()
    ok(not src, 'no page builder, landing-page data or script says it' + (': ' + ', '.join(src) if src else ''))
    for page, where, now in ROWS:
        raw = open(os.path.join(ROOT, FILES[page]), encoding='utf-8').read()
        t = flat(raw) + ' ' + html.unescape(raw)   # the words, and the words kept inside a tag (a search snippet)
        ok(now in t and was(now) not in t, f'{page}, {where}: reads as the hash page says it will')
    d = subprocess.run(['git', 'diff', 'main', '--', '*.html', 'llms.txt', 'css', 'js', 'private'], cwd=ROOT, capture_output=True, text=True).stdout
    lines = [l for l in d.split('\n') if re.match(r'^[+-](?![+-])', l)]
    minus = [l[1:] for l in lines if l[0] == '-']
    plus = [l[1:] for l in lines if l[0] == '+']
    ok(len(minus) == len(plus) == 7 and all(was(p) == m for p, m in zip(plus, minus)),
       'against main, exactly %d lines change in the built files, each by the one word and nothing else' % len(plus))
    on_disk = open(HASH_PAGE, encoding='utf-8').read() if os.path.exists(HASH_PAGE) else ''
    ok(on_disk == hash_page(), 'the hash page on disk is the one these rows make')
    return fails


if __name__ == '__main__':
    if '--page' in sys.argv:
        os.makedirs(os.path.dirname(HASH_PAGE), exist_ok=True)
        open(HASH_PAGE, 'w', encoding='utf-8').write(hash_page())
        print('wrote', os.path.relpath(HASH_PAGE, ROOT))
    f = check()
    print(f'stone fired: words sha256 {sha256()}; {f} failed')
    sys.exit(1 if f else 0)
