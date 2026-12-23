"""The Writer's launch words for the website, STAGED, under ONE hash, on their own switch (branch
dark/ladder-2027-pages; the third switch there, apart from the ladder's and the cuts', so Mick can take each alone).
Source, word for word: chief docs/briefs/2026-12-21-writer-launch-words.md, section A (PROPOSED). The seat wrote none.

  A1  /elopements, the Fire Circle card: its paragraph, in two versions. PICK_FIRE_CIRCLE says which is built.
  A2  /elopements, the answer to "What's the best season?" (38 words; "seven" is gone, the answer names four).
  A3  /your-day's headline, three offered; PICK_HEADLINE says which is built (the Writer's pick is 1).

HIS TO CONFIRM, marked on the hash page (the Chief, 2026-12-21): "oak benches" (his note lists hand-hewn oak benches
under a Fire Circle UPGRADE on his roadmap, so they may not be built yet) and "storm-felled oak" (his phrase of today;
no file says more).

DARK. Off (every committed build) nothing of this runs. On only by LF_PREVIEW_WORDS=1 or his hash. A pick changed is
a new hash. /your-day's headline sits in the offer page's approved words (hash 731cdb6e...): this switch changes what
the page is given to print and leaves those words and their hash exactly as they are.
"""
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
HASH_PAGE = os.path.join(ROOT, 'docs', 'briefs', '2026-12-21-writer-words-hash-page.md')
MEMO = os.path.join(os.path.dirname(ROOT), 'chief', 'docs', 'briefs', '2026-12-21-writer-launch-words.md')

PREVIEW = os.environ.get('LF_PREVIEW_WORDS') == '1'
APPROVED_SHA256 = '700c1b8624ce0356e59396633bb227afc00d05337806c0fe67317396319237e2'   # Mick's own yes names the hash the build prints

PICK_FIRE_CIRCLE = 1     # 1 or 2; his to pick
PICK_HEADLINE = 1        # 1, 2 or 3; the Writer's pick is 1

WORDS = {
    'fire_circle': [
        "Hand-hewn oak benches, lanterns, and a fire ring on the forest floor. The wood is chopped; if you'd like it lit, just ask.",
        "The storm-felled oak Fire Circle: oak benches hewn by hand, and lanterns. The wood is chopped and waiting. If you'd like the fire lit, just ask.",
    ],
    'seasons': "Each is its own. Wildflower brings soft light and mountain laurel. Canopy Green brings fireflies. Color Turn brings gold, then crimson. Frost Season takes the leaves down and opens views you can't see the rest of the year.",
    'headline': ['From the bridge to The Dawn Table', 'Your day, hour by hour', 'Your day, and the morning after it'],
}
# What each replaces, as the live page has it.
WAS = {
    'fire_circle': 'A boulder fire pit that looks like it emerged from the earth centuries ago, set at the four compass points. It echoes traditions that have existed for thousands of years.',
    'seasons': "We have seven seasons, and every one is dramatic. Wildflower brings soft light and mountain laurel. Canopy Green brings fireflies. Color Turn is a cathedral of gold and crimson. Frost Season strips the canopy to its bones and reveals views you can't see the rest of the year.",
    'headline': 'Your day, from the bridge to The Morning After',
}


def fire_circle():
    return WORDS['fire_circle'][PICK_FIRE_CIRCLE - 1]


def headline():
    return WORDS['headline'][PICK_HEADLINE - 1]


def sha256():
    return hashlib.sha256(json.dumps({'words': WORDS, 'fire_circle': PICK_FIRE_CIRCLE, 'headline': PICK_HEADLINE},
                                     ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()


def approved():
    return APPROVED_SHA256 is not None and APPROVED_SHA256 == sha256()


def on():
    return approved() or PREVIEW


def apply_elopements(body):
    """/elopements with the Fire Circle card's paragraph and the seasons answer set in. Each place must be found once,
    or the build stops. It runs after the cuts (elopements_air.py), so it takes the card's paragraph whole, whether its
    second sentence was already cut or not."""
    card = re.compile(r'(<h3 class="lf-h3">The Fire Circle</h3><p>)A boulder fire pit that looks like it emerged from the earth centuries ago, set at the four compass points\.(?: It echoes traditions that have existed for thousands of years\.)?(</p>)')
    body, n = card.subn(lambda m: m.group(1) + fire_circle() + m.group(2), body)
    if n != 1:
        raise SystemExit('WRITER WORDS: the Fire Circle card\'s paragraph was not found once on /elopements')
    old = "<summary>What's the best season?</summary><p>" + WAS['seasons'] + '</p>'
    if body.count(old) != 1:
        raise SystemExit('WRITER WORDS: the seasons answer was not found once on /elopements')
    return body.replace(old, "<summary>What's the best season?</summary><p>" + WORDS['seasons'] + '</p>')


def hash_page():
    L = ['# The Writer\'s words for the website · three places · the one hash page · for Mick\'s own yes', '',
         f'Branch dark/ladder-2027-pages, its own switch. Nothing here is live. **The hash: `{sha256()}`** (it is the hash of these words WITH the picks marked BUILT below; pick otherwise and I send the new one the same hour).', '',
         'Every word is the Writer\'s, as written (chief docs/briefs/2026-12-21-writer-launch-words.md, section A).', '',
         '## A1. /elopements, the Fire Circle card', '', '**Today:** ' + WAS['fire_circle'], '']
    for i, t in enumerate(WORDS['fire_circle'], 1):
        L += [f'**Version {i}{" (BUILT)" if i == PICK_FIRE_CIRCLE else ""}:** {t}', '']
    L += ['← HIS TO CONFIRM, both versions: "oak benches". Your note of today lists hand-hewn oak benches under a Fire Circle upgrade on the roadmap; if they are not built yet, the card must not say them.',
          '← HIS TO CONFIRM, version 2: "storm-felled oak" is your phrase of today; no file says more about it.', '',
          '## A2. /elopements, "What\'s the best season?"', '', '**Today:** ' + WAS['seasons'], '', '**After:** ' + WORDS['seasons'], '',
          '("Seven" is gone: the answer names four.)', '',
          '## A3. /your-day, the headline', '', '**Today:** ' + WAS['headline'], '']
    for i, t in enumerate(WORDS['headline'], 1):
        L += [f'**{i}{" (BUILT; the Writer\'s pick)" if i == PICK_HEADLINE else ""}:** {t}', '']
    L += ['The headline sits in the offer page\'s approved words (your hash 731cdb6e...). This switch changes what /your-day prints and leaves those words and their hash as they are; the Invitation\'s own page is not changed.', '',
          '## Listed, not changed (the Writer)', '',
          'The live /elopements says the waterfall is a place "we are still preparing for October 2027", and your rulings sell The Falls\' weekends from June 2027. The live line is left; on the staged ladder the card no longer carries that sentence.', '',
          f'The hash, again: {sha256()}']
    return '\n'.join(L) + '\n'


def state():
    return f'writer words: words sha256 {sha256()} ({"ON" if on() else "off: nothing of it runs"}{", preview" if PREVIEW else ""}; Fire Circle version {PICK_FIRE_CIRCLE}, headline {PICK_HEADLINE})'


if __name__ == '__main__':
    if '--page' in sys.argv:
        os.makedirs(os.path.dirname(HASH_PAGE), exist_ok=True)
        open(HASH_PAGE, 'w', encoding='utf-8').write(hash_page())
        print('wrote', os.path.relpath(HASH_PAGE, ROOT))
    print(state())
