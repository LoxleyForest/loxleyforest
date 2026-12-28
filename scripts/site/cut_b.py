"""CUT B of the editorial room's first pass (2026-12-23), STAGED, under its own hash (branch dark/cut-a).
On /elopements the "Not included..." line leaves all four package cards and is stated ONCE below the cards, right
under "Each is for the two of you and up to six guests." The words are Counsel's, letter for letter: chief
docs/briefs/2026-12-23-counsel-two-kills.md ("Line 2", points (b) and (c)), relayed by the Chief. The seat wrote none.

Counsel's two conditions, kept: "paid at the winery" stays inside The Crossing's and The Falls' cards (this switch
touches no card line but the one it removes), and the new line sits next to the up-to-six line with no other text
between it and the cards. The pizza sentence is kept because the toppings are ours (Mick, 2026-12-21).

THE LADDER'S WORDS AND HASH ARE NOT TOUCHED. The card's line lives in scripts/site/ladder2027.py WORDS, under the hash
Mick approved (81671818...); changing it there would move that hash and switch the live ladder off. So this works on the
page AFTER it is built: it takes the four lines out and adds the one. apply() refuses to run if the page is not as
expected (four card lines, one up-to-six line): then the page moved and this is stale.

DARK. Off (every committed build) nothing of this runs and the page is main's. On only by LF_PREVIEW_CUT_B=1 or his hash.
"""
import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
HASH_PAGE = os.path.join(ROOT, 'docs', 'briefs', '2026-12-23-cut-b-hash-page.md')

PREVIEW = os.environ.get('LF_PREVIEW_CUT_B') == '1'
APPROVED_SHA256 = '364a7eeb17cdb432533059ee2c6c1cd8037d778c7bceb69d5fdf1330ea2ad29e'   # Mick's own yes names the hash the build prints

PAGE = 'elopements.html'
OLD = "Not included: your marriage license, which you bring; hair and makeup; and food and drink beyond what's listed here. Pizza on the Sky Deck is ours too."
NEW = ['Yours to bring: the marriage license. Yours to arrange: hair and makeup, and any food and drink beyond what your package lists.',
       'The pizza on the Sky Deck is ours, toppings and all.']
CARDS = 4
OLD_HTML = '<p class="lf-pkg__not">' + OLD.replace("'", '&#x27;') + '</p>'
OLD_HTML_PLAIN = '<p class="lf-pkg__not">' + OLD + '</p>'
ANCHOR = '<p class="lf-pkgs__small lf-rise">Each is for the two of you and up to six guests.</p>'
NEW_HTML = '\n        <p class="lf-pkgs__small lf-rise">' + ' '.join(NEW) + '</p>'


def sha256():
    return hashlib.sha256(json.dumps({'page': '/elopements', 'out_of_each_card': OLD, 'cards': CARDS, 'once_below_the_cards': NEW}, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode('utf-8')).hexdigest()


def approved():
    return APPROVED_SHA256 is not None and APPROVED_SHA256 == sha256()


def on():
    return PREVIEW or approved() or globals().get('NEXT_PREVIEW', False)


def apply(name, body):
    if not on() or name != PAGE:
        return body
    old = OLD_HTML if OLD_HTML in body else OLD_HTML_PLAIN
    if body.count(old) != CARDS or body.count(ANCHOR) != 1:
        raise SystemExit('cut_b: /elopements no longer has the four card lines and the one up-to-six line this cut was written for; this switch is stale')
    return body.replace(old, '').replace(ANCHOR, ANCHOR + NEW_HTML, 1)


# ---- THE DEC 26 BATCH (branch dark/dec26): his answer 8 of 10:41 AM Dec 23: "The pizza on the Sky Deck is ours,
# toppings and all." comes out from under the cards, because his new pizza lines put the dough and the toppings inside
# each card. Staged as the NEXT words beside the live ones: while APPROVED_SHA256 is the live hash the live line is
# built; the day he names NEXT_SHA256 that one value replaces it. Cut B is never off in between. Previewed with the
# cards (LF_PREVIEW_CARDS26=1), since the sentence only goes when the cards carry the toppings.
NEXT_PREVIEW = os.environ.get('LF_PREVIEW_CARDS26') == '1'
NEW_LIVE = list(NEW)
NEW_NEXT = [NEW[0]]
LIVE_SHA256 = sha256()
NEW[:] = NEW_NEXT
NEXT_SHA256 = sha256()
NEW[:] = NEW_LIVE
NEXT_ON = NEXT_PREVIEW or APPROVED_SHA256 == NEXT_SHA256
if NEXT_ON:
    NEW[:] = NEW_NEXT
    NEW_HTML = '\n        <p class="lf-pkgs__small lf-rise">' + ' '.join(NEW) + '</p>'
NEXT_HASH_PAGE = os.path.join(ROOT, 'docs', 'briefs', '2026-12-23-dec26-under-cards-hash-page.md')


def next_hash_page():
    return '\n'.join([
        '# The Dec 26 batch · the line under the package cards · hash page', '',
        'Branch `dark/dec26`. Staged dark: nothing here is live. Your answer 8 of Dec 23, 10:41 AM.', '',
        '**The hash: `%s`**' % NEXT_SHA256, '',
        "This is Cut B's own hash, moving once: the live one is `%s`. Naming the new one replaces the old in one step." % LIVE_SHA256, '',
        '## Under "Each is for the two of you and up to six guests."', '',
        'Now: ' + ' '.join(NEW_LIVE), '',
        'Staged: ' + ' '.join(NEW_NEXT), '',
        'The sentence "%s" comes out because each card then names the dough and the toppings itself. Name this hash together with the cards\' hash: taken alone, no line on the page would say the toppings are ours.' % NEW_LIVE[1], ''])


def hash_page():
    return '''# Cut B · the "Not included" line, out of the four cards and stated once · hash page

Branch `dark/cut-a`. Staged dark: nothing here is live. From the editorial room's first pass, with Counsel's wording
(chief `docs/briefs/2026-12-23-counsel-two-kills.md`, "Line 2"). Every new word is Counsel's, letter for letter.

**The hash: `%s`**

## What leaves each of the four package cards on /elopements

> %s

## What is stated once, directly under "Each is for the two of you and up to six guests."

> %s

## What does not change

- "paid at the winery" stays inside The Crossing's and The Falls' cards, next to its item (Counsel's condition).
- Every other line of every card, every price, every other page.
- The page's data for search engines and llms.txt never carried the old line, so neither changes.
- The pizza sentence is kept because the toppings are ours (your ruling of Dec 21). If the house gives only the dough, say so and it comes out.

To turn it on, Mick names this hash. It waits on nothing else.
''' % (sha256(), OLD, ' '.join(NEW))


if __name__ == '__main__':
    import sys
    if '--next-page' in sys.argv:
        open(NEXT_HASH_PAGE, 'w', encoding='utf-8').write(next_hash_page())
        print('cut_b next:', NEXT_SHA256, '| live', LIVE_SHA256[:8], '| next on:', NEXT_ON)
        sys.exit(0)
    if '--write' in sys.argv:
        os.makedirs(os.path.dirname(HASH_PAGE), exist_ok=True)
        open(HASH_PAGE, 'w', encoding='utf-8').write(hash_page())
    print('cut_b: %s at %s' % ('ON' if on() else 'off', sha256()))
