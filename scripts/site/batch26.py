"""THE DEC 26 BATCH, the part that maps cleanly, STAGED under ONE hash (branch dark/dec26).
Mick's order of 2026-12-23 (chief docs/log.md, "MICK'S ORDER OF 10:2x AM, Dec 23: the Dec 26 batch"): "Please stage
these exact directions from the dossier for a single Dec 26 morning hash clear (zero live pushes until I read and hash
them on Dec 26)". Every new sentence here is his, letter for letter, from that entry. The seat wrote none.

WHAT IS HERE (the lines with one plain reading): the hero subhead and the weather answer on /elopements; chapter one's
name on / and /experiences; /terms' and /book's subheads; "Not a chatbot." off /faq; and the rating row's two faults
(markup and layout, no word). Also here, to his answers of 10:41 AM (chief docs/log.md, "MICK'S RULINGS OF 10:41 AM, Dec 23"): the guest dropdown's
label, the form's confirmation, the gift band. NOT here, each under its own hash: the package cards, the banner.

It works on each page AFTER it is built, as cuts B and C do, so no approved words table is touched and no live hash
moves (the hero subhead and the weather answer stand today as results of the /elopements cuts, hash 13b68e83...; this
replaces what the page prints and leaves that module and its hash as they are). The weather answer is Counsel's replacement, to
Mick's yes of 12:10 PM Dec 23 ("MICK'S RULINGS OF 12:10 PM, Dec 23"): his first sentence promised more than the agreement. apply() refuses to run if a line on
a page is no longer letter for letter the "old" here.

DARK. Off (every committed build) nothing of this runs and every page is main's. On only by LF_PREVIEW_BATCH26=1 or his hash.
"""
import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
HASH_PAGE = os.path.join(ROOT, 'docs', 'briefs', '2026-12-23-dec26-batch-hash-page.md')

PREVIEW = os.environ.get('LF_PREVIEW_BATCH26') == '1'
APPROVED_SHA256 = '2a3dfb13da69af2b3b92c800379aa686c3c4af32e5a7c53265eae031e238e188'   # Mick's own yes names the hash the build prints

# (what he called it, the page file, the line as it stands, his line, the markup around it)
LINES = [
    ('Hero subhead, /elopements', 'elopements.html',
     'No ballrooms. No banquet chairs. No receiving line.', 'Your vows, the forest, and the night that follows.',
     '<p class="lf-lead">{}</p>'),
    ('The weather answer, /elopements ("What about weather?")', 'elopements.html',
     'Every couple receives a weather contingency plan.',
     'Every couple has a weather plan. If the weather turns, we make the call: another spot in the forest, a few hours later, or another day of your stay. If it keeps you from coming at all, we find you a new date within twelve months.',
     '<summary>What about weather?</summary><p>{}</p>'),
    ('Chapter one\'s name, the home page', 'index.html', 'The Crossing', 'The Way In', '<h3 class="lf-h3">{}</h3>'),
    ('Chapter one\'s name, /experiences', 'experiences.html', 'The Crossing', 'The Way In', '<h3 class="lf-h3 lf-xp__h">{}</h3>'),
    ('/terms, under the heading', 'terms.html', 'Written like a conversation, not a contract.', 'Written in plain words.', '<p class="lf-lead">{}</p>'),
    ('/book, under the heading', 'book.html', 'Book direct. No platform fees, no middleman. Just you, the forest, and the family who built it.',
     'Book directly with the family who built it.', '<p class="lf-lead">{}</p>'),
    ('/faq, the line over the contact form ("Not a chatbot." cut)', 'faq.html', "Not a chatbot. We'll get back to you within a few hours.",
     "We'll get back to you within a few hours.", '<p class="lf-lead lf-rise">{}</p>'),
    # His answers of 10:41 AM Dec 23 to the Chief's twelve points (9, 10 and 12).
    ('The guest dropdown\'s second choice, on every page with the elopement form (the value sent stays 2-6)', '*', '2 to 6 guests', '1 to 6 guests',
     '<option value="2-6">{}</option>'),
    ('The elopement form\'s confirmation page (/success-elopement), its heading', 'success-elopement.html', "The forest knows you're coming.", 'Your note has reached us.',
     '<h1 class="lf-h1" id="nt-h">{}</h1>'),
    ('The general inquiry\'s confirmation page (/success), its heading', 'success.html', "The forest knows you're coming.", 'Your note has reached us.',
     '<h1 class="lf-h1" id="nt-h">{}</h1>'),
    ('/elopements, the note that takes the form\'s place once it is sent', 'elopements.html', "The forest knows you're coming. We'll be in touch soon.",
     "Your note has reached us. We'll be in touch soon.", '<p>{}</p>'),
    ('/faq, the note that takes the question form\'s place once it is sent', 'faq.html', "The forest knows you're coming. We'll be in touch soon.",
     "Your note has reached us. We'll be in touch soon.", '<p>{}</p>'),
    ('The home page\'s gift band (it shows through Dec 24 only; its date is not moved)', 'index.html', 'They don’t need another thing. Give them a night in the trees.',
     'Give them a night in the trees.', '<h2 class="lf-h2" id="gv-h">{}</h2>'),
]
# The pages that carry the elopement form today; a page built later with the same form takes the new label too.
FORM_PAGES = ['elopements.html', 'your-day.html', 'christmas-new-years-elopement.html', 'elope-in-dahlonega.html', 'eloping-from-atlanta.html']

