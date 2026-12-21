#!/usr/bin/env python3
"""The bridge count, cut (branch bridge-cut, off main; the Chief's word of 2026-12-21 on Mick's ruling of that morning:
"rated for eight" is off for good, the house limit is the couple plus up to six ceremony guests, so no number of
people on the bridge anywhere). It replaces branch bridge-rows (ffd5a2f, hash a797bba0...), which kept the number as
the house's rule and is superseded.

NO WORD IS WRITTEN. Each row below is a live sentence, or a question with its answer, taken out whole. Four live
pages change; two more rows sit in pages not built today, so the sentence cannot come back with them.

    python3 scripts/site/bridge_cut.py            prints the hash and checks the branch; nothing is written
    python3 scripts/site/bridge_cut.py --page     also writes the hash page, docs/briefs/2026-12-21-bridge-cut-hash-page.md

THE BRANCH IS BUILT WITH THE CUT IN. It does not merge until Mick's own yes names the hash below; the merge is the
live change.
"""
import glob
import hashlib
import html
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
HASH_PAGE = os.path.join(ROOT, 'docs', 'briefs', '2026-12-21-bridge-cut-hash-page.md')

S_LONG = 'The bridge is rated for eight people at one time, everyone counted: on the bridge that is the two of you, your officiant, and up to five more, your photographer among them.'
S_SHORT = "It's rated for eight people at one time, everyone counted, and that number is the engineer's, not ours."
Q = 'How many people can be on the bridge?'

# (page, where, as it reads today, as it will read; None: the question and its answer come off together).
ROWS = [
    ('/elopements', 'the answer to "How many guests can attend?"',
     'Each package is for the two of you and up to six guests. Intimate by design. ' + S_LONG + ' Because Loxley Forest is our home and yours during your stay, all ceremony guests are welcomed as part of your booking party.',
     'Each package is for the two of you and up to six guests. Intimate by design. Because Loxley Forest is our home and yours during your stay, all ceremony guests are welcomed as part of your booking party.'),
    ('/elope-in-dahlonega', 'a question and its answer, on the page and in the hidden question-and-answer data',
     Q + ' ' + S_LONG, None),
    ('/eloping-from-atlanta', 'the bridge block, its second paragraph',
     "It sways. That's by design. The ropes are chest-high and the planks are solid. " + S_SHORT,
     "It sways. That's by design. The ropes are chest-high and the planks are solid."),
    ('/romantic-getaways-near-atlanta', 'the bridge block, its second paragraph (the same block)',
     "It sways. That's by design. The ropes are chest-high and the planks are solid. " + S_SHORT,
     "It sways. That's by design. The ropes are chest-high and the planks are solid."),
]
NOT_BUILT = [
    ('/vow-renewal-north-georgia (held, not built)', 'a question and its answer',
     Q + ' It is rated for eight people at one time, everyone counted, your officiant and photographer too.', None),
    ('/elopement-or-courthouse (held, not built)', 'the block "The other day", its second paragraph, whole', S_LONG, None),
]
FILES = {'/elopements': 'elopements.html', '/elope-in-dahlonega': 'elope-in-dahlonega.html',
         '/eloping-from-atlanta': 'eloping-from-atlanta.html', '/romantic-getaways-near-atlanta': 'romantic-getaways-near-atlanta.html'}
# "The engineer's" is the bridge sentence's own phrase. The story of how the treehouse was engineered (/our-story,
# /gallery, the Atlanta page's story block) is another matter and is neither touched nor matched.
BAD = re.compile(r"rated for|the engineer's|engineer's, not ours|\b(?:eight|8)\s+(?:people|guests)|people at (?:a|one) time|on the bridge that is|up to (?:five|eight) more|keep (?:it|the bridge) to", re.I)


def sha256():
    return hashlib.sha256(json.dumps({'rows': ROWS, 'not_built': NOT_BUILT}, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()


def text_of(page):
    """Everything in the file a reader or a machine can take as words: the visible text and the hidden data."""
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', page)).replace('\\u2019', '’'))


def hash_page():
    L = ['# The bridge count, cut · four live pages · the one hash page · for Mick\'s own yes', '',
         f'Branch bridge-cut. Nothing here is live until it merges. **The hash: `{sha256()}`.**', '',
         'His ruling of Dec 21: "rated for eight" stays off for good; the house limit is the couple plus up to six ceremony guests. '
         'So no page says how many people may be on the bridge. No word is written: each change is a sentence, or a question with its answer, taken out whole.', '']
    for i, (page, where, was, now) in enumerate(ROWS, 1):
        L += [f'## {i}. {page}: {where}', '', '**Today:**', '', '> ' + was, '',
              '**After:**', '', ('> ' + now) if now else '> (gone: the question and its answer come off together)', '']
    L += ['## Not live today, cut the same way so the sentence cannot come back', '']
    for page, where, was, _ in NOT_BUILT:
        L += [f'- {page}, {where}: "{was}"']
    L += ['', 'Branch bridge-rows (ffd5a2f, hash a797bba0...) kept "eight" as the house\'s rule; it is superseded and is not put to you.',
          '', f'The hash, again: {sha256()}']
    return '\n'.join(L) + '\n'


def check():
    fails = 0

    def ok(cond, what):
        nonlocal fails
        print(('  ok   ' if cond else '  FAIL ') + what)
        fails += 0 if cond else 1
    pages = sorted(glob.glob(os.path.join(ROOT, '*.html'))) + [os.path.join(ROOT, 'llms.txt')]
    hits = [(os.path.basename(f), m.group(0)) for f in pages for m in BAD.finditer(text_of(open(f, encoding='utf-8').read()))]
    ok(len(pages) > 25 and not hits, 'none of the %d built pages, nor llms.txt, prints "rated for", "the engineer\'s" or a number of people on the bridge' % (len(pages) - 1)
       + (': ' + ', '.join(f'{f} "{w}"' for f, w in hits) if hits else ''))
    src = [os.path.join(HERE, 'pseo', 'blocks.json'), os.path.join(HERE, 'pseo', 'pages.json'), os.path.join(HERE, 'pages', 'elopements.py')]
    for f in src:
        t = open(f, encoding='utf-8').read()
        if f.endswith('.py'):
            t = '\n'.join(l for l in t.split('\n') if not l.lstrip().startswith('#'))
        hit = BAD.findall(t)
        ok(not hit, os.path.relpath(f, ROOT) + ' holds none of it, in a built page or a held one' + (': ' + ', '.join(hit) if hit else ''))
    for page, where, was, now in ROWS:
        t = text_of(open(os.path.join(ROOT, FILES[page]), encoding='utf-8').read())
        if now is None:
            ok(Q not in t, f'{page}: the question and its answer are gone, from the page and from its hidden data')
        else:
            ok(now in t and was not in t, f'{page}: reads as the hash page says it will')
    on_disk = open(HASH_PAGE, encoding='utf-8').read() if os.path.exists(HASH_PAGE) else ''
    ok(on_disk == hash_page(), 'the hash page on disk is the one these rows make')
    return fails


if __name__ == '__main__':
    if '--page' in sys.argv:
        os.makedirs(os.path.dirname(HASH_PAGE), exist_ok=True)
        open(HASH_PAGE, 'w', encoding='utf-8').write(hash_page())
        print('wrote', os.path.relpath(HASH_PAGE, ROOT))
    f = check()
    print(f'bridge cut: words sha256 {sha256()}; {f} failed')
    sys.exit(1 if f else 0)
