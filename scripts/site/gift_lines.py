"""The six /gift lines that name champagne, STAGED with only the champagne words gone, under ONE hash (branch
dark/gift-lines). Source, word for word: chief docs/briefs/2026-12-22-counsel-hold-pair-and-gift.md, Part B (3),
Counsel's table. The seat wrote none. Mick, 2026-12-22 6:51 PM by the Chief: "Gift and champagne: 1 yes, 2 yes,
3 yes, 4 yes." That is his yes to Counsel's four points, not yet a yes to this hash.

Each row: the table in scripts/site/pages/gift.py (CARD or WORDS), its key (and the place in a list, if a list),
the line as it stands on main, the line as Counsel wrote it. apply() refuses to run if a line on main is not
letter for letter the "old" here: then the page moved and this is stale.

THE CARD'S LINE (CARD 'gift', gift.py line 59) CANNOT GO ALONE. Counsel: "It moves with card.html and gifts.py in
one Forge commit, or the card a buyer receives will say champagne." So this branch is staged, not merged, until the
Forge's card and letters carry the same line.

DARK. Off (every committed build) nothing of this runs and every page is main's. On only by LF_PREVIEW_GIFT=1 or
his hash.
"""
import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
HASH_PAGE = os.path.join(ROOT, 'docs', 'briefs', '2026-12-22-gift-lines-hash-page.md')

PREVIEW = os.environ.get('LF_PREVIEW_GIFT') == '1'
APPROVED_SHA256 = None   # Mick's own yes names the hash the build prints

# (table, key, place in a list or None, the line number in gift.py on main cc58af2, old, new)
SWAPS = [
    ('CARD', 'gift', None, 59,
     'Three nights in the treehouse, and the Dawn Table: champagne brunch carried across the bridge to your door.',
     'Three nights in the treehouse, and the Dawn Table: a brunch made from scratch, carried across the bridge to your door.'),
    ('WORDS', 'lead', None, 83,
     'Three nights in the treehouse, and the Dawn Table: champagne brunch carried across the bridge to their door.',
     'Three nights in the treehouse, and the Dawn Table: a brunch made from scratch, carried across the bridge to their door.'),
    ('WORDS', 'what', 1, 93,
     'And the Dawn Table: champagne and fresh-squeezed orange juice first, then a table made from scratch, carried across the bridge to their door.',
     'And the Dawn Table: fresh-squeezed orange juice first, then a table made from scratch, carried across the bridge to their door.'),
    ('WORDS', 'lead_sizes', None, 176,
     'Nights in the treehouse, and the Dawn Table: champagne brunch carried across the bridge to their door.',
     'Nights in the treehouse, and the Dawn Table: a brunch made from scratch, carried across the bridge to their door.'),
    ('WORDS', 'card_gift_1', None, 188,
     'A night in the treehouse, and the Dawn Table: champagne brunch carried across the bridge to your door.',
     'A night in the treehouse, and the Dawn Table: a brunch made from scratch, carried across the bridge to your door.'),
    ('WORDS', 'card_gift_2', None, 189,
     'Two nights in the treehouse, and the Dawn Table: champagne brunch carried across the bridge to your door.',
     'Two nights in the treehouse, and the Dawn Table: a brunch made from scratch, carried across the bridge to your door.'),
]


def sha256():
    """The hash his approval names: the six lines, old and new, as canonical JSON."""
    return hashlib.sha256(json.dumps([list(s) for s in SWAPS], ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode('utf-8')).hexdigest()


def approved():
    return APPROVED_SHA256 is not None and APPROVED_SHA256 == sha256()


def on():
    return PREVIEW or approved()


def apply(tables):
    """Put the six lines in place of main's, in the page's own tables ({'CARD': ..., 'WORDS': ...}). Only when on."""
    if not on():
        return
    for table, key, place, _line, old, new in SWAPS:
        t = tables[table]
        if place is None:
            if t[key] != old:
                raise SystemExit('gift_lines: %s[%r] is no longer the line Counsel changed; this switch is stale' % (table, key))
            t[key] = new
        else:
            seq = list(t[key])
            if seq[place] != old:
                raise SystemExit('gift_lines: %s[%r][%d] is no longer the line Counsel changed; this switch is stale' % (table, key, place))
            seq[place] = new
            t[key] = seq


def hash_page():
    rows = '\n'.join('### Line %d (%s)\n\nNow: %s\n\nStaged: %s\n' % (line, key if place is None else '%s, paragraph %d' % (key, place + 1), old, new)
                     for _t, key, place, line, old, new in SWAPS)
    return '''# The /gift lines without the champagne words · hash page

Branch `dark/gift-lines`. Staged dark: nothing here is live. Every staged line is Counsel's, word for word
(chief `docs/briefs/2026-12-22-counsel-hold-pair-and-gift.md`, Part B, point 3). Only the champagne words change.

**The hash: `%s`**

To turn it on, Mick names this hash. One thing first: the card's own line (line 59) is also printed by the booking
server on the card a buyer receives. It goes live only on the same day the Forge's card and letters carry the same
line. Until then this stays staged.

%s
## What this does not touch

- The giveaway's rules: kept as published (Counsel's point 4). Their one dated line is its own switch and hash.
- "Champagne" on /elopements: that changes with the 2027 ladder, under its own hash.
- A guest's own words on /reviews.
''' % (sha256(), rows)


if __name__ == '__main__':
    import sys
    if '--write' in sys.argv:
        os.makedirs(os.path.dirname(HASH_PAGE), exist_ok=True)
        open(HASH_PAGE, 'w', encoding='utf-8').write(hash_page())
    print('gift_lines: %s at %s' % ('ON' if on() else 'off', sha256()))
