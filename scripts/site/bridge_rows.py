#!/usr/bin/env python3
"""The bridge's limit said as the house's rule, and The Elevation off two lines (the Chief, 2026-12-16; commit 1b of its
plumbing route; the rows E23, L11, L16, L17, L18 and L3 of chief docs/builds/2026-12-16-build-day/site-presentation/
words-for-his-hash.md, the words exactly as written there).

"Rated for eight" is on four live pages with no engineer's letter on file; the limit itself is Mick's (2026-10-27,
loxley-rescue docs/pricing.md) and stays, said as what the house does. The Elevation has been off sale since Oct 30.

    python3 scripts/site/bridge_rows.py            prints the one hash, and checks the sources carry the new words
    python3 scripts/site/bridge_rows.py --apply    writes the new words into the sources (then rebuild)

ROWS is (row, file, the words that leave, the words that come). The hash is the canonical JSON of every row's new words,
keyed by row. This branch changes built pages when it merges, so it merges only on Mick's yes by this hash."""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BRIDGE = 'We keep the bridge to eight people at a time, everyone counted: the two of you, your officiant, and up to five more, your photographer among them.'
ROWS = [
    ('E23 /elopements, the guests answer (the whole answer)', 'pages/elopements.py',
     'Each package is for the two of you and up to six guests. Intimate by design. The bridge is rated for eight people at one time, everyone counted: on the bridge that is the two of you, your officiant, and up to five more, your photographer among them. Because Loxley Forest is our home and yours during your stay, all ceremony guests are welcomed as part of your booking party.',
     'The two of you and up to six guests. Small on purpose, so everyone is close enough to hear the vows. ' + BRIDGE),
    ('L11 the bridge block (Atlanta, the romantic page)', 'pseo/blocks.json',
     "It's rated for eight people at one time, everyone counted, and that number is the engineer's, not ours.",
     'We keep it to eight people at a time, everyone counted.'),
    ('L16 Dahlonega, the bridge question', 'pseo/pages.json',
     'The bridge is rated for eight people at one time, everyone counted: on the bridge that is the two of you, your officiant, and up to five more, your photographer among them.',
     BRIDGE),
    ('L17 Vow renewal, the bridge question (page not built today)', 'pseo/pages.json',
     'It is rated for eight people at one time, everyone counted, your officiant and photographer too.',
     BRIDGE),
    ('L18 Elopement or courthouse, "The other day" (page not built today)', 'pseo/blocks.json',
     'The bridge is rated for eight people at one time, everyone counted: on the bridge that is the two of you, your officiant, and up to five more, your photographer among them.',
     BRIDGE),
    ('L3 Dahlonega, where the ceremony is', 'pseo/pages.json',
     'The Crossing and The Elevation include our signature rope bridge ceremony.',
     'The Crossing includes our signature rope bridge ceremony.'),
    ('L3 Atlanta, the block', 'pseo/blocks.json',
     'The Crossing and The Elevation include our signature rope bridge ceremony.',
     'The Crossing includes our signature rope bridge ceremony.'),
]


def sha256():
    return hashlib.sha256(json.dumps({row: new for row, _, _, new in ROWS}, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()


def main(apply):
    bad = 0
    for row, rel, old, new in ROWS:
        path = os.path.join(HERE, rel)
        s = open(path, encoding='utf-8').read()
        if apply and s.count(old) == 1:
            s = s.replace(old, new)
            open(path, 'w', encoding='utf-8').write(s)
        ok = s.count(old) == 0 and s.count(new) >= 1
        bad += 0 if ok else 1
        print(('  ok   ' if ok else '  WAITS ') + row + ': ' + ('the new words are in' if ok else 'the old words are still in ' + rel))
    print(f'bridge rows: words sha256 {sha256()}; {len(ROWS) - bad} of {len(ROWS)} rows in')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main('--apply' in sys.argv))