# THE RATING ROW ("5.0", the five acorns, "129 reviews..."), no word changed. Fault 1: its pieces stand with no space
# between them, so anything that reads the page as text gets "5.0129 reviews". Fault 2: under a centred heading the
# "5.0" and the acorns hang at the row's left edge. Fix: a space between the pieces; the row centred under its heading.
RATING_OLD = ('</span><span class="lf-rating__acorns" aria-hidden="true">', '</span><span class="lf-rating__count">')
RATING_NEW = ('</span> <span class="lf-rating__acorns" aria-hidden="true">', '</span> <span class="lf-rating__count">')
RATING_FIX = 'a space between "5.0", the acorns and the count, in every rating row and in the booking box\'s small rating card on /book; the row centred under its heading'
CSS = '''/* The rating row under "What they remember most", centred with its heading (the Dec 26 batch, batch26.py). */
.lf-reviews__head .lf-rating { justify-content: center; }
.lf-reviews__head .lf-rating__count { text-align: center; }
'''


def _esc(s):
    return s.replace("'", '&#x27;')


def _find(body, shell, text):
    """The markup as the page has it: the apostrophe may be written plain or as an entity."""
    for t in (text, _esc(text)):
        if body.count(shell.format(t)) == 1:
            return shell.format(t), t is not text
    return None, False


def sha256():
    return hashlib.sha256(json.dumps({'lines': [[w, f, old, new] for w, f, old, new, _ in LINES], 'form_pages': FORM_PAGES, 'rating_row': RATING_FIX},
                                     ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode('utf-8')).hexdigest()


def approved():
    return APPROVED_SHA256 is not None and APPROVED_SHA256 == sha256()


def on():
    return PREVIEW or approved()


def apply(name, body):
    if not on():
        return body
    for what, page, old, new, shell in LINES:
        if page == '*':
            if shell.format(old) not in body and name not in FORM_PAGES:
                continue
        elif page != name:
            continue
        # THE GIFT BAND HAS ITS OWN END DATE (build_v2.GIVE_BAND_UNTIL): after it the builder leaves the band out of the
        # home page altogether, so there is no line to change. Then this one line is passed over; it applies again
        # the day the band's date is set and the builder writes the band. (Found 2026-12-26: without this the switch
        # stopped the build as "stale" from Dec 25 on.)
        if shell.startswith('<h2 class="lf-h2" id="gv-h">') and 'id="give-a-stay"' not in body:
            continue
        found, entity = _find(body, shell, old)
        if not found:
            raise SystemExit('batch26: %s: the line on %s is no longer the one he changed; this switch is stale' % (what, name))
        body = body.replace(found, shell.format(_esc(new) if entity else new), 1)
    # Every rating row on the page: the one under "What they remember most" and, on /book, the small card in the booking
    # box, which must carry the very markup the reviews show (check_talk.js holds them to each other).
    at = 0
    while True:
        j = body.find('<p class="lf-rating"', at)
        if j < 0:
            break
        k = body.find('</p>', j)
        if k < 0 or any(body[j:k].count(o) != 1 for o in RATING_OLD):
            raise SystemExit('batch26: a rating row on %s is not as it was; this switch is stale' % name)
        row = body[j:k]
        for o, n in zip(RATING_OLD, RATING_NEW):
            row = row.replace(o, n, 1)
        body = body[:j] + row + body[k:]
        at = j + len(row)
    return body


def css():
    return CSS if on() else ''


def hash_page():
    rows = '\n'.join('### %s\n\nNow: %s\n\nStaged: %s\n' % (w, old, new) for w, _f, old, new, _s in LINES)
    return '''# The Dec 26 batch · the lines with one plain reading · hash page

Branch `dark/dec26`. Staged dark: nothing here is live. Your order of Dec 23, each new sentence as you typed it.

**The hash: `%s`**

%s
### The rating row ("5.0", the acorns, "129 reviews. 126 of them five stars.")

No word changes. Two faults mended on the five pages that show it under "What they remember most" (/, /elopements,
/treehouses, /experiences, /book): a space now stands between "5.0" and "129 reviews", so
nothing reads it as "5.0129"; and under the heading the "5.0" and the acorns sit centred, not at the left edge. The same space goes into
the small rating card inside /book's booking box, which is built from the same markup.

## Three notes on the lines above

- The guest dropdown: "Just us" stays the first choice. Only the second choice's label changes. What the form sends
  for it is unchanged (the Forge: nothing it reads depends on the label, and a couple bringing one guest is handled
  rightly). The five pages: /elopements, /your-day, /christmas-new-years-elopement, /elope-in-dahlonega, /eloping-from-atlanta.
- The confirmation: on the two confirmation pages your first sentence is the heading and "We'll be in touch soon."
  stays as the line under it. /book's note after a booking keeps "The forest knows you're coming."
- The gift band takes itself off the home page after Dec 24, so on Dec 26 no visitor sees this line; it is staged
  so the band is right the next time its date is set.

## Not in this hash, each under its own

- The four package cards and the line under them (the ladder's hash and Cut B's hash, each moving once).
- The banner's new title and its fit on a phone's first screen (the banner's hash, moving once).

## What does not change

Everything else on every page. Chapter one keeps its picture and its sentence; only its name changes.
''' % (sha256(), rows)


if __name__ == '__main__':
    import sys
    if '--write' in sys.argv:
        os.makedirs(os.path.dirname(HASH_PAGE), exist_ok=True)
        open(HASH_PAGE, 'w', encoding='utf-8').write(hash_page())
    print('batch26: %s at %s' % ('ON' if on() else 'off', sha256()))
