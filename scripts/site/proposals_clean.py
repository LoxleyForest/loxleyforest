"""THE /proposals CLEANUP, STAGED DARK under its own hash (branch dark/proposals-clean). NO MERGE AND NO HASH ASKED YET.
Mick's overnight order of 2026-12-23, relayed by the Chief: "Draft the clean `/proposals` page copy on a staging branch for
my post-Christmas review: `$2,250 + tax`, one night, Tue/Wed priority, remove `$2,450` alternate option, integrate
Counsel's 12-month `$500` credit line, Aman-tier voice (zero banned shapes, zero alcohol)."

THE WORDS are the Writer's, lifted by script from chief docs/briefs/2026-12-23-writer-proposals-page-and-credit.md at
chief c36e4f5 ("The card as it would read"); the credit line is cleared by Counsel as written (chief
docs/briefs/2026-12-23-counsel-credit-and-february-letter.md, same commit). The seat wrote none.

WHAT CHANGES, on /proposals' one card and nowhere else: one price in place of two; the six lines; a new line at the
card's foot. The head, the hero, "The one step." and the whole form stay as live.

IT WORKS ON THE BUILT PAGE (as cuts B and C and the Dec 26 batch's plain lines): The Question's live words sit in
scripts/site/ladder2027.py under the ladder's LIVE approved hash, and are not touched; no live hash moves, and neither
does any of the Dec 26 batch's four. apply() refuses to run if the card on the page is no longer the live one.

WHAT IS OPEN, NOT DECIDED (each is on the hash page): the foot line's "first" or "only"; the credit's nine open
facts; the "Which treehouse?" field (kept here; the Writer advises cutting it); and the numbers the Forge's sheet does
not yet hold: one night (the sheet says two), twelve months (the sheet counts the credit in days, 60), and the second
price it still carries.

DARK. Off (every committed build) nothing of this runs and every page is main's. On only by LF_PREVIEW_PROPOSALS=1 or
his hash.
"""
import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
HASH_PAGE = os.path.join(ROOT, 'docs', 'briefs', '2026-12-24-proposals-clean-hash-page.md')
CHIEF_COMMIT = 'c36e4f5'
WRITER_MEMO = 'docs/briefs/2026-12-23-writer-proposals-page-and-credit.md'
COUNSEL_MEMO = 'docs/briefs/2026-12-23-counsel-credit-and-february-letter.md'

PREVIEW = os.environ.get('LF_PREVIEW_PROPOSALS') == '1'
APPROVED_SHA256 = None   # Mick's own yes names the hash the build prints. NOT ASKED YET.

PAGE = 'proposals.html'
PRICE = '$2,250'                     # checked against the Forge's sheet (proposal_stay.sites.canopy) by check_proposals_clean.py
ITEMS = [
    "One night in the treehouse.",
    "A local professional photographer, hidden from view, to catch the moment as it happens",
    "Five pictures that same night, and the full gallery after",
    "The Fire Circle or the Sky Deck, made ready for the question",
    "Pizza you bake together on the Sky Deck, from our house-proofed dough",
    "A $500 credit toward The Vow, The Crossing or The Falls, when you marry here within twelve months of the night you ask",
]
# The card's foot line. STAGED: the Writer's draft. OPEN (Q1): "first" or "only", and if "first", which nights follow.
FOOT = 'Tuesday and Wednesday nights first, other nights as the calendar allows.'
FOOT_IF_ONLY = 'Tuesday and Wednesday nights.'                    # the Writer's line if he means those two nights only
FOOT_COUNSEL = 'Tuesday and Wednesday nights first, Sunday to Thursday as the calendar allows.'    # Counsel's business-call suggestion

# The card as the live page has it (main), whole: this is what the staged card replaces.
OLD_PRICES = ('<p class="lf-pkg__price pr-price"><b>Canopy</b> $2,250 <span>plus tax</span></p>'
              '<p class="lf-pkg__price pr-price"><b>Waterfall</b> $2,450 <span>plus tax</span></p>')
OLD_ITEMS = ['Two nights in the treehouse.', 'A hidden-camera local pro photographer', '5 same-night teasers and the full gallery',
             'Fire Circle or Sky Deck staging', "The house's pizza dough", 'A $500 credit toward The Vow, The Crossing or The Falls booked within 60 days']
UL = '<ul class="lf-acorns lf-pkg__list">%s</ul>'


def _li(items, esc):
    return ''.join('<li>%s</li>' % (i.replace("'", '&#x27;') if esc else i) for i in items)


NEW_PRICES = '<p class="lf-pkg__price pr-price">' + PRICE + ' <span>plus tax</span></p>'
NEW_FOOT = '\n            <p class="lf-pkg__note">' + FOOT + '</p>'


def sha256():
    return hashlib.sha256(json.dumps({'page': '/proposals', 'price': PRICE + ' plus tax', 'the_second_price': 'removed', 'lines': ITEMS, 'foot': FOOT,
                                      'everything_else': 'as live'}, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode('utf-8')).hexdigest()


def approved():
    return APPROVED_SHA256 is not None and APPROVED_SHA256 == sha256()


def on():
    return PREVIEW or approved()


def apply(name, body):
    # Only the ladder's own /proposals page, known by its card (id pr-stay-h). An older landing page of the same address
    # is still rendered in memory by the landing-page builder (held, never written); it has no such card and is left alone.
    if not on() or name != PAGE or 'id="pr-stay-h"' not in body:
        return body
    old_ul = next((UL % _li(OLD_ITEMS, e) for e in (False, True) if body.count(UL % _li(OLD_ITEMS, e)) == 1), None)
    if body.count(OLD_PRICES) != 1 or old_ul is None:
        raise SystemExit('proposals_clean: the card on /proposals is no longer the live one this was written against; this switch is stale')
    return body.replace(OLD_PRICES, NEW_PRICES, 1).replace(old_ul, UL % _li(ITEMS, False) + NEW_FOOT, 1)


OPEN = [
    ('Q1. Tuesday and Wednesday: "first" or "only"?',
     'Staged: "' + FOOT + '" If you mean those two nights only, the line is: "' + FOOT_IF_ONLY + '" Counsel\'s suggestion, as a business call (a one-night Friday or Saturday would break a weekend pair and your two-night minimum): "' + FOOT_COUNSEL + '"'),
    ('C1 to C9. The credit\'s nine open facts',
     'The line on the card is cleared by Counsel as written. Still yours to settle, with his recommended answer to each in his memo: married within or booked within twelve months (C1); twelve months from which date (C2); a window that reaches into 2028, where no package or price is published yet (C3, his plain flag); who may use it (C4); where it lands in the money (C5, the accountant); what happens if either booking falls through (C6); combining (C7); anyone already booked on the 60-day line (C8); one per couple, no cash value, not transferable (C9).'),
    ('The "Which treehouse?" field on the form',
     'KEPT in this staging. The Writer advises taking it off this page ("Treehouse 1" is retired; no inventory shown that cannot be booked). Facts: the field is not required, so the form sends without it; it is one Netlify form shared with /book, which still declares the field, so Netlify takes a post without it and files it with that field empty. What the booking server does with a missing treehouse value is the Forge\'s to say. Nothing about how the form posts is changed here.'),
    ('The numbers the sheet does not hold yet',
     'The site reads its numbers from the Forge\'s sheet. Today that sheet says The Question is TWO nights, counts the credit in DAYS (60), and still carries the second price ($2,450). This staging prints "One night", "twelve months" and one price as words on the page; before it goes live the sheet needs one night, a months field for the credit (365 days is a different promise from twelve months), the second price gone, and the proposal stay\'s own night rule.'),
    ('Two canon lines that must move with your yes',
     'The canon wall still prints "The Question (a proposal stay) $2,250 or $2,450", and the voice canon\'s first law says never discount: Counsel has drafted the one dated exception line for the credit. Neither is changed by this page.'),
]


def hash_page():
    L = ['# /proposals, cleaned · hash page · staged dark, for your review after Christmas', '',
         'Branch `dark/proposals-clean`. Nothing here is live, nothing is merged, and no hash is asked of you yet.',
         'Your order of Dec 23: "$2,250 + tax, one night, Tue/Wed priority, remove $2,450 alternate option, integrate Counsel\'s 12-month $500 credit line, Aman-tier voice (zero banned shapes, zero alcohol)."',
         'The words are the Writer\'s, copied by script from its memo (chief `%s` at %s); the credit line is cleared by Counsel as written.' % (WRITER_MEMO, CHIEF_COMMIT), '',
         '**The hash: `%s`**' % sha256(), '',
         '## The card, now', '', '**The Question**', '', 'Canopy $2,250 plus tax', '', 'Waterfall $2,450 plus tax', '']
    L += ['- ' + i for i in OLD_ITEMS] + ['',
         '## The card, staged', '', '**The Question**', '', PRICE + ' plus tax', '']
    L += ['- ' + i for i in ITEMS] + ['', '*' + FOOT + '*', '',
         '## What does not change', '',
         'The page\'s title and description, the hero ("Ask the question sixty feet up."), "The one step." and "Tell us the night you have in mind. We\'ll keep the secret.", and the whole form, every field. The page stays noindex and linked from nowhere.', '',
         '## OPEN, not decided', '']
    for head, text in OPEN:
        L += ['### ' + head, '', text, '']
    return '\n'.join(L)


if __name__ == '__main__':
    import sys
    if '--write' in sys.argv:
        os.makedirs(os.path.dirname(HASH_PAGE), exist_ok=True)
        open(HASH_PAGE, 'w', encoding='utf-8').write(hash_page())
    print('proposals_clean: %s at %s' % ('ON' if on() else 'off', sha256()))
